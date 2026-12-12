"""EdgeGuard NIDS - Ultra-Low Latency ONNX CPU Inference Engine.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 01 (Inference Engine Module & ONNX Runtime CPU Config)
"""

import time
from pathlib import Path
from typing import Any, Dict, Optional, Tuple, Union

import numpy as np

try:
    import onnxruntime as ort
except ImportError:
    ort = None  # type: ignore

try:
    from src.config import CLASS_LABELS, MODEL_FEATURE_INDICES, get_resource_path
    from src.features.flow_extractor import FlowExtractor, FlowRecord
except ImportError:
    try:
        from ..config import CLASS_LABELS, MODEL_FEATURE_INDICES, get_resource_path
        from ..features.flow_extractor import FlowExtractor, FlowRecord
    except ImportError:
        from config import CLASS_LABELS, MODEL_FEATURE_INDICES, get_resource_path
        from flow_extractor import FlowExtractor, FlowRecord


class InferenceEngine:
    """Edge AI ONNX CPU Inference Engine for real-time network flow classification."""

    def __init__(
        self,
        model_path: Optional[Union[str, Path]] = None,
        mode: str = "int8",
        threshold: float = 0.70,
    ) -> None:
        self.mode = mode.lower()
        self.threshold = float(threshold)
        self.model_path = self._resolve_model_path(model_path, self.mode)
        self.session: Optional[Any] = None
        self.input_name: str = "flow_features"
        self._init_session()

    @staticmethod
    def _resolve_model_path(path: Optional[Union[str, Path]], mode: str) -> Path:
        """Resolve and validate existence of target ONNX model."""
        if path is not None:
            p = Path(path)
            if p.is_file():
                return p
            raise FileNotFoundError(f"Specified model file does not exist: {p}")
        models_dir = get_resource_path("models")
        preferred = models_dir / f"edgeguard_{mode}.onnx"
        if preferred.is_file():
            return preferred
        for fallback_name in ("edgeguard_int8.onnx", "edgeguard_fp32.onnx"):
            candidate = models_dir / fallback_name
            if candidate.is_file():
                return candidate
        raise FileNotFoundError(
            f"No ONNX model found in {models_dir} (mode={mode}). Please run training or export first."
        )

    def _init_session(self) -> None:
        """Initialize single-threaded sequential ONNX Runtime CPU session."""
        if ort is None:
            raise RuntimeError("onnxruntime is not installed. CPU inference cannot start.")
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = 1
        opts.inter_op_num_threads = 1
        opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
        opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        self.session = ort.InferenceSession(
            str(self.model_path), sess_options=opts, providers=["CPUExecutionProvider"]
        )
        self.input_name = self.session.get_inputs()[0].name

    def preprocess(self, input_data: Any) -> np.ndarray:
        """Convert 15-vector, 13-vector, FlowRecord, or List[FlowRecord] into normalized float32 (N, 13) array."""
        if input_data is None:
            raise ValueError("input_data cannot be None.")
        if isinstance(input_data, FlowRecord):
            raw_15 = FlowExtractor.raw_features_from_record(input_data)
            arr = FlowExtractor.normalize_vector(raw_15)[:, MODEL_FEATURE_INDICES]
            return np.ascontiguousarray(arr, dtype=np.float32)

        if isinstance(input_data, (list, tuple)) and len(input_data) > 0 and isinstance(input_data[0], FlowRecord):
            raw_rows = [FlowExtractor.raw_features_from_record(f) for f in input_data]
            raw_15 = np.vstack(raw_rows)
            arr = FlowExtractor.normalize_vector(raw_15)[:, MODEL_FEATURE_INDICES]
            return np.ascontiguousarray(arr, dtype=np.float32)

        arr = np.asarray(input_data, dtype=np.float32)
        if arr.ndim == 0:
            raise ValueError(f"Expected 1D or 2D array, got scalar or 0D array with shape {arr.shape}.")
        if arr.ndim == 1:
            arr = arr.reshape(1, -1) if arr.size > 0 else arr.reshape(0, 0)
        if arr.ndim != 2:
            raise ValueError(f"Expected 2D array after reshape, got {arr.ndim}D array with shape {arr.shape}.")
        if arr.shape[1] not in (13, 15):
            raise ValueError(f"Expected 15 or 13 features, got shape {arr.shape}")

        if arr.shape[1] == 15:
            arr = FlowExtractor.normalize_vector(arr)[:, MODEL_FEATURE_INDICES]
        else:
            arr = np.nan_to_num(arr, nan=0.0, posinf=0.0, neginf=-1.0)
            arr = np.maximum(arr, -1.0)
        return np.ascontiguousarray(arr, dtype=np.float32)

    def predict(self, input_data: Any) -> Dict[str, Any]:
        """Perform inference on single flow and return structured classification packet."""
        x = self.preprocess(input_data)
        if x.shape[0] != 1:
            raise ValueError(
                f"predict() only accepts single flow vector of shape (1, 15) or (15,). For batches, use predict_batch(). (Got batch size {x.shape[0]})"
            )
        t0 = time.perf_counter_ns()
        raw_out = self.session.run(None, {self.input_name: x})[0]
        latency_us = (time.perf_counter_ns() - t0) / 1000.0

        probs = np.asarray(raw_out[0], dtype=np.float32)
        portscan_prob = float(probs[1]) if len(probs) > 1 else float(probs[0])
        pred = 1 if portscan_prob >= self.threshold else 0
        label = CLASS_LABELS.get(pred, str(pred))
        return {
            "prediction": pred,
            "label": label,
            "confidence": portscan_prob if pred == 1 else (1.0 - portscan_prob),
            "probabilities": [float(p) for p in probs],
            "latency_us": round(latency_us, 2),
        }

    def predict_flow(self, flow_input: Any) -> Tuple[int, float, float]:
        """Classify single flow. Returns (label, portscan_probability, latency_ms)."""
        x = self.preprocess(flow_input)
        if x.shape[0] != 1:
            raise ValueError(
                f"predict_flow() only accepts single flow vector of shape (1, 15) or (15,). For batches, use predict_batch(). (Got batch size {x.shape[0]})"
            )
        t0 = time.perf_counter_ns()
        raw_out = self.session.run(None, {self.input_name: x})[0]
        latency_ms = (time.perf_counter_ns() - t0) / 1_000_000.0

        probs = np.asarray(raw_out[0], dtype=np.float32)
        portscan_prob = float(probs[1]) if len(probs) > 1 else float(probs[0])
        label = 1 if portscan_prob >= self.threshold else 0
        return label, portscan_prob, latency_ms

    def predict_batch(self, batch_data: Any) -> Tuple[np.ndarray, np.ndarray, float]:
        """Classify batch of flows. Returns (labels, portscan_probabilities, latency_ms)."""
        x = self.preprocess(batch_data)
        if x.shape[0] == 0:
            raise ValueError("predict_batch() requires non-empty batch data (received 0 samples).")
        t0 = time.perf_counter_ns()
        raw_out = self.session.run(None, {self.input_name: x})[0]
        latency_ms = (time.perf_counter_ns() - t0) / 1_000_000.0

        probs = np.asarray(raw_out, dtype=np.float32)
        portscan_probs = probs[:, 1] if probs.shape[1] > 1 else probs[:, 0]
        labels = (portscan_probs >= self.threshold).astype(np.int64)
        return labels, portscan_probs, latency_ms

    def get_model_info(self) -> Dict[str, Any]:
        """Return metadata about the loaded ONNX model."""
        size_kb = self.model_path.stat().st_size / 1024.0 if self.model_path.is_file() else 0.0
        return {
            "model_path": str(self.model_path),
            "model_name": self.model_path.name,
            "mode": self.mode,
            "size_kb": round(size_kb, 2),
            "threshold": self.threshold,
            "input_name": self.input_name,
            "labels": CLASS_LABELS,
        }

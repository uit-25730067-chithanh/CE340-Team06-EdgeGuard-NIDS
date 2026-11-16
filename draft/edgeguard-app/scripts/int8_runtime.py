"""
Phase 04: lượng tử hóa và chạy mô hình ONNX trên ONNX Runtime CPU.

  - `quantize_all`: tạo 3 phương án trong thư mục tạm không dấu (`onnxruntime.quantization` báo lỗi
    `*-inferred.onnx` khi đường dẫn có dấu tiếng Việt): dynamic `QUInt8`, static QOperator, static QDQ.
    Hai bản static hiệu chỉnh MinMax trên phần train và giữ nút Softmax ở FP32.
  - `make_session`, `predict`: SessionOptions luồng đơn tuần tự, mặc định suy luận batch 1 như ứng dụng.
  - `weight_bytes`, `model_info`, `interleaved_latency`: kích thước, đồ thị và độ trễ đo xen kẽ.
"""

import hashlib
import shutil
import tempfile
import time
from pathlib import Path

import numpy as np
import onnx
import onnxruntime as ort
from onnx import numpy_helper
from onnxruntime.quantization import (
    CalibrationDataReader, CalibrationMethod, QuantFormat, QuantType, quantize_dynamic, quantize_static,
)

INPUT_NAME = "flow_features"
METHODS = ("dynamic_quint8", "static_qoperator", "static_qdq")


class TrainCalibrationReader(CalibrationDataReader):
    """Đưa phần train vào bộ hiệu chỉnh theo batch; không bao giờ dùng holdout hay tập mở rộng."""

    def __init__(self, x_train: np.ndarray, batch_size: int = 64):
        self._batches = [x_train[i:i + batch_size].astype(np.float32) for i in range(0, len(x_train), batch_size)]
        self._it = iter(self._batches)

    def get_next(self):
        batch = next(self._it, None)
        return None if batch is None else {INPUT_NAME: batch}

    def rewind(self):
        self._it = iter(self._batches)


def quantize_all(fp32_path: Path, x_train: np.ndarray, out_dir: Path) -> dict:
    """Lượng tử hóa trong thư mục tạm ASCII rồi chép kết quả sang `out_dir`; trả về {phương án: đường dẫn}."""
    work = Path(tempfile.mkdtemp(prefix="edgeguard_q_"))
    try:
        src = work / "fp32.onnx"
        shutil.copy(fp32_path, src)
        quantize_dynamic(str(src), str(work / "dynamic_quint8.onnx"), weight_type=QuantType.QUInt8)
        # Giữ Softmax ở FP32: nếu lượng tử hóa, xác suất ra uint8 bước 1/255, tổng chỉ còn 254/255 và
        # chỉ còn khoảng 20 mức xác suất (đo 16/11/2026); bỏ riêng nút này không đổi accuracy hay độ trễ.
        softmax_nodes = [n.name for n in onnx.load(str(src)).graph.node if n.op_type == "Softmax"]
        for name, fmt in (("static_qoperator", QuantFormat.QOperator), ("static_qdq", QuantFormat.QDQ)):
            quantize_static(
                str(src), str(work / f"{name}.onnx"), TrainCalibrationReader(x_train),
                quant_format=fmt, activation_type=QuantType.QUInt8, weight_type=QuantType.QInt8,
                calibrate_method=CalibrationMethod.MinMax, nodes_to_exclude=softmax_nodes,
            )
        out = {}
        for name in METHODS:
            dst = out_dir / f"{name}.onnx"
            shutil.copy(work / f"{name}.onnx", dst)
            out[name] = dst
        return out
    finally:
        shutil.rmtree(work, ignore_errors=True)


def make_session(path: Path) -> ort.InferenceSession:
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 1
    opts.inter_op_num_threads = 1
    opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
    return ort.InferenceSession(str(path), sess_options=opts, providers=["CPUExecutionProvider"])


def predict(sess: ort.InferenceSession, x: np.ndarray, chunk: int = 1) -> np.ndarray:
    """Mặc định batch 1 như lúc triển khai; `chunk` lớn hơn chỉ dùng để kiểm tra độ phụ thuộc batch."""
    return np.concatenate([sess.run(None, {INPUT_NAME: x[i:i + chunk]})[0] for i in range(0, len(x), chunk)])


def weight_bytes(path: Path) -> int:
    """Tổng byte của mọi initializer (trọng số, bias, scale, zero point) trong đồ thị."""
    return int(sum(numpy_helper.to_array(t).nbytes for t in onnx.load(str(path)).graph.initializer))


def model_info(path: Path) -> dict:
    model = onnx.load(str(path))
    onnx.checker.check_model(model)
    ops = sorted({n.op_type for n in model.graph.node})
    return {
        "file_bytes": path.stat().st_size,
        "file_kb": round(path.stat().st_size / 1024.0, 2),
        "weight_bytes": weight_bytes(path),
        "ir_version": int(model.ir_version),
        "opset": {(o.domain or "ai.onnx"): int(o.version) for o in model.opset_import},
        "op_types": ops,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def interleaved_latency(paths: dict, x: np.ndarray, runs: int, warmup: int = 200) -> dict:
    """Đo batch 1, các mô hình chạy xen kẽ trong cùng vòng lặp (đổi thứ tự mỗi vòng) để cùng chịu nhiễu hệ thống."""
    sessions = {name: make_session(p) for name, p in paths.items()}
    rows = [x[i:i + 1] for i in range(len(x))]
    names = list(sessions)
    for i in range(warmup):
        for name in names:
            sessions[name].run(None, {INPUT_NAME: rows[i % len(rows)]})
    samples = {name: np.empty(runs, dtype=np.float64) for name in names}
    for i in range(runs):
        row = rows[i % len(rows)]
        order = names[i % len(names):] + names[:i % len(names)]
        for name in order:
            t0 = time.perf_counter_ns()
            sessions[name].run(None, {INPUT_NAME: row})
            samples[name][i] = (time.perf_counter_ns() - t0) / 1e6
    return {
        name: {"runs": runs, "median_ms": float(np.median(s)), "p95_ms": float(np.percentile(s, 95)),
               "mean_ms": float(s.mean())}
        for name, s in samples.items()
    }

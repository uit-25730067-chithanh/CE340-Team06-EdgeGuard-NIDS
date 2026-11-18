---
phase: "01"
title: "Xây Dựng InferenceEngine Module & Cấu Hình ONNX Runtime CPU"
status: completed
priority: P0
effort: "1h"
owner: "Đặng Chí Thanh (25730067 - Architecture Lead)"
dependencies: []
---

# Phase 01: Xây Dựng InferenceEngine Module & Cấu Hình ONNX Runtime CPU

> **Kế hoạch mẹ:** [plan.md](./plan.md)  
> **Người thực hiện chính:** Đặng Chí Thanh (`25730067`)  
> **Trạng thái:** Completed  

---

## 1. MỤC TIÊU KỸ THUẬT

1. Xây dựng lớp `InferenceEngine` trong `draft/edgeguard-app/src/engine/inference_engine.py` đáp ứng Clean Architecture.
2. Cấu hình ONNX Runtime CPU luồng đơn tuần tự:
   - `intra_op_num_threads = 1`
   - `inter_op_num_threads = 1`
   - `execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL`
   - `providers = ['CPUExecutionProvider']`
   - `graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL`
3. Hỗ trợ nạp động cả 2 chế độ mô hình (`int8` và `fp32`) hoặc truyền đường dẫn tùy biến.
4. Xử lý ngoại lệ an toàn (Graceful Exception Handling) khi không tìm thấy tệp mô hình ONNX (`FileNotFoundError`).
5. Hỗ trợ đa hình đầu vào linh hoạt cho phương thức `preprocess()`:
   - Nhận mảng 15 đặc trưng thô: Tự động chuẩn hóa qua `FlowExtractor.normalize_vector()` và trích xuất 13 chiều bằng `MODEL_FEATURE_INDICES`.
   - Nhận mảng 13 đặc trưng đã chuẩn hóa: Kiểm tra chiều và khử giá trị NaN/Inf.
   - Nhận đối tượng luồng `FlowRecord`: Bóc tách thuộc tính của luồng, tính toán các đặc trưng thời gian thực và trả về vector 13 chiều cho mô hình.
6. Đo lường độ trễ suy luận mỗi luồng bằng đồng hồ độ phân giải cao `time.perf_counter_ns()`.
7. Xuất khẩu sạch sẽ qua `draft/edgeguard-app/src/engine/__init__.py`.
8. Đảm bảo toàn bộ tệp mã nguồn dưới 200 dòng mã (`< 200` lines).

---

## 2. THIẾT KẾ KIẾN TRÚC & GIAO DIỆN LỚP (CLASS DESIGN)

```python
class InferenceEngine:
    """Edge AI ONNX CPU Inference Engine for real-time network flow classification."""

    def __init__(
        self,
        model_path: Optional[Union[str, Path]] = None,
        mode: str = "int8",
        threshold: float = 0.70,
    ) -> None: ...

    def preprocess(self, input_data: Any) -> np.ndarray:
        """Convert 15-vector, 13-vector, or FlowRecord into float32 (N, 13) array."""
        ...

    def predict_flow(self, flow_input: Any) -> Tuple[int, float, float]:
        """Classify single flow. Returns (label, portscan_probability, latency_ms)."""
        ...

    def predict_batch(self, batch_input: Any) -> Tuple[np.ndarray, np.ndarray, float]:
        """Classify batch of flows. Returns (labels, probabilities, latency_ms)."""
        ...

    def get_model_info(self) -> Dict[str, Any]:
        """Return metadata of loaded model (path, size, mode, threshold, input_name)."""
        ...
```

---

## 3. DANH MỤC CÔNG VIỆC CẦN THỰC HIỆN (TODO LIST)

- [x] Cập nhật `draft/edgeguard-app/src/engine/inference_engine.py`:
  - [x] Khắc phục việc thiếu import `Any` trong module typing.
  - [x] Bổ sung cơ chế nhận diện `FlowRecord` trong hàm `preprocess()`.
  - [x] Chuẩn hóa việc sử dụng `time.perf_counter_ns()` tính toán độ trễ microsecond chính xác.
  - [x] Bổ sung phương thức `predict_batch()` hỗ trợ suy luận theo lô khi cần.
  - [x] Kiểm tra số dòng mã luôn < 200 dòng.
- [x] Cập nhật `draft/edgeguard-app/src/engine/__init__.py`:
  - [x] Export `InferenceEngine` cùng với `BenchmarkHarness` (chuẩn bị cho Phase 02).
- [x] Chạy kiểm tra cú pháp và kiểu dữ liệu:
  ```bash
  python3 -c "from src.engine.inference_engine import InferenceEngine; e = InferenceEngine(mode='int8'); print(e.get_model_info())"
  ```

---

## 4. TIÊU CHÍ CHẤP THUẬN (ACCEPTANCE CRITERIA)

1. `InferenceEngine(mode='int8')` khởi tạo thành công với tệp `edgeguard_int8.onnx`.
2. `InferenceEngine(mode='fp32')` khởi tạo thành công với tệp `edgeguard_fp32.onnx`.
3. Khi khởi tạo với đường dẫn không tồn tại, văng lỗi `FileNotFoundError` rõ ràng.
4. Đầu vào 15 chiều, 13 chiều và `FlowRecord` đều cho kết quả xác suất hợp lệ (tổng xác suất 2 lớp xấp xỉ 1.0).
5. Kích thước file `inference_engine.py` nghiêm ngặt < 200 dòng.

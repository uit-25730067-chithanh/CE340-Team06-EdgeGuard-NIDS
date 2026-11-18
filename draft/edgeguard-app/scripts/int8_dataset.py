"""
Phase 04: dữ liệu cho lượng tử hóa và đánh giá INT8.

  - `load_split`: tách train/test giống hệt `train_baseline_fp32.py` (80/20 phân tầng, seed 42). Dữ liệu hiệu
    chỉnh chỉ lấy từ phần train; phần test (400 mẫu holdout) chỉ dùng để đánh giá.
  - `load_extended`: tái tạo đúng quy trình lọc của `prepare_dataset.py` trên CSV CIC-IDS2017 gốc, bỏ 2,000 dòng
    đã lấy mẫu (kiểm tra khớp từng dòng với `features_15_dim.csv`), còn lại toàn bộ luồng chưa dùng
    (107,689 BENIGN, 922 PortScan).
  - `count_floored_rows`: số luồng có giá trị thô < -1 ở các cột mô hình. Giá trị âm hợp lệ duy nhất là -1
    (`init_bwd_win_byts`); nhỏ hơn là lỗi đo của CIC, `normalize_vector` cắt về -1 (trước bản sửa thì giữ nguyên).
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

APP_DIR = Path(__file__).resolve().parents[1]
REPO_DIR = APP_DIR.parents[1]
for _p in (APP_DIR, APP_DIR / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
from src.config import FEATURE_NAMES_15, MODEL_FEATURE_INDICES, RANDOM_STATE  # noqa: E402
from src.features.flow_extractor import NEGATIVE_FLOOR, FlowExtractor  # noqa: E402

TEST_SIZE = 0.2
DEFAULT_CIC_CSV = REPO_DIR / "tmp" / "cicids2017" / "MachineLearningCVE" / "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv"


def preprocess(raw: np.ndarray) -> np.ndarray:
    """Chọn 13 cột đầu vào mô hình rồi chuẩn hóa bằng đúng hàm của FlowExtractor."""
    return FlowExtractor.normalize_vector(np.asarray(raw, dtype=np.float32)[:, MODEL_FEATURE_INDICES])


def load_split(data_path: Path):
    """Trả về `x_train, y_train, x_test, y_test` đã chuẩn hóa, 13 cột."""
    from sklearn.model_selection import train_test_split

    df = pd.read_csv(data_path)
    raw = df[FEATURE_NAMES_15].to_numpy(dtype=np.float64)
    y = df["label"].to_numpy(dtype=np.int64)
    raw_tr, raw_te, y_tr, y_te = train_test_split(raw, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE)
    return preprocess(raw_tr), y_tr, preprocess(raw_te), y_te


def load_extended(cic_csv: Path, processed_csv: Path, return_raw: bool = False):
    """Toàn bộ luồng CIC đã lọc như Phase 01 nhưng KHÔNG nằm trong 2,000 mẫu huấn luyện/holdout.

    Trả về `x, y` (đã chuẩn hóa, 13 cột); `return_raw=True` trả thêm giá trị thô 15 cột trước chuẩn hóa.
    """
    import prepare_dataset as P

    df = pd.read_csv(cic_csv, encoding="utf-8", encoding_errors="replace", low_memory=False)
    df.columns = [c.strip() for c in df.columns]
    data = df[[*P.COLUMN_MAP, "Label"]].rename(columns=P.COLUMN_MAP)
    data["Label"] = data["Label"].str.strip()
    data = data[data["Label"].isin(P.LABEL_TO_INT)].copy()
    data[FEATURE_NAMES_15] = data[FEATURE_NAMES_15].apply(pd.to_numeric, errors="coerce")
    bad = data[FEATURE_NAMES_15].isna().any(axis=1) | np.isinf(data[FEATURE_NAMES_15]).any(axis=1)
    data = data[~bad].drop_duplicates()
    sampled_idx = data.groupby("Label", group_keys=False).sample(n=P.PER_CLASS, random_state=RANDOM_STATE).index

    # Tái tạo phải khớp từng dòng với features_15_dim.csv, nếu không tập "chưa dùng" sẽ lẫn mẫu đã huấn luyện.
    processed = pd.read_csv(processed_csv)
    redo = data.loc[sampled_idx, FEATURE_NAMES_15].to_numpy(dtype=np.float64)
    saved = processed[FEATURE_NAMES_15].to_numpy(dtype=np.float64)
    redo_sorted = redo[np.lexsort(redo.T[::-1])]
    saved_sorted = saved[np.lexsort(saved.T[::-1])]
    if redo.shape != saved.shape or not np.allclose(redo_sorted, saved_sorted, rtol=1e-9, atol=0.0):
        raise SystemExit("[ERROR] Không tái tạo được 2,000 mẫu của features_15_dim.csv; dừng để tránh rò rỉ dữ liệu")

    rest = data.drop(index=sampled_idx)
    y = rest["Label"].map(P.LABEL_TO_INT).to_numpy(dtype=np.int64)
    raw = rest[FEATURE_NAMES_15].to_numpy(dtype=np.float64)
    return (preprocess(raw), y, raw) if return_raw else (preprocess(raw), y)


def count_floored_rows(raw: np.ndarray) -> int:
    """Số luồng (giá trị thô 15 cột) có ít nhất một cột đầu vào mô hình < -1, tức bị `normalize_vector` cắt về -1."""
    return int((np.asarray(raw)[:, MODEL_FEATURE_INDICES] < NEGATIVE_FLOOR).any(axis=1).sum())

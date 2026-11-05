"""
Empirical Dataset Integrity & Feature Schema Tests for CE340 EdgeGuard NIDS.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
"""

import csv
import math
from pathlib import Path
import pytest
from src.config import FEATURE_NAMES_15, CLASS_LABELS

DATA_FILE = Path(__file__).resolve().parent.parent / "data/raw/cicids2017_sample_flows.csv"


def test_dataset_file_presence_and_size():
    """Verify that sample network flow dataset is physically present on disk and non-empty."""
    assert DATA_FILE.is_file(), f"Dataset file does not exist at {DATA_FILE}"
    size_kb = DATA_FILE.stat().st_size / 1024
    assert size_kb >= 10.0, f"Dataset file is unusually small ({size_kb:.2f} KB)"


def test_dataset_schema_and_column_alignment():
    """Verify that dataset columns match exactly the 15 features + Label in config.py."""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)

    assert header[-1] == "Label", f"Last column must be 'Label', got '{header[-1]}'"
    feature_columns = header[:-1]

    # Verify exactly 15 feature dimensions
    assert len(feature_columns) == 15, f"Expected 15 features, got {len(feature_columns)}"
    assert feature_columns == FEATURE_NAMES_15, (
        f"CSV feature columns differ from config.py FEATURE_NAMES_15!\n"
        f"CSV cols: {feature_columns}\nConfig cols: {FEATURE_NAMES_15}"
    )


def test_dataset_sample_data_integrity():
    """Empirically verify rows for valid numeric ranges, zero NaN/Inf, and valid class labels."""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    assert len(rows) >= 100, f"Expected >= 100 sample flows, got {len(rows)}"
    valid_labels = set(CLASS_LABELS.values()) | {"PortScan"}

    for idx, row in enumerate(rows):
        # 1. Label integrity
        label = row["Label"]
        assert label in valid_labels, f"Row {idx}: Unknown label '{label}'"

        # 2. Features numeric and finite check
        for feat in FEATURE_NAMES_15:
            val_str = row[feat]
            assert val_str != "", f"Row {idx}: Empty string in feature '{feat}'"
            val = float(val_str)
            assert not math.isnan(val), f"Row {idx}: NaN in feature '{feat}'"
            assert not math.isinf(val), f"Row {idx}: Inf in feature '{feat}'"

        # 3. Domain invariant: duration must be non-negative
        duration = float(row["flow_duration"])
        assert duration >= 0.0, f"Row {idx}: Negative flow_duration: {duration}"

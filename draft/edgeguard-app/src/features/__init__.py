"""
Feature extraction and on-device normalization pipeline for EdgeGuard NIDS.
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Phase: Phase 02 (Feature Engineering & On-Device Normalization)
"""

from .flow_extractor import FlowExtractor, FlowRecord

__all__ = ["FlowExtractor", "FlowRecord"]

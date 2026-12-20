"""Data and evaluation helpers for FIT4112 Lab 3."""
from pathlib import Path

import pandas as pd
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score

from .pm25_hourly import (
    FULL_FEATURES,
    generate_demo,
    make_model_frame,
    prepare_hourly,
    time_split,
)

THRESHOLD = 75.0  # µg/m³, ngưỡng minh họa trên dữ liệu giả lập


def prepare_demo(root):
    path = Path(root) / "data/raw/demo_pm25_hourly.csv"
    if not path.exists():
        generate_demo(path)
    return make_model_frame(prepare_hourly(pd.read_csv(path)))


def split_for_classification(frame):
    """Giữ cùng tập test với Lab 04 và tách validation từ phần train."""
    development, test = time_split(frame)
    train, validation = time_split(development)
    return train, validation, test


def labels(pm25):
    """Nhãn 1 khi số đo lớn hơn ngưỡng minh họa."""
    return pm25.gt(THRESHOLD).astype(int)


def evaluate(actual, predicted):
    tn, fp, fn, tp = confusion_matrix(actual, predicted, labels=[0, 1]).ravel()
    return {
        "precision": precision_score(actual, predicted, zero_division=0),
        "recall": recall_score(actual, predicted, zero_division=0),
        "f1": f1_score(actual, predicted, zero_division=0),
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "TP": tp,
    }

"""Kiểm tra tập dữ liệu và kết nối với bài dự báo."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.lab3 import FULL_FEATURES, evaluate, labels, prepare_demo, split_for_classification
from src.pm25_hourly import prepare_hourly, time_split

with TemporaryDirectory() as directory:
    root = Path(directory)
    frame = prepare_demo(root)
    train, validation, test = split_for_classification(frame)
    assert train["datetime"].max() < validation["datetime"].min()
    assert validation["datetime"].max() < test["datetime"].min()
    pd.testing.assert_frame_equal(test, time_split(frame)[1])
    assert labels(pd.Series([74.9, 75.0, 75.1])).tolist() == [0, 0, 1]
    assert all(labels(part["y"]).nunique() == 2 for part in (train, validation, test))
    assert "y" not in FULL_FEATURES

    hourly = prepare_hourly(pd.read_csv(root / "data/raw/demo_pm25_hourly.csv"))
    observed = hourly.set_index("datetime")
    assert observed.loc[frame["datetime"], "observed_target"].all()
    earlier = frame["datetime"] - pd.Timedelta(hours=1)
    assert (frame["lag_1"].to_numpy() == observed.loc[earlier, "pm25"].to_numpy()).all()

    model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
    model.fit(train[FULL_FEATURES], labels(train["y"]))
    scores = evaluate(labels(validation["y"]), model.predict(validation[FULL_FEATURES]))
    assert sum(scores[key] for key in ("TN", "FP", "FN", "TP")) == len(validation)

print("PASS: original observations, causal lags, threshold, chronological split, K-NN.")

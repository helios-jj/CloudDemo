"""Đánh giá và huấn luyện Random Forest trên đặc trưng của 2.000 tệp thật (app/features.csv).

Cách dùng:  python train.py
"""
import os
import sys

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "app"))
import classifier as c


def main():
    data = np.loadtxt(c.DATA_PATH, delimiter=",", skiprows=1)
    X, y, groups = data[:, :9], data[:, 9].astype(int), data[:, 10]
    pred = cross_val_predict(RandomForestClassifier(n_estimators=120, random_state=7), X, y,
                             groups=groups, cv=StratifiedGroupKFold(5, shuffle=True, random_state=7))
    print("Kiểm định chéo 5 phần, tách theo nguồn:")
    print(classification_report(y, pred, target_names=c.LABELS, digits=3))
    c.train()
    print(f"Đã lưu mô hình: {c.MODEL_PATH}")


if __name__ == "__main__":
    main()

"""Huấn luyện và đánh giá mô hình Random Forest của bộ phân loại.

Cách dùng:
    python train.py                 # huấn luyện trên dữ liệu mô phỏng, in kết quả
    python train.py --seed 7 --per-class 600

Lưu ý: dữ liệu ở đây là dữ liệu MÔ PHỎNG sinh bởi classifier.train() (xem DATA.md).
Con số in ra chỉ cho thấy mô hình học được dữ liệu mô phỏng, KHÔNG phải độ chính xác
trên kho mã thực tế. Muốn có số liệu thực nghiệm cần bộ dữ liệu gán nhãn thật.
"""
import argparse
import os
import sys

import numpy as np
from sklearn.model_selection import cross_val_score

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "app"))
import classifier as c


def build_dataset(seed, per_class):
    """Sinh lại đúng bộ đặc trưng mô phỏng mà classifier.train() dùng."""
    rng = np.random.default_rng(seed)
    X, y = [], []
    for _ in range(per_class):
        X.append([int(np.exp(rng.uniform(np.log(10), np.log(4000)))), rng.uniform(18, 75), rng.integers(60, 260),
                  rng.uniform(.14, .30), rng.uniform(0, .3), 0, rng.random() < .05, 0, 0]); y.append(0)
        X.append([rng.integers(300, 6000), rng.uniform(25, 90), rng.integers(100, 9000), rng.uniform(.20, .45),
                  rng.uniform(.1, .5), 0, rng.random() < .7, rng.random() < .5, 0]); y.append(1)
        X.append([rng.integers(50, 5000), rng.uniform(40, 140), rng.integers(100, 600), rng.uniform(.25, .45),
                  rng.uniform(0, .1), rng.random() < .9, 0, 0, rng.random() < .5]); y.append(2)
    return np.array(X, float), np.array(y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--per-class", type=int, default=600)
    args = ap.parse_args()

    X, y = build_dataset(args.seed, args.per_class)
    print(f"Số mẫu: {len(y)} ({args.per_class} mẫu mỗi nhãn: {', '.join(c.LABELS)})")

    from sklearn.ensemble import RandomForestClassifier
    scores = cross_val_score(RandomForestClassifier(n_estimators=120, random_state=args.seed), X, y, cv=5)
    print(f"Kiểm định chéo 5 phần: {scores.mean():.3f} ± {scores.std():.3f} (trên dữ liệu mô phỏng)")

    c.train(seed=args.seed, per_class=args.per_class)
    print(f"Đã lưu mô hình: {c.MODEL_PATH}")


if __name__ == "__main__":
    main()

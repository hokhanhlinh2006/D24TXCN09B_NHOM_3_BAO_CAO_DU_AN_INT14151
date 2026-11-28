#!/usr/bin/env python3
"""
Huấn luyện và đánh giá mô hình Random Forest phân loại Spam.
Trích xuất đặc trưng: TF-IDF (1-2 ngrams, 5000 max_features).
Mô hình: RandomForestClassifier (200 trees, random_state=42).
"""

import json
from pathlib import Path
import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from dataset import load_and_preprocess_data

def train_random_forest():
    print("==================================================")
    print("HUẤN LUYỆN MÔ HÌNH RANDOM FOREST PHÂN LOẠI SPAM")
    print("==================================================")
    
    # 1. Nạp dữ liệu qua data pipeline
    X_train, X_test, y_train, y_test, df = load_and_preprocess_data(test_size=0.20, random_state=42)
    print(f"[1] Dữ liệu: {len(X_train)} mẫu Train, {len(X_test)} mẫu Test.")

    # 2. Xây dựng Pipeline: TF-IDF + RandomForestClassifier
    print("[2] Khởi tạo Pipeline TF-IDF + Random Forest (200 cây quyết định)...")
    tfidf = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        stop_words="english",
        sublinear_tf=True
    )
    rf = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        min_samples_split=2,
        random_state=42,
        n_jobs=-1
    )

    pipeline = Pipeline([
        ("tfidf", tfidf),
        ("classifier", rf)
    ])

    # 3. Huấn luyện mô hình
    print("[3] Bắt đầu quá trình huấn luyện Random Forest...")
    pipeline.fit(X_train, y_train)
    print("    -> Huấn luyện thành công!")

    # 4. Đánh giá trên tập kiểm thử (Test set hoàn toàn độc lập)
    print("[4] Đánh giá hiệu năng trên tập Test...")
    y_pred = pipeline.predict(X_test)

    acc = float(accuracy_score(y_test, y_pred))
    prec = float(precision_score(y_test, y_pred, pos_label="spam"))
    rec = float(recall_score(y_test, y_pred, pos_label="spam"))
    f1 = float(f1_score(y_test, y_pred, pos_label="spam"))
    cm = confusion_matrix(y_test, y_pred, labels=["ham", "spam"]).tolist()
    report = classification_report(y_test, y_pred, output_dict=True)

    print("\n========== KẾT QUẢ ĐÁNH GIÁ THỰC TẾ (RANDOM FOREST) ==========")
    print(f"Accuracy : {acc * 100:.2f}%")
    print(f"Precision: {prec * 100:.2f}% (Nhãn Spam)")
    print(f"Recall   : {rec * 100:.2f}% (Nhãn Spam)")
    print(f"F1-score : {f1 * 100:.2f}% (Nhãn Spam)")
    print("Confusion Matrix (Hàng: Thực tế, Cột: Dự đoán):")
    print(f"              Dự đoán Ham    Dự đoán Spam")
    print(f"Thực tế Ham        {cm[0][0]:<14}{cm[0][1]}")
    print(f"Thực tế Spam       {cm[1][0]:<14}{cm[1][1]}")
    print("===============================================================\n")

    # 5. Lưu mô hình và số liệu đánh giá
    output_dir = Path(__file__).resolve().parent / "saved_models"
    output_dir.mkdir(parents=True, exist_ok=True)

    model_path = output_dir / "rf_pipeline.joblib"
    metrics_path = output_dir / "rf_metrics.json"

    joblib.dump(pipeline, model_path)
    print(f"[5] Đã lưu model tại: {model_path}")

    metrics_data = {
        "model_name": "Random Forest",
        "algorithm": "RandomForestClassifier (n_estimators=200)",
        "feature_extractor": "TF-IDF (1-2 ngrams, 5000 max_features)",
        "train_samples": len(X_train),
        "test_samples": len(X_test),
        "accuracy": acc,
        "precision": prec,
        "recall": rec,
        "f1_score": f1,
        "confusion_matrix": {
            "labels": ["ham", "spam"],
            "matrix": cm,
            "tn": cm[0][0],
            "fp": cm[0][1],
            "fn": cm[1][0],
            "tp": cm[1][1]
        },
        "classification_report": report
    }

    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2, ensure_ascii=False)
    print(f"    Đã lưu chỉ số tại: {metrics_path}")

if __name__ == "__main__":
    train_random_forest()

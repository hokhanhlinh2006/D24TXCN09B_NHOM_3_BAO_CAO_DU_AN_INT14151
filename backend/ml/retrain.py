#!/usr/bin/env python3
"""
MLOps Feedback-driven Retraining Pipeline.
Quy trình tự động hóa học lại mô hình từ phản hồi thực tế của người dùng:
1. Đọc dữ liệu phản hồi đã gắn nhãn đúng từ bảng `feedbacks` trong SQLite.
2. Trích xuất các mẫu Edge Case mà AI từng dự đoán nhầm.
3. Hợp nhất vào tập dữ liệu gốc (Data Augmentation).
4. Huấn luyện phiên bản mô hình mới với Versioning (vd: v1.1.0).
5. Đánh giá chất lượng mô hình trên tập kiểm thử độc lập (Regression Gate).
6. Nếu mô hình mới đạt chuẩn, ghi vào Model Registry và thăng cấp (Promote) lên Production.
"""

import argparse
from datetime import datetime
import json
from pathlib import Path
import sqlite3
import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from dataset import clean_text, load_and_preprocess_data

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "antispam.db"
SAVED_MODELS_DIR = BASE_DIR / "ml" / "saved_models"
REGISTRY_PATH = SAVED_MODELS_DIR / "model_registry.json"

def load_feedbacks():
    """Trích xuất danh sách phản hồi người dùng từ cơ sở dữ liệu SQLite."""
    if not DB_PATH.exists():
        print(f"[Retrain] Không tìm thấy database tại {DB_PATH}.")
        return []

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id, message_text, actual_label, user_note, created_at FROM feedbacks WHERE actual_label IN ('spam', 'ham')")
    rows = cur.fetchall()
    conn.close()

    feedbacks = [
        {"id": r[0], "message": r[1], "label": r[2].lower().strip(), "note": r[3], "date": r[4]}
        for r in rows
    ]
    return feedbacks

def update_registry(new_entry, promote=True):
    """Cập nhật Model Registry phiên bản mô hình."""
    registry = {"project": "Smart Anti-Spam", "active_production_model": "", "models": []}
    if REGISTRY_PATH.exists():
        try:
            with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
                registry = json.load(f)
        except Exception:
            pass

    if promote:
        for m in registry.get("models", []):
            if m.get("model_type") == new_entry["model_type"] and m.get("status") == "production":
                m["status"] = "archived"
        new_entry["status"] = "production"
        registry["active_production_model"] = f"{new_entry['model_type']}_v{new_entry['version']}"
    else:
        new_entry["status"] = "candidate"

    registry.setdefault("models", []).append(new_entry)

    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)
    print(f"[Retrain] Đã cập nhật Model Registry tại: {REGISTRY_PATH}")

def run_retraining(model_type="svm", min_feedbacks=1, force=False):
    print("==================================================================")
    print(f"BẮT ĐẦU QUY TRÌNH RETRAINING DỰA TRÊN PHẢN HỒI NGƯỜI DÙNG ({model_type.upper()})")
    print("==================================================================")

    # 1. Thu thập phản hồi
    feedbacks = load_feedbacks()
    print(f"[1] Tìm thấy {len(feedbacks)} phản hồi người dùng trong SQLite.")

    if len(feedbacks) < min_feedbacks and not force:
        print(f"[!] Số lượng phản hồi ({len(feedbacks)}) chưa đủ ngưỡng tối thiểu ({min_feedbacks}).")
        print("    Dừng quy trình để tích lũy thêm dữ liệu phản hồi.")
        return False

    # 2. Chuẩn bị tập Train gốc và Test độc lập
    X_train_orig, X_test, y_train_orig, y_test, df_orig = load_and_preprocess_data(test_size=0.20, random_state=42)
    print(f"[2] Dữ liệu gốc: {len(X_train_orig)} mẫu Train, {len(X_test)} mẫu Test.")

    # 3. Hợp nhất dữ liệu phản hồi vào tập Train (Feedback Augmentation)
    new_texts = [clean_text(fb["message"]) for fb in feedbacks]
    new_labels = [fb["label"] for fb in feedbacks]

    feedback_df = pd.DataFrame({"message": new_texts, "label": new_labels})
    X_train_augmented = pd.concat([X_train_orig, feedback_df["message"]], ignore_index=True)
    y_train_augmented = pd.concat([y_train_orig, feedback_df["label"]], ignore_index=True)

    print(f"[3] Đã hợp nhất {len(feedbacks)} mẫu phản hồi vào tập huấn luyện.")
    print(f"    Tổng số mẫu tập Train mới: {len(X_train_augmented)}")

    # 4. Huấn luyện mô hình phiên bản mới
    print("[4] Huấn luyện mô hình mới...")
    tfidf = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
    base_svc = LinearSVC(C=1.0, random_state=42, max_iter=2000)
    calibrated_svc = CalibratedClassifierCV(estimator=base_svc, cv=5)

    pipeline = Pipeline([
        ("tfidf", tfidf),
        ("classifier", calibrated_svc)
    ])
    pipeline.fit(X_train_augmented, y_train_augmented)

    # 5. Đánh giá chất lượng trên tập Test
    print("[5] Đánh giá trên tập kiểm thử Test độc lập...")
    y_pred = pipeline.predict(X_test)

    acc = float(accuracy_score(y_test, y_pred))
    prec = float(precision_score(y_test, y_pred, pos_label="spam"))
    rec = float(recall_score(y_test, y_pred, pos_label="spam"))
    f1 = float(f1_score(y_test, y_pred, pos_label="spam"))
    cm = confusion_matrix(y_test, y_pred, labels=["ham", "spam"]).tolist()

    print(f"    Accuracy : {acc * 100:.2f}%")
    print(f"    Precision: {prec * 100:.2f}%")
    print(f"    Recall   : {rec * 100:.2f}%")
    print(f"    F1-Score : {f1 * 100:.2f}%")

    # 6. Model Validation Gate (Kiểm tra chặn thụt lùi chất lượng)
    BASELINE_ACC = 0.9800
    if acc < BASELINE_ACC:
        print(f"[!] CẢNH BÁO: Accuracy ({acc:.4f}) thấp hơn ngưỡng cơ sở ({BASELINE_ACC}). Không thăng cấp mô hình.")
        return False

    # 7. Đặt phiên bản và lưu trữ
    now_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    version = f"1.1.{now_str[:8]}"
    model_filename = f"svm_pipeline_v{version}.joblib"
    saved_model_path = SAVED_MODELS_DIR / model_filename

    joblib.dump(pipeline, saved_model_path)
    print(f"[6] Đã lưu mô hình mới tại: {saved_model_path}")

    # Ghi đè vào production model để API Backend tự động áp dụng mô hình mới
    prod_model_path = SAVED_MODELS_DIR / "svm_pipeline.joblib"
    joblib.dump(pipeline, prod_model_path)

    metrics_filename = f"svm_metrics_v{version}.json"
    metrics_path = SAVED_MODELS_DIR / metrics_filename
    metrics_data = {
        "model_name": "Support Vector Machine (Retrained)",
        "version": version,
        "algorithm": "LinearSVC (Calibrated cv=5)",
        "train_samples": len(X_train_augmented),
        "test_samples": len(X_test),
        "feedback_samples_added": len(feedbacks),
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
        }
    }
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2, ensure_ascii=False)

    # Cập nhật metrics chính
    with open(SAVED_MODELS_DIR / "svm_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2, ensure_ascii=False)

    # Cập nhật registry
    registry_entry = {
        "version": version,
        "model_type": model_type,
        "model_name": f"Support Vector Machine (v{version})",
        "artifact_path": f"saved_models/{model_filename}",
        "metrics_path": f"saved_models/{metrics_filename}",
        "trained_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "dataset_source": f"UCI SMS Spam + {len(feedbacks)} Feedbacks",
        "total_samples": len(df_orig) + len(feedbacks),
        "train_samples": len(X_train_augmented),
        "test_samples": len(X_test),
        "feedback_samples_added": len(feedbacks),
        "accuracy": acc,
        "precision": prec,
        "recall": rec,
        "f1_score": f1,
        "status": "production"
    }
    update_registry(registry_entry, promote=True)

    print("\n==================================================================")
    print("HOÀN THÀNH QUY TRÌNH RETRAINING THÀNH CÔNG VÀ THĂNG CẤP LÊN PRODUCTION!")
    print("==================================================================\n")
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MLOps Retraining Pipeline")
    parser.add_argument("--model", type=str, default="svm", help="Mô hình cần huấn luyện lại (svm)")
    parser.add_argument("--min-feedbacks", type=int, default=1, help="Số lượng feedback tối thiểu để kích hoạt retrain")
    parser.add_argument("--force", action="store_true", help="Bắt buộc chạy retrain kể cả khi ít feedback")
    args = parser.parse_args()

    run_retraining(model_type=args.model, min_feedbacks=args.min_feedbacks, force=args.force)

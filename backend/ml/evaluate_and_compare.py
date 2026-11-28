#!/usr/bin/env python3
"""
Đọc kết quả thực nghiệm của các mô hình đã huấn luyện và xuất bảng so sánh tổng hợp.
"""

import json
from pathlib import Path
import pandas as pd

def compare_models():
    saved_models_dir = Path(__file__).resolve().parent / "saved_models"
    metrics_files = {
        "SVM (LinearSVC)": saved_models_dir / "svm_metrics.json",
        "Random Forest": saved_models_dir / "rf_metrics.json",
        "Bi-GRU": saved_models_dir / "bigru_metrics.json",
        "DistilBERT": saved_models_dir / "distilbert_metrics.json"
    }

    results = []

    for name, path in metrics_files.items():
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                cm = data.get("confusion_matrix", {})
                results.append({
                    "Model": name,
                    "Algorithm": data.get("algorithm", name),
                    "Accuracy": f"{data.get('accuracy', 0) * 100:.2f}%",
                    "Precision (Spam)": f"{data.get('precision', 0) * 100:.2f}%",
                    "Recall (Spam)": f"{data.get('recall', 0) * 100:.2f}%",
                    "F1-Score (Spam)": f"{data.get('f1_score', 0) * 100:.2f}%",
                    "TN (Ham đúng)": cm.get("tn", "-"),
                    "FP (Đoán nhầm Spam)": cm.get("fp", "-"),
                    "FN (Bỏ sót Spam)": cm.get("fn", "-"),
                    "TP (Bắt đúng Spam)": cm.get("tp", "-"),
                    "Status": "Đã chạy thực tế"
                })
        else:
            results.append({
                "Model": name,
                "Algorithm": "Deep Learning / Transformer",
                "Accuracy": "Chờ cài PyTorch",
                "Precision (Spam)": "-",
                "Recall (Spam)": "-",
                "F1-Score (Spam)": "-",
                "TN (Ham đúng)": "-",
                "FP (Đoán nhầm Spam)": "-",
                "FN (Bỏ sót Spam)": "-",
                "TP (Bắt đúng Spam)": "-",
                "Status": "Mã nguồn sẵn sàng"
            })

    df = pd.DataFrame(results)

    print("\n======================= BẢNG SO SÁNH CÁC MÔ HÌNH AI =======================")
    print(df.to_string(index=False))
    print("============================================================================\n")

    # Lưu bảng so sánh ra JSON để Frontend Dashboard hoặc Admin có thể đọc
    comparison_file = saved_models_dir / "model_comparison.json"
    with open(comparison_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"Đã lưu bảng so sánh tổng hợp tại: {comparison_file}")

if __name__ == "__main__":
    compare_models()

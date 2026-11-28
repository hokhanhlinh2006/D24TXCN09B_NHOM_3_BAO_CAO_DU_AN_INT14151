#!/usr/bin/env python3
"""
Script phân tích khám phá dữ liệu (EDA) và xuất các biểu đồ trực quan hóa:
1. docs/figures/01_label_distribution.png: Phân bố nhãn Ham vs Spam
2. docs/figures/02_message_length_distribution.png: Phân bố độ dài ký tự tin nhắn
3. docs/figures/03_top_spam_words.png: Top 15 từ khóa xuất hiện nhiều nhất trong tin Spam
4. docs/figures/04_confusion_matrices.png: Ma trận nhầm lẫn thực tế của SVM và Random Forest
5. Đo đạc độ trễ suy luận (Inference Latency Benchmark) trên 100 mẫu.
"""

import json
import time
from pathlib import Path
import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Đường dẫn
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "sms_spam.tsv"
SAVED_MODELS_DIR = BASE_DIR / "ml" / "saved_models"
FIGURES_DIR = BASE_DIR.parent / "docs" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# Cấu hình font và phong cách đồ thị
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cbd5e1'
plt.rcParams['axes.linewidth'] = 0.8

def run_eda_and_generate_figures():
    print("[1] Đang nạp dữ liệu từ:", DATA_PATH)
    df = pd.read_csv(DATA_PATH, sep="\t", header=None, names=["label", "message"], quoting=3)
    df = df.dropna(subset=["label", "message"])
    df["label"] = df["label"].str.strip().str.lower()
    df = df[df["label"].isin(["ham", "spam"])].copy()

    # Tính độ dài ký tự và số từ
    df["char_length"] = df["message"].apply(len)
    df["word_count"] = df["message"].apply(lambda x: len(x.split()))

    ham_df = df[df["label"] == "ham"]
    spam_df = df[df["label"] == "spam"]

    print("\n=== THỐNG KÊ ĐỘ DÀI TIN NHẮN ===")
    print(f"Ham - Trung bình ký tự: {ham_df['char_length'].mean():.1f}, Trung bình số từ: {ham_df['word_count'].mean():.1f}")
    print(f"Spam - Trung bình ký tự: {spam_df['char_length'].mean():.1f}, Trung bình số từ: {spam_df['word_count'].mean():.1f}")

    # ==================== BIỂU ĐỒ 1: PHÂN BỐ NHÃN ====================
    print("\n[2] Xuất Biểu đồ 1: Phân bố nhãn Ham vs Spam...")
    fig, ax = plt.subplots(figsize=(6, 4.5), dpi=300)
    counts = [len(ham_df), len(spam_df)]
    labels = [f"Ham (Hợp lệ)\n{len(ham_df):,} mẫu ({len(ham_df)/len(df)*100:.1f}%)",
              f"Spam (Rác/Độc hại)\n{len(spam_df):,} mẫu ({len(spam_df)/len(df)*100:.1f}%)"]
    colors = ['#10b981', '#ef4444']
    bars = ax.bar(labels, counts, color=colors, width=0.55, edgecolor='#0f172a', linewidth=0.5)
    
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, yval + 70, f"{yval:,}", ha='center', va='bottom', fontsize=10, fontweight='bold')

    ax.set_title("Biểu đồ Phân bố Nhãn trong Tập Dữ liệu SMS Spam Collection", fontsize=11, fontweight='bold', pad=15)
    ax.set_ylabel("Số lượng mẫu tin nhắn", fontsize=10)
    ax.set_ylim(0, 5600)
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    fig1_path = FIGURES_DIR / "01_label_distribution.png"
    plt.savefig(fig1_path)
    plt.close()
    print("    -> Đã lưu tại:", fig1_path)

    # ==================== BIỂU ĐỒ 2: PHÂN BỐ ĐỘ DÀI KÝ TỰ ====================
    print("[3] Xuất Biểu đồ 2: Phân bố độ dài ký tự giữa Ham và Spam...")
    fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
    ax.hist(ham_df['char_length'], bins=50, range=(0, 300), alpha=0.65, label=f"Ham (TB: {ham_df['char_length'].mean():.1f} ký tự)", color='#10b981', edgecolor='white')
    ax.hist(spam_df['char_length'], bins=50, range=(0, 300), alpha=0.75, label=f"Spam (TB: {spam_df['char_length'].mean():.1f} ký tự)", color='#ef4444', edgecolor='white')

    ax.set_title("Biểu đồ Phân bố Độ dài Ký tự (Message Character Length)", fontsize=11, fontweight='bold', pad=15)
    ax.set_xlabel("Độ dài tin nhắn (số ký tự)", fontsize=10)
    ax.set_ylabel("Tần suất xuất hiện", fontsize=10)
    ax.legend(frameon=True, facecolor='white', framealpha=0.9)
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    fig2_path = FIGURES_DIR / "02_message_length_distribution.png"
    plt.savefig(fig2_path)
    plt.close()
    print("    -> Đã lưu tại:", fig2_path)

    # ==================== BIỂU ĐỒ 3: TOP TỪ KHÓA SPAM ====================
    print("[4] Xuất Biểu đồ 3: Top 15 từ khóa xuất hiện nhiều nhất trong tin Spam...")
    from collections import Counter
    import re

    stopwords = set(["to", "a", "you", "in", "for", "is", "of", "and", "the", "your", "on", "have", "with", "that", "at", "from", "be", "this", "my", "or", "are", "me", "it", "so", "we", "can", "ur", "u"])
    spam_words = []
    for msg in spam_df["message"]:
        words = re.findall(r'\b[a-zA-Z]{3,}\b', msg.lower())
        spam_words.extend([w for w in words if w not in stopwords])

    top_spam = Counter(spam_words).most_common(15)
    top_words = [item[0] for item in reversed(top_spam)]
    top_counts = [item[1] for item in reversed(top_spam)]

    fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
    ax.barh(top_words, top_counts, color='#ef4444', alpha=0.85, height=0.65)
    for i, v in enumerate(top_counts):
        ax.text(v + 3, i, str(v), va='center', fontsize=9, fontweight='bold', color='#1e293b')

    ax.set_title("Top 15 Từ Khóa Xuất Hiện Nhiều Nhất Trong Tin Nhắn Spam", fontsize=11, fontweight='bold', pad=15)
    ax.set_xlabel("Tần suất xuất hiện", fontsize=10)
    ax.set_xlim(0, max(top_counts) + 40)
    ax.grid(axis='x', linestyle='--', alpha=0.5)
    plt.tight_layout()
    fig3_path = FIGURES_DIR / "03_top_spam_words.png"
    plt.savefig(fig3_path)
    plt.close()
    print("    -> Đã lưu tại:", fig3_path)

    # ==================== BIỂU ĐỒ 4: MA TRẬN NHẦM LẪN (CONFUSION MATRICES) ====================
    print("[5] Xuất Biểu đồ 4: Ma trận nhầm lẫn của SVM và Random Forest...")
    with open(SAVED_MODELS_DIR / "svm_metrics.json") as f:
        svm_data = json.load(f)
    with open(SAVED_MODELS_DIR / "rf_metrics.json") as f:
        rf_data = json.load(f)

    cm_svm = np.array(svm_data["confusion_matrix"]["matrix"])
    cm_rf = np.array(rf_data["confusion_matrix"]["matrix"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5), dpi=300)

    # Subplot 1: SVM
    cax1 = ax1.matshow(cm_svm, cmap=plt.cm.Blues, alpha=0.7)
    for i in range(2):
        for j in range(2):
            ax1.text(x=j, y=i, s=f"{cm_svm[i, j]}", va='center', ha='center', size=13, fontweight='bold')
    ax1.set_title(f"SVM Confusion Matrix\n(Accuracy: {svm_data['accuracy']*100:.2f}%)", fontsize=10, fontweight='bold', pad=15)
    ax1.set_xlabel('Nhãn Dự Đoán (Predicted)', fontsize=9)
    ax1.set_ylabel('Nhãn Thực Tế (Actual)', fontsize=9)
    ax1.set_xticklabels(['', 'Ham', 'Spam'])
    ax1.set_yticklabels(['', 'Ham', 'Spam'])

    # Subplot 2: Random Forest
    cax2 = ax2.matshow(cm_rf, cmap=plt.cm.Greens, alpha=0.7)
    for i in range(2):
        for j in range(2):
            ax2.text(x=j, y=i, s=f"{cm_rf[i, j]}", va='center', ha='center', size=13, fontweight='bold')
    ax2.set_title(f"Random Forest Confusion Matrix\n(Precision Spam: {rf_data['precision']*100:.2f}%)", fontsize=10, fontweight='bold', pad=15)
    ax2.set_xlabel('Nhãn Dự Đoán (Predicted)', fontsize=9)
    ax2.set_ylabel('Nhãn Thực Tế (Actual)', fontsize=9)
    ax2.set_xticklabels(['', 'Ham', 'Spam'])
    ax2.set_yticklabels(['', 'Ham', 'Spam'])

    plt.tight_layout()
    fig4_path = FIGURES_DIR / "04_confusion_matrices.png"
    plt.savefig(fig4_path)
    plt.close()
    print("    -> Đã lưu tại:", fig4_path)

    # ==================== ĐO ĐẠC BENCHMARK ĐỘ TRỄ SUY LUẬN ====================
    print("\n[6] Đo đạc Benchmark độ trễ suy luận trên 100 mẫu tin nhắn...")
    svm_pipeline = joblib.load(SAVED_MODELS_DIR / "svm_pipeline.joblib")
    rf_pipeline = joblib.load(SAVED_MODELS_DIR / "rf_pipeline.joblib")

    sample_texts = df["message"].sample(100, random_state=42).tolist()

    # Đo độ trễ SVM
    start_svm = time.perf_counter()
    for text in sample_texts:
        _ = svm_pipeline.predict_proba([text])
    svm_time_total = (time.perf_counter() - start_svm) * 1000 # ms
    svm_avg_ms = svm_time_total / 100

    # Đo độ trễ Random Forest
    start_rf = time.perf_counter()
    for text in sample_texts:
        _ = rf_pipeline.predict_proba([text])
    rf_time_total = (time.perf_counter() - start_rf) * 1000 # ms
    rf_avg_ms = rf_time_total / 100

    print(f"    - SVM Latency: {svm_avg_ms:.2f} ms/tin nhắn (Tổng 100 mẫu: {svm_time_total:.1f} ms)")
    print(f"    - Random Forest Latency: {rf_avg_ms:.2f} ms/tin nhắn (Tổng 100 mẫu: {rf_time_total:.1f} ms)")

    latency_data = {
        "benchmark_samples": 100,
        "svm_latency_ms": round(svm_avg_ms, 2),
        "svm_total_ms": round(svm_time_total, 2),
        "rf_latency_ms": round(rf_avg_ms, 2),
        "rf_total_ms": round(rf_time_total, 2),
        "char_stats": {
            "ham_mean_chars": round(ham_df['char_length'].mean(), 1),
            "spam_mean_chars": round(spam_df['char_length'].mean(), 1),
            "ham_mean_words": round(ham_df['word_count'].mean(), 1),
            "spam_mean_words": round(spam_df['word_count'].mean(), 1)
        }
    }
    with open(FIGURES_DIR / "eda_benchmark_stats.json", "w", encoding="utf-8") as f:
        json.dump(latency_data, f, indent=2, ensure_ascii=False)
    print("    -> Đã lưu số liệu benchmark tại:", FIGURES_DIR / "eda_benchmark_stats.json")

if __name__ == "__main__":
    run_eda_and_generate_figures()

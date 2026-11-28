#!/usr/bin/env python3
"""
Mô hình Deep Learning: Mạng nơ-ron hồi quy hai chiều Bi-GRU (Bidirectional Gated Recurrent Unit).
- Kiến trúc: Embedding (128d) -> Bi-GRU 2 lớp (hidden 128d) -> Linear (64d) -> Dropout -> Linear (2d)
- Tối ưu hóa: Adam Optimizer, CrossEntropyLoss
"""

import json
import os
import sys
from pathlib import Path
import numpy as np

# Kiểm tra thư viện PyTorch
try:
    import torch
    import torch.nn as nn
    from torch.utils.data import Dataset, DataLoader
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False

from dataset import load_and_preprocess_data

class SimpleTokenizer:
    """Tokenizer đơn giản dựa trên từ vựng từ tập huấn luyện."""
    def __init__(self, max_vocab_size=10000, max_seq_len=100):
        self.max_vocab_size = max_vocab_size
        self.max_seq_len = max_seq_len
        self.word2idx = {"<PAD>": 0, "<UNK>": 1}
        self.idx2word = {0: "<PAD>", 1: "<UNK>"}

    def fit(self, texts):
        word_freq = {}
        for text in texts:
            words = text.split()
            for w in words:
                word_freq[w] = word_freq.get(w, 0) + 1
        
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        for w, _ in sorted_words[:self.max_vocab_size - 2]:
            idx = len(self.word2idx)
            self.word2idx[w] = idx
            self.idx2word[idx] = w

    def encode(self, text):
        words = text.split()
        seq = [self.word2idx.get(w, 1) for w in words][:self.max_seq_len]
        if len(seq) < self.max_seq_len:
            seq += [0] * (self.max_seq_len - len(seq))
        return seq

    def save(self, filepath):
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump({
                "word2idx": self.word2idx,
                "max_seq_len": self.max_seq_len
            }, f, ensure_ascii=False)

if TORCH_AVAILABLE:
    class TextDataset(Dataset):
        def __init__(self, texts, labels, tokenizer):
            self.sequences = [tokenizer.encode(t) for t in texts]
            self.labels = [1 if l == "spam" else 0 for l in labels]

        def __len__(self):
            return len(self.sequences)

        def __getitem__(self, idx):
            return (
                torch.tensor(self.sequences[idx], dtype=torch.long),
                torch.tensor(self.labels[idx], dtype=torch.long)
            )

    class BiGRUClassifier(nn.Module):
        def __init__(self, vocab_size, embed_dim=128, hidden_dim=128, num_layers=2, dropout=0.3):
            super().__init__()
            self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=0)
            self.gru = nn.GRU(
                embed_dim,
                hidden_dim,
                num_layers=num_layers,
                batch_first=True,
                bidirectional=True,
                dropout=dropout if num_layers > 1 else 0
            )
            self.fc1 = nn.Linear(hidden_dim * 2, 64)
            self.relu = nn.ReLU()
            self.dropout = nn.Dropout(dropout)
            self.fc2 = nn.Linear(64, 2)

        def forward(self, x):
            # x: [batch_size, seq_len]
            embedded = self.embedding(x)
            out, _ = self.gru(embedded)
            # Lấy vector đại diện (mean pooling qua chuỗi)
            pooled = torch.mean(out, dim=1)
            dense = self.dropout(self.relu(self.fc1(pooled)))
            logits = self.fc2(dense)
            return logits

def train_bigru():
    print("==================================================")
    print("HUẤN LUYỆN MÔ HÌNH DEEP LEARNING BI-GRU")
    print("==================================================")

    if not TORCH_AVAILABLE:
        print("[LƯU Ý] Môi trường chưa cài đặt PyTorch (`torch`).")
        print("Để huấn luyện Bi-GRU, vui lòng cài đặt: pip install torch")
        print("Code mô hình đã được xây dựng hoàn chỉnh và sẵn sàng chạy.")
        return

    # 1. Nạp dữ liệu
    X_train, X_test, y_train, y_test, _ = load_and_preprocess_data(test_size=0.20, random_state=42)

    # 2. Xây dựng từ vựng và Tokenizer
    tokenizer = SimpleTokenizer(max_vocab_size=8000, max_seq_len=100)
    tokenizer.fit(X_train)
    vocab_size = len(tokenizer.word2idx)
    print(f"[1] Kích thước từ vựng (Vocabulary size): {vocab_size}")

    train_dataset = TextDataset(X_train, y_train, tokenizer)
    test_dataset = TextDataset(X_test, y_test, tokenizer)

    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False)

    # 3. Khởi tạo mô hình
    device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
    print(f"[2] Thiết bị huấn luyện: {device}")

    model = BiGRUClassifier(vocab_size=vocab_size, embed_dim=128, hidden_dim=128, num_layers=2).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-5)

    # 4. Vòng lặp huấn luyện (5 Epochs)
    print("[3] Bắt đầu huấn luyện Bi-GRU qua 5 Epochs...")
    epochs = 5
    for epoch in range(1, epochs + 1):
        model.train()
        total_loss = 0.0
        for batch_x, batch_y in train_loader:
            batch_x, batch_y = batch_x.to(device), batch_y.to(device)
            optimizer.zero_grad()
            outputs = model(batch_x)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        
        avg_loss = total_loss / len(train_loader)
        print(f"    Epoch {epoch}/{epochs} - Train Loss: {avg_loss:.4f}")

    # 5. Đánh giá trên tập kiểm thử
    print("[4] Đánh giá trên tập Test...")
    model.eval()
    all_preds = []
    all_targets = []
    with torch.no_grad():
        for batch_x, batch_y in test_loader:
            batch_x = batch_x.to(device)
            outputs = model(batch_x)
            preds = torch.argmax(outputs, dim=1).cpu().numpy()
            all_preds.extend(preds)
            all_targets.extend(batch_y.numpy())

    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

    acc = float(accuracy_score(all_targets, all_preds))
    prec = float(precision_score(all_targets, all_preds, pos_label=1))
    rec = float(recall_score(all_targets, all_preds, pos_label=1))
    f1 = float(f1_score(all_targets, all_preds, pos_label=1))
    cm = confusion_matrix(all_targets, all_preds).tolist()

    print("\n========== KẾT QUẢ ĐÁNH GIÁ THỰC TẾ (Bi-GRU) ==========")
    print(f"Accuracy : {acc * 100:.2f}%")
    print(f"Precision: {prec * 100:.2f}% (Nhãn Spam)")
    print(f"Recall   : {rec * 100:.2f}% (Nhãn Spam)")
    print(f"F1-score : {f1 * 100:.2f}% (Nhãn Spam)")
    print(f"Confusion Matrix: TN={cm[0][0]}, FP={cm[0][1]}, FN={cm[1][0]}, TP={cm[1][1]}")
    print("========================================================\n")

    # 6. Lưu mô hình và Tokenizer
    output_dir = Path(__file__).resolve().parent / "saved_models"
    output_dir.mkdir(parents=True, exist_ok=True)

    torch.save(model.state_dict(), output_dir / "bigru_weights.pt")
    tokenizer.save(output_dir / "bigru_vocab.json")

    metrics_data = {
        "model_name": "Bi-GRU (Bidirectional GRU)",
        "algorithm": "PyTorch BiGRU(embed=128, hidden=128, layers=2)",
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
        }
    }
    with open(output_dir / "bigru_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2, ensure_ascii=False)
    print(f"[5] Đã lưu mô hình Bi-GRU và metrics tại: {output_dir}")

if __name__ == "__main__":
    train_bigru()

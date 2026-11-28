#!/usr/bin/env python3
"""
Mô hình Pre-trained Transformer: DistilBERT (distilbert-base-uncased).
- Tinh chỉnh (Fine-tuning) cho bài toán phân loại tin nhắn Spam nhị phân.
- Sử dụng thư viện Hugging Face Transformers và PyTorch.
"""

import json
from pathlib import Path

try:
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
    from datasets import Dataset as HFDataset
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False

from dataset import load_and_preprocess_data

def train_distilbert():
    print("==================================================")
    print("HUẤN LUYỆN TINH CHỈNH MÔ HÌNH TRANSFORMER: DistilBERT")
    print("==================================================")

    if not TRANSFORMERS_AVAILABLE:
        print("[LƯU Ý] Môi trường chưa cài đặt Hugging Face `transformers` hoặc `torch`.")
        print("Để tinh chỉnh DistilBERT, vui lòng cài đặt: pip install torch transformers")
        print("Code quy trình fine-tuning đã được thiết kế sẵn sàng.")
        return

    MODEL_CHECKPOINT = "distilbert-base-uncased"
    output_dir = Path(__file__).resolve().parent / "saved_models"
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Nạp dữ liệu
    X_train, X_test, y_train, y_test, _ = load_and_preprocess_data(test_size=0.20, random_state=42)
    y_train_num = [1 if y == "spam" else 0 for y in y_train]
    y_test_num = [1 if y == "spam" else 0 for y in y_test]

    # 2. Chuẩn bị Tokenizer
    print(f"[1] Nạp Tokenizer: {MODEL_CHECKPOINT}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_CHECKPOINT)

    train_encodings = tokenizer(list(X_train), truncation=True, padding=True, max_length=128)
    test_encodings = tokenizer(list(X_test), truncation=True, padding=True, max_length=128)

    class SMSDataset(torch.utils.data.Dataset):
        def __init__(self, encodings, labels):
            self.encodings = encodings
            self.labels = labels

        def __getitem__(self, idx):
            item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
            item['labels'] = torch.tensor(self.labels[idx])
            return item

        def __len__(self):
            return len(self.labels)

    train_dataset = SMSDataset(train_encodings, y_train_num)
    test_dataset = SMSDataset(test_encodings, y_test_num)

    # 3. Nạp Model
    print(f"[2] Khởi tạo DistilBertForSequenceClassification (num_labels=2)...")
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_CHECKPOINT, num_labels=2)

    # 4. Cấu hình TrainingArguments
    training_args = TrainingArguments(
        output_dir=str(output_dir / "distilbert_checkpoints"),
        num_train_epochs=3,
        per_device_train_batch_size=16,
        per_device_eval_batch_size=32,
        warmup_steps=100,
        weight_decay=0.01,
        logging_steps=50,
        evaluation_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        learning_rate=2e-5,
        seed=42
    )

    # 5. Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
    )

    print("[3] Bắt đầu quá trình Fine-tuning...")
    trainer.train()

    # 6. Đánh giá
    print("[4] Đánh giá trên tập Test...")
    predictions = trainer.predict(test_dataset)
    preds = np.argmax(predictions.predictions, axis=-1)

    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

    acc = float(accuracy_score(y_test_num, preds))
    prec = float(precision_score(y_test_num, preds, pos_label=1))
    rec = float(recall_score(y_test_num, preds, pos_label=1))
    f1 = float(f1_score(y_test_num, preds, pos_label=1))
    cm = confusion_matrix(y_test_num, preds).tolist()

    # Lưu model
    save_path = output_dir / "distilbert_model"
    model.save_pretrained(save_path)
    tokenizer.save_pretrained(save_path)

    metrics_data = {
        "model_name": "DistilBERT",
        "algorithm": "Pre-trained Transformer (distilbert-base-uncased)",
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
    with open(output_dir / "distilbert_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2, ensure_ascii=False)
    print(f"[5] Đã lưu model DistilBERT và metrics tại: {save_path}")

if __name__ == "__main__":
    train_distilbert()

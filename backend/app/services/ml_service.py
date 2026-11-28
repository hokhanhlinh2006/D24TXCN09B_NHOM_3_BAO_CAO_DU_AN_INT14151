import json
import re
from pathlib import Path
from typing import Tuple, Dict, Any, Optional, List
import joblib
from app.config import SAVED_MODELS_DIR

class MLService:
    """Service tải và suy luận (inference) với mô hình phân loại tin nhắn."""
    
    AVAILABLE_MODELS = {
        "svm": {
            "name": "Support Vector Machine",
            "file": "svm_pipeline.joblib",
            "metrics": "svm_metrics.json",
            "display": "SVM (LinearSVC + Calibrated Probability)"
        },
        "rf": {
            "name": "Random Forest",
            "file": "rf_pipeline.joblib",
            "metrics": "rf_metrics.json",
            "display": "Random Forest (200 Trees)"
        }
    }

    def __init__(self, default_key: str = "svm"):
        self.active_key = default_key
        self.model = None
        self.metrics: Dict[str, Any] = {}
        self.model_name = self.AVAILABLE_MODELS[default_key]["display"]
        self.load_model(default_key)

    def clean_text(self, text: str) -> str:
        """Làm sạch văn bản đồng bộ với quá trình huấn luyện."""
        if not isinstance(text, str):
            return ""
        text = text.lower()
        text = re.sub(r'https?://\S+|www\.\S+', ' <url> ', text)
        text = re.sub(r'\b\d{4,}\b', ' <num> ', text)
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def load_model(self, key: str = "svm"):
        """Nạp mô hình theo tên định danh ('svm' hoặc 'rf')."""
        if key not in self.AVAILABLE_MODELS:
            raise ValueError(f"Mô hình '{key}' không được hỗ trợ. Chọn: {list(self.AVAILABLE_MODELS.keys())}")

        config = self.AVAILABLE_MODELS[key]
        model_path = SAVED_MODELS_DIR / config["file"]
        metrics_path = SAVED_MODELS_DIR / config["metrics"]

        if model_path.exists():
            try:
                self.model = joblib.load(model_path)
                self.active_key = key
                self.model_name = config["display"]
                print(f"[MLService] Đã kích hoạt mô hình: {self.model_name}")
            except Exception as e:
                print(f"[MLService] Lỗi khi nạp mô hình {key}: {e}")
                self.model = None
        else:
            print(f"[MLService] Không tìm thấy file model: {model_path}")
            self.model = None

        if metrics_path.exists():
            try:
                with open(metrics_path, "r", encoding="utf-8") as f:
                    self.metrics = json.load(f)
            except Exception as e:
                self.metrics = {}

    def switch_model(self, key: str) -> Dict[str, Any]:
        """Chuyển đổi mô hình đang phục vụ suy luận."""
        self.load_model(key)
        return self.get_model_info()

    def is_ready(self) -> bool:
        return self.model is not None

    def predict(self, raw_message: str) -> Tuple[str, float, bool]:
        """
        Dự đoán nhãn tin nhắn bằng mô hình đang kích hoạt.
        Trả về: (label: 'spam'|'ham', confidence: float, is_spam: bool)
        """
        if not self.is_ready():
            raise RuntimeError("Mô hình AI chưa được nạp hoặc chưa được huấn luyện.")

        cleaned = self.clean_text(raw_message)
        if not cleaned:
            cleaned = raw_message.strip()

        probabilities = self.model.predict_proba([cleaned])[0]
        classes = list(self.model.classes_)  # ['ham', 'spam']
        
        predicted_idx = int(probabilities.argmax())
        predicted_label = classes[predicted_idx]
        confidence = float(probabilities[predicted_idx])
        is_spam = (predicted_label == "spam")

        return predicted_label, round(confidence, 4), is_spam

    def get_model_info(self) -> Dict[str, Any]:
        """Lấy thông tin mô hình hiện tại."""
        return {
            "key": self.active_key,
            "name": self.model_name,
            "algorithm": self.metrics.get("algorithm", self.metrics.get("model_name", "LinearSVC")),
            "status": "ready" if self.is_ready() else "not_loaded",
            "accuracy": round(self.metrics.get("accuracy", 0.0), 4),
            "precision": round(self.metrics.get("precision", 0.0), 4),
            "recall": round(self.metrics.get("recall", 0.0), 4),
            "f1_score": round(self.metrics.get("f1_score", 0.0), 4),
            "train_samples": self.metrics.get("train_samples", 0),
            "test_samples": self.metrics.get("test_samples", 0),
        }

    def get_comparison(self) -> List[Dict[str, Any]]:
        """Lấy bảng so sánh tổng thể các mô hình."""
        comp_file = SAVED_MODELS_DIR / "model_comparison.json"
        if comp_file.exists():
            try:
                with open(comp_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return []

# Singleton instance
ml_service = MLService()

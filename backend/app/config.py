from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# Cấu hình đường dẫn
DATA_DIR = BASE_DIR / "data"
ML_DIR = BASE_DIR / "ml"
SAVED_MODELS_DIR = ML_DIR / "saved_models"

DATA_DIR.mkdir(parents=True, exist_ok=True)
SAVED_MODELS_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = DATA_DIR / "antispam.db"
DEFAULT_MODEL_PATH = SAVED_MODELS_DIR / "svm_pipeline.joblib"
METRICS_PATH = SAVED_MODELS_DIR / "svm_metrics.json"

# Cấu hình ứng dụng
APP_TITLE = "Smart Anti-Spam & Malicious Content Filtering API"
APP_DESCRIPTION = """
Hệ thống API lọc tin nhắn Spam và độc hại bằng Trí tuệ nhân tạo (AI):
- Sử dụng mô hình Machine Learning (SVM) đã được huấn luyện thực tế.
- Tự động lưu trữ lịch sử kiểm tra vào SQLite.
- Tiếp nhận phản hồi (Feedback Loop) để phục vụ MLOps retraining.
- Cung cấp số liệu thống kê thời gian thực cho trang Admin Dashboard.
"""
APP_VERSION = "1.0.0"

# Cấu hình CORS (Cho phép kết nối từ Frontend React Vite)
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "*"  # Cho phép tất cả origin trong môi trường dev
]

# SMART ANTI-SPAM & MALICIOUS CONTENT FILTERING SYSTEM

> **Hệ thống lọc Tin nhắn Rác và Nội dung Độc hại trên Nền tảng Nhắn tin bằng Trí tuệ Nhân tạo (AI & MLOps)**  
> Đồ án môn học: **Phát triển Hệ thống Thông minh**

[![CI Pipeline](https://github.com/khanhly/smart-anti-spam/actions/workflows/ci.yml/badge.svg)](https://github.com/khanhly/smart-anti-spam/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18-61DAFB.svg)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.6-3178C6.svg)](https://www.typescriptlang.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 1. TỔNG QUAN DỰ ÁN

**Smart Anti-Spam** là một hệ thống hoàn chỉnh kết hợp giữa **Machine Learning**, **Full-stack Web** và **MLOps** nhằm phát hiện và lọc các tin nhắn SMS rác, tin nhắn lừa đảo tài chính và liên kết độc hại trong thời gian thực.

### ✨ Các Tính Năng Cốt Lõi:
1. **Phân loại thời gian thực (Real-time Prediction)**: Nhận văn bản tin nhắn qua REST API, phân tích ngữ nghĩa TF-IDF và đưa ra nhãn **Spam** hoặc **Ham** kèm độ tin cậy (Confidence Score) dưới 10ms.
2. **Nghiên cứu & So sánh 4 Mô hình AI**: Thực nghiệm đo lường khách quan giữa **SVM (LinearSVC)**, **Random Forest**, **Bi-GRU (PyTorch)** và **DistilBERT (Transformers)**.
3. **Đổi mô hình AI trực tiếp (Live Model Switching)**: Cho phép chuyển đổi mô hình suy luận giữa SVM và Random Forest ngay trên giao diện mà không cần khởi động lại server.
4. **Quản trị & Thống kê thời gian thực (Admin Dashboard)**: Biểu đồ trực quan tỷ lệ Spam vs Ham, theo dõi các chỉ số đánh giá thực tế và lịch sử quét.
5. **Vòng lặp phản hồi người dùng (Feedback Loop - Active Learning)**: Người dùng có thể báo cáo khi AI đoán nhầm; dữ liệu này được thu thập để tự động huấn luyện lại mô hình phiên bản mới (Retraining Pipeline).
6. **Lưu trữ SQLite chuẩn hóa**: Quản lý lịch sử kiểm tra và phản hồi với chế độ WAL (Write-Ahead Logging) hiệu năng cao.
7. **Đóng gói Docker & Tự động hóa CI/CD**: Hỗ trợ Docker Compose 1-lệnh và GitHub Actions kiểm thử tự động.

---

## 🏗️ 2. KIẾN TRÚC HỆ THỐNG

```mermaid
flowchart TD
    User["👤 Người dùng / Quản trị viên"] <--> Frontend["🖥️ Frontend (React 18 + TypeScript + Vite)"]
    Frontend <-->|"REST API (HTTP / JSON)"| Backend["⚙️ Backend (Python + FastAPI)"]
    
    subgraph AI_Engine["🧠 AI & ML Engine"]
        TFIDF["TF-IDF Vectorizer"] --> ModelSwitch{"Model Selector"}
        ModelSwitch --> SVM["SVM (LinearSVC + Calibrated)"]
        ModelSwitch --> RF["Random Forest (200 Trees)"]
        ModelSwitch --> BiGRU["Bi-GRU (PyTorch)"]
        ModelSwitch --> DistilBERT["DistilBERT (Hugging Face)"]
    end

    Backend <--> AI_Engine
    Backend <-->|"SQLAlchemy / SQLite (WAL mode)"| SQLite[("🗄️ SQLite Database\n(predictions, feedbacks)")]

    subgraph MLOps_Loop["🔄 MLOps Retraining Loop"]
        SQLite -->|"Xuất Feedbacks"| Retrain["Retrain Pipeline\n(ml/retrain.py)"]
        Dataset[("UCI SMS Dataset\n(5.574 mẫu)")] --> Retrain
        Retrain -->|"Validation Gate"| Registry[("Model Registry\n(model_registry.json)")]
        Registry -->|"Thăng cấp Model mới"| AI_Engine
    end
```

---

## 📊 3. KẾT QUẢ THỰC NGHIỆM THỰC TẾ

Toàn bộ các mô hình được huấn luyện và đánh giá trên cùng một tập dữ liệu chuẩn:
- **Tập dữ liệu**: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) (5.574 mẫu).
- **Phân chia độc lập**: 80% Train (4.459 mẫu) và 20% Test (1.115 mẫu), chia phân tầng (`stratify=y`) với `random_state=42`.
- **Số liệu được đo đạc thực tế 100% trên tập Test**:

| Mô hình | Thuật toán / Cấu hình | Accuracy | Precision (Spam) | Recall (Spam) | F1-Score (Spam) | TN (Ham đúng) | FP (Nhầm Spam) | FN (Bỏ sót) | TP (Bắt đúng) | Trạng thái |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Random Forest** | `RandomForest (200 trees)` | **98.83%** | **99.28%** ⭐ | 91.95% | **95.47%** | **965** | **1** | 12 | 137 | **Đã huấn luyện** |
| **SVM** | `LinearSVC (Calibrated cv=5)` | **98.74%** | 95.30% | **95.30%** ⭐ | 95.30% | 959 | 7 | **7** | **142** | **Đã huấn luyện** |
| **Bi-GRU** | `PyTorch BiGRU (2 layers, 128d)` | - | - | - | - | - | - | - | - | Mã nguồn hoàn chỉnh |
| **DistilBERT** | `Transformer (distilbert-base-uncased)` | - | - | - | - | - | - | - | - | Mã nguồn hoàn chỉnh |

> **Nhận xét chuyên môn**:
> - **Random Forest** có Precision lên tới **99.28%** (chỉ đoán nhầm đúng 1 tin nhắn Ham trong 966 tin), cực kỳ an toàn cho người dùng cá nhân.
> - **SVM** có Recall cao **95.30%** (chỉ để lọt 7 tin nhắn rác), rất phù hợp khi cần kiểm soát an ninh nghiêm ngặt.

---

## 🚀 4. HƯỚNG DẪN KHỞI CHẠY NHANH

### Cách 1: Chạy bằng 1 lệnh Bash (Khuyên dùng cho macOS / Linux)
Tại thư mục gốc dự án:
```bash
./run_all.sh
```
- **Frontend Web UI**: [http://127.0.0.1:5173](http://127.0.0.1:5173)
- **Backend API**: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Swagger API Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

### Cách 2: Chạy bằng Docker Compose (Container hóa hoàn chỉnh)
Yêu cầu máy đã cài Docker:
```bash
docker compose up --build
```
Dịch vụ sẽ tự động build image Backend, Frontend và thiết lập Nginx Reverse Proxy tại cổng `5173`.

---

### Cách 3: Chạy thủ công từng phần
#### 1. Khởi động Backend:
```bash
cd backend
source .venv/bin/activate
# Cài đặt thư viện (nếu chưa cài):
pip install -r requirements.txt

# Khởi chạy server:
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

#### 2. Khởi động Frontend:
```bash
cd frontend
npm install
npm run dev -- --port 5173
```

---

## 📡 5. DANH SÁCH API ENDPOINTS

Hệ thống API RESTful được tài liệu hóa đầy đủ qua Swagger UI tại `/docs`:

| Method | Endpoint | Mô tả |
| :--- | :--- | :--- |
| `POST` | `/api/predict` | Nhận nội dung tin nhắn, phân loại Spam/Ham, trả về xác suất và lưu DB. |
| `GET` | `/api/history` | Lấy danh sách lịch sử kiểm tra (Hỗ trợ `limit`, `offset`, `label`). |
| `GET` | `/api/dashboard` | Thống kê số lượng quét, tỷ lệ %, thông tin mô hình và so sánh 4 AI. |
| `POST` | `/api/feedback` | Tiếp nhận phản hồi người dùng khi AI phân loại sai. |
| `GET` | `/api/models/comparison` | Lấy bảng số liệu thực nghiệm so sánh 4 mô hình AI. |
| `POST` | `/api/models/switch` | Chuyển đổi mô hình phục vụ suy luận (`svm` hoặc `rf`). |
| `GET` | `/api/health` | Kiểm tra trạng thái máy chủ, cơ sở dữ liệu và mô hình AI. |

---

## 🔄 6. QUY TRÌNH MLOPS RETRAINING TỰ ĐỘNG

Khi người dùng gửi phản hồi qua trang Feedback, bạn có thể kích hoạt quy trình tự động học lại:
```bash
cd backend
source .venv/bin/activate
python ml/retrain.py --min-feedbacks 5
```
Quy trình sẽ:
1. Đọc các mẫu phản hồi mới từ SQLite.
2. Hợp nhất vào dữ liệu huấn luyện (Data Augmentation).
3. Huấn luyện phiên bản mới (vd: `v1.1.20261128`).
4. Kiểm tra chất lượng (Regression Gate): Chỉ thăng cấp nếu Accuracy $\ge 98.0\%$.
5. Tự động cập nhật `backend/ml/saved_models/model_registry.json`.

---

## 🧪 7. CHẠY KIỂM THỬ TỰ ĐỘNG (TEST SUITE)

Hệ thống có sẵn **19 bài kiểm thử tích hợp (End-to-End Tests)**:
```bash
cd backend
source .venv/bin/activate
export PYTHONPATH=.
pytest tests/ -v
```
Kết quả kiểm thử kiểm tra toàn bộ 8 tiêu chí: dự đoán AI, lưu DB, truy vấn Dashboard, phân trang History, lưu Feedback, bắt lỗi Validation (422), và đổi mô hình.

---

## 📁 8. CẤU TRÚC THƯ MỤC DỰ ÁN

```text
smart-anti-spam/
├── .github/workflows/ci.yml     # Quy trình CI/CD GitHub Actions
├── backend/
│   ├── app/                     # Mã nguồn FastAPI
│   │   ├── api/routes.py        # Các router API nghiệp vụ
│   │   ├── services/            # Logic nghiệp vụ (MLService, DataService)
│   │   ├── models/schemas.py    # Pydantic Schemas validation
│   │   ├── database.py          # Khởi tạo và kết nối SQLite
│   │   └── main.py              # Entrypoint ứng dụng FastAPI
│   ├── data/                    # Chứa dataset sms_spam.tsv và antispam.db
│   ├── ml/                      # Code huấn luyện và mô hình AI
│   │   ├── dataset.py           # Pipeline tiền xử lý & chia tập dữ liệu
│   │   ├── train_svm.py         # Huấn luyện mô hình SVM
│   │   ├── train_rf.py          # Huấn luyện mô hình Random Forest
│   │   ├── train_bigru.py       # Huấn luyện mô hình Bi-GRU
│   │   ├── train_distilbert.py  # Fine-tuning mô hình DistilBERT
│   │   ├── retrain.py           # MLOps Retraining pipeline
│   │   └── saved_models/        # Checkpoint mô hình & Model Registry
│   ├── tests/                   # 19 Unit & Integration Test cases
│   ├── Dockerfile               # Container hóa Backend
│   └── requirements.txt         # Thư viện Python
├── frontend/
│   ├── src/
│   │   ├── components/          # Navbar, Footer, Toast
│   │   ├── pages/               # 5 Trang giao diện (Home, Check, Dashboard, History, Feedback)
│   │   ├── services/api.ts      # HTTP Client kết nối FastAPI
│   │   └── types/index.ts       # TypeScript Interfaces
│   ├── Dockerfile               # Container hóa Frontend
│   ├── nginx.conf               # Cấu hình Nginx reverse proxy
│   └── package.json             # Cấu hình Node & Dependencies
├── docs/                        # Tài liệu báo cáo môn học chi tiết
├── docker-compose.yml           # Khởi chạy toàn bộ hệ thống bằng Docker
├── run_all.sh                   # Script khởi chạy 1-lệnh Backend + Frontend
└── README.md                    # Tài liệu hướng dẫn này
```

---
*Đồ án môn học: Phát triển Hệ thống Thông minh &copy; 2026*

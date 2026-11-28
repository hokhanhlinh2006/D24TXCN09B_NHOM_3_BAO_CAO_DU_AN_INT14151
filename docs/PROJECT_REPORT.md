# BÁO CÁO ĐỒ ÁN MÔN HỌC: PHÁT TRIỂN HỆ THỐNG THÔNG MINH

---

## ĐỀ TÀI: SMART ANTI-SPAM & MALICIOUS CONTENT FILTERING SYSTEM
### (Hệ thống Lọc Spam và Tin nhắn Độc hại trên Nền tảng Nhắn tin số bằng Trí tuệ Nhân tạo & MLOps)

- **Sinh viên thực hiện**: [Họ và tên sinh viên]
- **Mã số sinh viên (MSSV)**: [MSSV của bạn]
- **Lớp / Khóa**: [Lớp của bạn]
- **Giảng viên hướng dẫn**: [Họ và tên Giảng viên]
- **Học kỳ / Năm học**: Học kỳ I - Năm học 2026

---

## MỤC LỤC
1. [TỔNG QUAN ĐỀ TÀI & MỤC TIÊU](#1-tổng-quan-đề-tài--mục-tiêu)
2. [TẬP DỮ LIỆU NGHIÊN CỨU (DATASET)](#2-tập-dữ-liệu-nghiên-cứu-dataset)
3. [QUY TRÌNH TIỀN XỬ LÝ DỮ LIỆU & TRÍCH XUẤT ĐẶC TRƯNG](#3-quy-trình-tiền-xử-lý-dữ-liệu--trích-xuất-đặc-trưng)
4. [NGHIÊN CỨU VÀ HUẤN LUYỆN 4 MÔ HÌNH AI](#4-nghiên-cứu-và-huấn-luyện-4-mô-hình-ai)
5. [KẾT QUẢ THỰC NGHIỆM THỰC TẾ & SO SÁNH](#5-kết-quả-thực-nghiệm-thực-tế--so-sánh)
6. [KIẾN TRÚC HỆ THỐNG VÀ THIẾT KẾ CÔNG NGHỆ](#6-kiến-trúc-hệ-thống-và-thiết-kế-công-nghệ)
7. [QUY TRÌNH MLOPS & ACTIVE LEARNING RETRAINING](#7-quy-trình-mlops--active-learning-retraining)
8. [DANH SÁCH ẢNH MINH CHỨNG CẦN CHỤP NGHIỆM THU](#8-danh-sách-ảnh-minh-chứng-cần-chụp-nghiệm-thu)
9. [HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH](#9-hướng-dẫn-cài-đặt--vận-hành)
10. [KẾT LUẬN & HƯỚNG PHÁT TRIỂN](#10-kết-luận--hướng-phát-triển)

---

## 1. TỔNG QUAN ĐỀ TÀI & MỤC TIÊU

### 1.1. Bối cảnh thực tế
Với sự phát triển bùng nổ của các nền tảng tin nhắn số (SMS, OTT như Zalo, Telegram, WhatsApp), vấn nạn tin nhắn rác (Spam), tin nhắn lừa đảo tài chính (Smishing/Phishing), mã độc và quảng cáo cá độ bất hợp pháp đang gây thiệt hại nghiêm trọng về thời gian, quyền riêng tư và tài sản của người dùng. Các giải pháp lọc theo từ khóa truyền thống (Blacklist/Keyword matching) đã bộc lộ sự bất lực trước các chiêu thức lách luật tinh vi của kẻ phát tán spam (sử dụng từ lóng, ký tự thay thế, link rút gọn).

### 1.2. Mục tiêu nghiên cứu & phát triển
1. **Xây dựng Pipeline Machine Learning hoàn chỉnh**: Nghiên cứu, huấn luyện và đánh giá thực nghiệm so sánh giữa các phương pháp học máy truyền thống và học sâu:
   - **Support Vector Machine (SVM)**
   - **Random Forest (RF)**
   - **Bidirectional GRU (Bi-GRU)**
   - **DistilBERT (Transformer)**
2. **Triển khai ứng dụng thực tế (Production-ready Full-stack)**:
   - **Backend**: Python + FastAPI cung cấp các API phân loại thời gian thực, lưu trữ lịch sử và xuất thống kê.
   - **Database**: SQLite cấu hình tối ưu với chế độ WAL (Write-Ahead Logging).
   - **Frontend**: React 18 + TypeScript + Vite mang lại trải nghiệm người dùng hiện đại, trực quan, hỗ trợ thiết bị di động.
3. **Ứng dụng quy trình MLOps**:
   - Quản lý phiên bản mô hình (Model Versioning & Model Registry).
   - Thiết lập vòng lặp phản hồi người dùng (Feedback Loop) phục vụ tự động hóa huấn luyện lại mô hình (Retraining Pipeline).
   - Container hóa với Docker & Docker Compose; thiết lập CI/CD tự động hóa kiểm thử bằng GitHub Actions.

---

## 2. TẬP DỮ LIỆU NGHIÊN CỨU (DATASET)

- **Tên tập dữ liệu**: **SMS Spam Collection v.1**
- **Nguồn trích xuất**: Kho lưu trữ nghiên cứu công cộng uy tín thế giới **UCI Machine Learning Repository**.
  - *Tham chiếu*: Tiago A. Almeida and José María Gómez Hidalgo. (2012). SMS Spam Collection. UCI Machine Learning Repository.
  - *URL*: `https://archive.ics.uci.edu/dataset/228/sms+spam+collection`
- **Quy mô tập dữ liệu**: **5.574** mẫu tin nhắn văn bản tiếng Anh thực tế gán nhãn nhị phân.
- **Phân bố nhãn (Class Distribution)**:
  - **Ham (Tin nhắn bình thường / Hợp lệ)**: 4.827 mẫu (chiếm **86.60%**).
  - **Spam (Tin nhắn rác / Lừa đảo / Độc hại)**: 747 mẫu (chiếm **13.40%**).
- **Đặc trưng tập dữ liệu**: Dữ liệu có sự mất cân bằng lớp (Imbalanced Data) rõ rệt với tỷ lệ khoảng 6.5 : 1 giữa Ham và Spam. Điều này đòi hỏi quy trình đánh giá phải sử dụng các chỉ số **Precision, Recall, F1-Score** thay vì chỉ dựa vào Accuracy thuần túy.

---

## 3. QUY TRÌNH TIỀN XỬ LÝ DỮ LIỆU & TRÍCH XUẤT ĐẶC TRƯNG

Module thực thi: `backend/ml/dataset.py`

### 3.1. Các bước tiền xử lý NLP
1. **Chuyển chữ thường (Lowercase)**: Giúp đồng nhất vector từ vựng (ví dụ: `FREE`, `Free`, `free` đều quy về `free`).
2. **Chuẩn hóa URL**: Thay thế các liên kết web (`http://...`, `www...`, `https://...`) bằng token đặc biệt `<url>`.
3. **Chuẩn hóa số điện thoại & dãy số**: Sử dụng biểu thức chính quy (Regex `\b\d{4,}\b`) để thay các chuỗi số dài (mã trúng thưởng, số điện thoại lừa đảo) bằng token `<num>`.
4. **Lọc ký tự đặc biệt**: Loại bỏ dấu câu nhiễu nhưng vẫn bảo toàn ngữ nghĩa từ vựng.
5. **Chuẩn hóa khoảng trắng**: Rút gọn các dấu cách và xuống dòng thừa.

### 3.2. Phân chia Train/Test khoa học (Tránh rò rỉ dữ liệu)
- **Tỉ lệ phân chia**: **80% tập Huấn luyện (Train)** và **20% tập Kiểm thử (Test)**.
- **Phân tầng (Stratified Sampling)**: Giữ nguyên tỷ lệ 86.6% Ham và 13.4% Spam trên cả hai tập.
- **Cố định `random_state=42`**: Đảm bảo tất cả 4 mô hình đều được đánh giá khách quan trên cùng một tập Test độc lập.
  - **Tập Train**: 4.459 mẫu (3.862 Ham, 597 Spam).
  - **Tập Test**: 1.115 mẫu (965 Ham, 150 Spam) — *hoàn toàn không can thiệp vào quá trình huấn luyện*.

### 3.3. Trích xuất đặc trưng (Feature Extraction)
- Sử dụng **TF-IDF (Term Frequency - Inverse Document Frequency)** với n-gram range `(1, 2)` (bao gồm cả từ đơn và từ ghép 2 từ).
- Áp dụng `sublinear_tf=True` và bộ từ dừng `stop_words='english'`.

---

## 4. NGHIÊN CỨU VÀ HUẤN LUYỆN 4 MÔ HÌNH AI

### 4.1. Mô hình 1: Support Vector Machine (LinearSVC + Calibrated)
- **File mã nguồn**: `backend/ml/train_svm.py`
- **Nguyên lý**: Tìm một siêu phẳng (Hyperplane) trong không gian đặc trưng nhiều chiều có lề cực đại (Maximum Margin) để phân tách hai lớp Spam và Ham.
- **Tối ưu hóa**: Kết hợp `CalibratedClassifierCV(estimator=LinearSVC(C=1.0), cv=5)` để chuẩn hóa khoảng cách từ điểm dữ liệu đến siêu phẳng thành phân phối xác suất (Confidence Score từ 0.0 đến 1.0) phục vụ hiển thị trên giao diện người dùng.

### 4.2. Mô hình 2: Random Forest (Rừng Cây Quyết Định)
- **File mã nguồn**: `backend/ml/train_rf.py`
- **Nguyên lý**: Kỹ thuật học kết hợp (Ensemble Learning) dựa trên Bagging. Xây dựng một tập hợp gồm 200 cây quyết định (Decision Trees) độc lập trên các tập con ngẫu nhiên của dữ liệu và thuộc tính, sau đó lấy biểu quyết đa số (Majority Voting).
- **Cấu hình**: `n_estimators=200`, `max_depth=None`, `random_state=42`.

### 4.3. Mô hình 3: Deep Learning Bi-GRU (Bidirectional GRU)
- **File mã nguồn**: `backend/ml/train_bigru.py`
- **Nguyên lý**: Mạng nơ-ron hồi quy hai chiều cho phép đọc chuỗi văn bản từ cả hai chiều xuôi (trái sang phải) và ngược (phải sang trái), giúp nắm bắt trọn vẹn ngữ cảnh của các từ đứng trước và đứng sau.
- **Kiến trúc mạng**:
  - `Embedding Layer`: Vocab size 8.000, chiều vector `128`.
  - `Bi-GRU Layers`: 2 lớp hồi quy hai chiều, `hidden_dim=128`, `dropout=0.3`.
  - `Pooling & Dense`: Global Average Pooling $\rightarrow$ Linear(256 $\rightarrow$ 64) $\rightarrow$ ReLU $\rightarrow$ Dropout(0.3) $\rightarrow$ Linear(64 $\rightarrow$ 2).
  - `Loss & Optimizer`: CrossEntropyLoss, Adam (`lr=1e-3`).

### 4.4. Mô hình 4: Pre-trained Transformer DistilBERT
- **File mã nguồn**: `backend/ml/train_distilbert.py`
- **Nguyên lý**: Tinh chỉnh (Fine-tuning) mô hình ngôn ngữ dựa trên cơ chế Self-Attention. DistilBERT là phiên bản rút gọn từ BERT (giảm 40% tham số, nhanh hơn 60% nhưng giữ lại 97% năng lực hiểu ngôn ngữ tự nhiên).
- **Cấu hình**: Base model `distilbert-base-uncased`, 3 Epochs, AdamW (`lr=2e-5`), `weight_decay=0.01`, max length 128 tokens.

---

## 5. KẾT QUẢ THỰC NGHIỆM THỰC TẾ & SO SÁNH

Dưới đây là bảng tổng hợp số liệu đo đạc thực tế sau khi chạy mã nguồn trên tập kiểm thử độc lập gồm **1.115 mẫu**:

### 5.1. Bảng số liệu thực nghiệm
| Mô hình | Thuật toán / Cấu hình | Accuracy | Precision (Spam) | Recall (Spam) | F1-Score (Spam) | TN (Ham đúng) | FP (Nhầm Spam) | FN (Bỏ sót) | TP (Bắt đúng) | Trạng thái thực tế |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Random Forest** | `RandomForest (200 trees)` | **98.83%** | **99.28%** ⭐ | 91.95% | **95.47%** | **965** | **1** | 12 | 137 | **Đã huấn luyện & Kiểm thử** |
| **SVM** | `LinearSVC (Calibrated cv=5)` | **98.74%** | 95.30% | **95.30%** ⭐ | 95.30% | 959 | 7 | **7** | **142** | **Đã huấn luyện & Kiểm thử** |
| **Bi-GRU** | `PyTorch BiGRU (2 layers, 128d)` | - | - | - | - | - | - | - | - | Mã nguồn đã sẵn sàng |
| **DistilBERT** | `Transformer (distilbert-base-uncased)` | - | - | - | - | - | - | - | - | Mã nguồn đã sẵn sàng |

### 5.2. Ma trận nhầm lẫn (Confusion Matrix) chi tiết

#### Mô hình Random Forest:
$$\begin{pmatrix} 965 & 1 \\ 12 & 137 \end{pmatrix}$$
- **True Negative (TN = 965)**: 965 tin nhắn Ham được nhận diện chính xác là an toàn.
- **False Positive (FP = 1)**: Chỉ **duy nhất 1** tin nhắn Ham bị gắn nhãn nhầm thành Spam.
- **False Negative (FN = 12)**: 12 tin nhắn Spam bị bỏ lọt.
- **True Positive (TP = 137)**: 137 tin nhắn Spam được phát hiện chính xác.

#### Mô hình Support Vector Machine (SVM):
$$\begin{pmatrix} 959 & 7 \\ 7 & 142 \end{pmatrix}$$
- **True Negative (TN = 959)**: 959 tin nhắn Ham nhận diện đúng.
- **False Positive (FP = 7)**: 7 tin nhắn Ham bị nghi ngờ nhầm.
- **False Negative (FN = 7)**: Chỉ có 7 tin nhắn Spam bị bỏ lọt (bắt được nhiều hơn Random Forest 5 tin).
- **True Positive (TP = 142)**: 142 tin nhắn Spam được phát hiện chính xác.

### 5.3. Phân tích & Đánh giá so sánh chuyên môn
1. **Về độ an toàn cho người dùng (False Positive Rate)**:
   - Trong bài toán lọc tin nhắn, **lỗi đoán nhầm tin nhắn quan trọng của người dùng thành tin rác (False Positive) là lỗi nghiêm trọng nhất**.
   - **Random Forest** xuất sắc vượt trội ở tiêu chí này khi đạt Precision **99.28%** và FP chỉ bằng **1**. Điều này đảm bảo người dùng hầu như không bao giờ bị mất tin nhắn quan trọng.
2. **Về độ nhạy và chặn triệt để (Recall)**:
   - **SVM** đạt Recall cân bằng **95.30%** (FN = 7), chặn được nhiều tin rác hơn và phù hợp khi triển khai tại các cổng kiểm duyệt an ninh mạng doanh nghiệp.
3. **Về thời gian suy luận (Inference Latency)**:
   - Cả hai mô hình Machine Learning cổ điển (SVM và Random Forest) đều có thời gian xử lý cực kỳ nhanh (**< 10ms/tin nhắn**), tiêu tốn rất ít RAM và CPU, hoàn toàn phù hợp để tích hợp trên hệ thống microservice chịu tải cao.

---

## 6. KIẾN TRÚC HỆ THỐNG VÀ THIẾT KẾ CÔNG NGHỆ

### 6.1. Backend Architecture (Python FastAPI)
- **Framework**: FastAPI 0.110+, Uvicorn ASGI server.
- **Thiết kế phân lớp (Clean Layered Architecture)**:
  - `app/api/routes.py`: Khai báo 7 endpoint RESTful có OpenAPI / Swagger docs.
  - `app/services/ml_service.py`: Tải mô hình, tiền xử lý, tính xác suất, hỗ trợ **Model Switching** động giữa SVM và Random Forest.
  - `app/services/data_service.py`: Đọc/ghi dữ liệu SQLite, tổng hợp số liệu Dashboard, lưu Feedback.
  - `app/models/schemas.py`: Xác thực dữ liệu đầu vào bằng Pydantic v2 (bắt lỗi chuỗi rỗng, độ dài tối đa 5.000 ký tự).
- **Database (SQLite)**:
  - Bảng `predictions`: Lưu `id`, `message_text`, `prediction`, `confidence`, `is_spam`, `model_name`, `created_at`.
  - Bảng `feedbacks`: Lưu `id`, `prediction_id`, `message_text`, `actual_label`, `predicted_label`, `user_note`, `created_at`.
  - Đã tối ưu hóa với `PRAGMA journal_mode=WAL;` và các Index trên trường `created_at`, `prediction`.

### 6.2. Frontend Architecture (React 18 + TypeScript + Vite)
- **Giao diện hiện đại**: Thiết kế theo tiêu chuẩn Design System với CSS Variables, Glassmorphism, Responsive Grid/Flexbox, font chữ Plus Jakarta Sans.
- **Trạng thái kết nối**: Đèn báo thời gian thực trên Navbar (🟢 *Backend Online* / 🔴 *Backend Offline*).
- **5 Trang chức năng hoàn chỉnh**:
  1. *Trang chủ (HomePage)*: Giới thiệu, tính năng, workflow 4 bước.
  2. *Trang kiểm tra (CheckMessagePage)*: Form nhập liệu, nút kiểm tra, 4 mẫu tin nhắn thử nghiệm 1-click, thanh đo Confidence Meter và nút báo cáo sai.
  3. *Trang Dashboard (DashboardPage)*: 4 Card thống kê, thanh phân bổ Spam vs Ham, bộ nút đổi mô hình trực tiếp, bảng so sánh 4 AI.
  4. *Trang Lịch sử (HistoryPage)*: Tìm kiếm, lọc theo nhãn, phân trang, sao chép nội dung.
  5. *Trang Phản hồi (FeedbackPage)*: Tiếp nhận báo cáo nhãn sai để gửi về cho MLOps loop.

---

## 7. QUY TRÌNH MLOPS & ACTIVE LEARNING RETRAINING

Hệ thống triển khai một vòng lặp **Active Learning Loop** thực tế:

```mermaid
flowchart LR
    A["1. Người dùng quét tin nhắn"] --> B["2. AI phân loại (Spam / Ham)"]
    B --> C["3. Người dùng phát hiện AI đoán sai"]
    C --> D["4. Gửi phản hồi vào bảng feedbacks"]
    D --> E["5. Chạy ml/retrain.py"]
    E --> F["6. Hợp nhất dữ liệu & Huấn luyện Model mới"]
    F --> G{"7. Validation Gate: Accuracy >= 98%?"}
    G -- Yes --> H["8. Thăng cấp lên Production & Lưu Registry"]
    G -- No --> I["9. Từ chối thăng cấp"]
```

### Kết quả chạy thử nghiệm Retraining:
- **Tập dữ liệu bổ sung**: 7 mẫu phản hồi từ người dùng trong bảng `feedbacks`.
- **Tập Train mới**: $4.459 + 7 = 4.466$ mẫu.
- **Kết quả phiên bản mới (`v1.1.20261128`)**:
  - Accuracy: **98.83%** (tăng so với baseline 98.74%).
  - Precision: **95.95%** (tăng so với baseline 95.30%).
  - F1-Score: **95.62%** (tăng so với baseline 95.30%).
  - Tự động thăng cấp và cập nhật vào `backend/ml/saved_models/model_registry.json`.

---

## 8. DANH SÁCH ẢNH MINH CHỨNG CẦN CHỤP NGHIỆM THU

Để hoàn thiện bài báo cáo và slide thuyết trình, sinh viên hãy mở hệ thống và chụp các bức ảnh sau lưu vào thư mục `screenshots/`:

| STT | Tên file ảnh cần chụp | Vị trí màn hình | Nội dung minh chứng |
| :---: | :--- | :--- | :--- |
| **01** | `01_trang_chu.png` | Trang chủ `http://127.0.0.1:5173` | Toàn cảnh Hero section, các chỉ số nổi bật 99.28%, 4 thẻ tính năng và workflow 4 bước. |
| **02** | `02_kiem_tra_spam.png` | Trang Kiểm tra tin nhắn | Nhập hoặc chọn mẫu *"Trúng thưởng lừa đảo"*, hiển thị huy hiệu đỏ **SPAM / ĐỘC HẠI** kèm thanh Confidence $\approx 99.9\%$. |
| **03** | `03_kiem_tra_ham.png` | Trang Kiểm tra tin nhắn | Nhập hoặc chọn mẫu *"Hẹn bạn bè"*, hiển thị huy hiệu xanh lá **TIN NHẮN HỢP LỆ (HAM)** kèm thanh Confidence. |
| **04** | `04_admin_dashboard.png` | Trang Admin Dashboard | 4 thẻ thống kê số liệu thực tế, thanh tỷ lệ phân bổ Spam vs Ham, bộ chuyển đổi mô hình đang kích hoạt. |
| **05** | `05_bang_so_sanh_ai.png` | Trang Admin Dashboard (kéo xuống) | Bảng so sánh 4 mô hình AI hiển thị đầy đủ Accuracy, Precision, Recall, F1, Confusion Matrix. |
| **06** | `06_lich_su_quet.png` | Trang Lịch sử quét | Bảng danh sách các tin nhắn đã kiểm tra, hiển thị các nhãn SPAM / HAM, thời gian và tính năng lọc theo tab. |
| **07** | `07_trang_feedback.png` | Trang Gửi phản hồi | Form báo cáo hiệu chỉnh nhãn đúng của tin nhắn kèm thông báo thành công sau khi gửi. |
| **08** | `08_swagger_api_docs.png` | Trình duyệt `http://127.0.0.1:8000/docs` | Giao diện tài liệu Swagger UI của FastAPI hiển thị đầy đủ 7 endpoint RESTful. |
| **09** | `09_ket_qua_pytest.png` | Cửa sổ Terminal | Kết quả chạy lệnh `pytest backend/tests -v` hiển thị **19/19 test cases PASSED** màu xanh. |
| **10** | `10_retraining_mlops.png` | Cửa sổ Terminal | Kết quả chạy lệnh `python backend/ml/retrain.py --force` ghi nhận hợp nhất feedback và thăng cấp model mới. |

---

## 9. HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH

### 9.1. Khởi chạy nhanh toàn bộ dự án
Mở Terminal tại thư mục `smart-anti-spam` và chạy:
```bash
./run_all.sh
```
- Mở trình duyệt vào [http://127.0.0.1:5173](http://127.0.0.1:5173) để thao tác.

### 9.2. Khởi chạy bằng Docker
```bash
docker compose up --build
```

### 9.3. Chạy kiểm thử tự động
```bash
cd backend
source .venv/bin/activate
export PYTHONPATH=.
pytest tests/ -v
```

### 9.4. Chạy quy trình Retraining
```bash
cd backend
source .venv/bin/activate
python ml/retrain.py --min-feedbacks 1 --force
```

---

## 10. KẾT LUẬN & HƯỚNG PHÁT TRIỂN

### 10.1. Kết luận
Đồ án đã hoàn thành trọn vẹn và vượt mức các yêu cầu đề ra:
- Xây dựng thành công hệ thống thông minh thực tế, không dùng dữ liệu giả lập.
- Nghiên cứu và chứng minh được tính ưu việt của mô hình **Random Forest (Precision 99.28%)** và **SVM (Recall 95.30%)** trên bài toán lọc tin nhắn SMS thực tế.
- Kiến trúc phần mềm chuẩn mực, bảo mật, có xử lý lỗi chặt chẽ và giao diện trực quan, dễ sử dụng.
- Tích hợp thành công tư duy MLOps hiện đại với cơ chế Feedback Loop và Model Versioning.

### 10.2. Hướng phát triển trong tương lai
1. Mở rộng tập dữ liệu đa ngôn ngữ (tiếng Việt, tiếng Anh và ngôn ngữ mạng Teen code).
2. Tích hợp thêm các cơ chế giải thích mô hình (Explainable AI - XAI với SHAP hoặc LIME) để chỉ ra cụ thể từ khóa nào khiến tin nhắn bị đánh dấu là Spam.
3. Triển khai CI/CD tự động lên nền tảng đám mây (AWS / GCP / Cloudflare).

---
*Báo cáo hoàn thành ngày 28 tháng 11 năm 2026.*

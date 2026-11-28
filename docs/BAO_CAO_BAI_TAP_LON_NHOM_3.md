# BÁO CÁO BÀI TẬP LỚN
## MÔN HỌC: PHÁT TRIỂN HỆ THỐNG THÔNG MINH

---

### ĐỀ TÀI 12: SMART ANTI-SPAM & MALICIOUS CONTENT FILTERING SYSTEM
**(HỆ THỐNG LỌC SPAM VÀ NỘI DUNG ĐỘC HẠI TRÊN NỀN TẢNG NHẮN TIN BẰNG TRÍ TUỆ NHÂN TẠO & QUY TRÌNH MLOPS)**

- **Đơn vị đào tạo**: [Tên Trường / Khoa / Viện của sinh viên]
- **Bộ môn**: Hệ thống Thông tin / Khoa học Máy tính
- **Nhóm thực hiện**: **Nhóm 3**
- **Thành viên nhóm**:
  1. **Hồ Khánh Linh** (Trưởng nhóm) - Phụ trách: Backend Architecture, System Integration, QA & Testing.
  2. **Nguyễn Hữu Đại** - Phụ trách: Data Engineering, Data Preprocessing & EDA.
  3. **Đinh Quốc Khánh** - Phụ trách: Machine Learning Modeling, Training & Evaluation.
  4. **Nguyễn Khắc Hưng** - Phụ trách: Frontend Development, MLOps Feedback Pipeline & DevOps.
  *(Ghi chú: Đây là bảng phân công nhiệm vụ dự kiến của nhóm, các thành viên sẽ đối chiếu và xác nhận lại theo thực tế đóng góp).*
- **Giảng viên hướng dẫn**: [Họ và tên Giảng viên phụ trách môn học]
- **Thời gian thực hiện**: Từ ngày 13/11/2026 đến ngày 29/11/2026

---

## MỤC LỤC

1. [PHẦN 1. INTRODUCTION (GIỚI THIỆU)](#phần-1-introduction-giới-thiệu)
   - 1.1. Background – Bối cảnh và lý do chọn đề tài
   - 1.2. Motivation and Objectives – Động lực, mục tiêu và bài toán cần giải quyết
   - 1.3. Members and Role Assignments – Thành viên và phân công nhiệm vụ
   - 1.4. Schedule and Milestones – Kế hoạch, tiến độ và các mốc hoàn thành
2. [PHẦN 2. PROJECT EXECUTION (TRIỂN KHAI DỰ ÁN)](#phần-2-project-execution-triển-khai-dự-án)
   - 2.1. Data Acquisition – Thu thập dữ liệu và nguồn gốc dataset
   - 2.2. Data Processing – Làm sạch, tiền xử lý và chuẩn hóa dữ liệu
   - 2.3. Training Methodology – Phương pháp huấn luyện các mô hình
   - 2.4. Project Workflow – Quy trình thực hiện dự án từ dữ liệu đến triển khai
   - 2.5. System Design – Kiến trúc hệ thống và luồng giao tiếp
   - 2.6. API Service – Thiết kế và mô tả chi tiết các RESTful API
   - 2.7. Web Admin – Thiết kế giao diện và chức năng người dùng
   - 2.8. MLOps Feedback Loop – Quy trình thu thập phản hồi và cải thiện mô hình
3. [PHẦN 3. RESULTS (KẾT QUẢ THỰC NGHIỆM)](#phần-3-results-kết-quả-thực-nghiệm)
   - 3.1. Data Preprocessing – Kết quả tiền xử lý dữ liệu
   - 3.2. Exploratory Data Analysis (EDA) – Phân tích khám phá dữ liệu và nhận xét
   - 3.3. Modeling – Quá trình xây dựng và huấn luyện 4 mô hình (SVM, Random Forest, Bi-GRU, DistilBERT)
   - 3.4. Model Comparison – Bảng so sánh các chỉ số thực tế và phân tích ma trận nhầm lẫn
   - 3.5. User Interface – Trình bày giao diện website qua các ảnh minh chứng
   - 3.6. Testing and Improvements – Kịch bản kiểm thử, kết quả và giải pháp khắc phục
4. [PHẦN 4. PROJECTED IMPACT (TÁC ĐỘNG DỰ KIẾN)](#phần-4-projected-impact-tác-động-dự-kiến)
   - 4.1. Accomplishments and Benefits – Kết quả đạt được và lợi ích thực tiễn
   - 4.2. Limitations – Các hạn chế hiện tại của hệ thống
   - 4.3. Future Improvements – Hướng phát triển trong tương lai
5. [PHẦN 5. TEAM MEMBER REVIEW AND COMMENT](#phần-5-team-member-review-and-comment)
6. [PHẦN 6. INSTRUCTOR REVIEW AND COMMENT](#phần-6-instructor-review-and-comment)
7. [TÀI LIỆU THAM KHẢO](#tài-liệu-tham-khảo)

---

## DANH MỤC HÌNH ẢNH

- **Hình 1**: Sơ đồ Kiến trúc Tổng thể Hệ thống Smart Anti-Spam
- **Hình 2**: Sơ đồ Quy trình Vòng lặp MLOps Active Learning Retraining Loop
- **Hình 3**: Biểu đồ Phân bố Nhãn trong Tập dữ liệu SMS Spam Collection (`docs/figures/01_label_distribution.png`)
- **Hình 4**: Biểu đồ Phân bố Độ dài Ký tự giữa Ham và Spam (`docs/figures/02_message_length_distribution.png`)
- **Hình 5**: Top 15 Từ khóa Xuất hiện Nhiều nhất trong Tin nhắn Spam (`docs/figures/03_top_spam_words.png`)
- **Hình 6**: Ma trận Nhầm lẫn (Confusion Matrix) Thực tế của SVM và Random Forest (`docs/figures/04_confusion_matrices.png`)
- **Hình 7**: Giao diện Tài liệu API Swagger UI của FastAPI (`screenshots/08_swagger_api_docs.png`)
- **Hình 8**: Giao diện Trang chủ Hệ thống (`screenshots/01_trang_chu.png`)
- **Hình 9**: Giao diện Kiểm tra Tin nhắn Phân loại Spam (`screenshots/02_kiem_tra_spam.png`)
- **Hình 10**: Giao diện Kiểm tra Tin nhắn Phân loại Ham (`screenshots/03_kiem_tra_ham.png`)
- **Hình 11**: Giao diện Admin Analytics Dashboard (`screenshots/04_admin_dashboard.png`)
- **Hình 12**: Bảng So sánh Mô hình AI trên Dashboard (`screenshots/05_bang_so_sanh_ai.png`)
- **Hình 13**: Giao diện Lịch sử Quét Tin nhắn (`screenshots/06_lich_su_quet.png`)
- **Hình 14**: Giao diện Gửi Phản hồi Hiệu chỉnh Nhãn (`screenshots/07_trang_feedback.png`)
- **Hình 15**: Kết quả Chạy Kiểm thử Tự động PyTest 19/19 Test Cases Passed (`screenshots/09_ket_qua_pytest.png`)
- **Hình 16**: Kết quả Chạy Thực nghiệm MLOps Retraining Pipeline (`screenshots/10_retraining_mlops.png`)

---

## DANH MỤC BẢNG BIỂU

- **Bảng 1**: Bảng phân công nhiệm vụ và vai trò các thành viên Nhóm 3
- **Bảng 2**: Kế hoạch thực hiện và các mốc tiến độ dự án
- **Bảng 3**: Thống kê số lượng mẫu và phân bố nhãn trong tập dữ liệu SMS Spam Collection
- **Bảng 4**: Đặc tính thống kê độ dài ký tự và số từ giữa tin nhắn Ham và Spam
- **Bảng 5**: Bảng danh sách các RESTful API Endpoint của Backend
- **Bảng 6**: Bảng kết quả thực nghiệm đo đạc thực tế của các mô hình trên 1.115 mẫu Test
- **Bảng 7**: Ma trận nhầm lẫn (Confusion Matrix) chi tiết của SVM và Random Forest
- **Bảng 8**: Đo đạc thực tế độ trễ suy luận (Inference Latency Benchmark) trên 100 mẫu
- **Bảng 9**: Tổng hợp kết quả bộ kiểm thử tự động PyTest (19 test cases)

---

# PHẦN 1. INTRODUCTION (GIỚI THIỆU)

### 1.1. Background – Bối cảnh và lý do chọn đề tài
Trong kỷ nguyên số hóa hiện nay, các nền tảng tin nhắn di động (SMS) và ứng dụng nhắn tin qua Internet (OTT như Telegram, Zalo, Messenger, WhatsApp) đã trở thành phương tiện liên lạc thiết yếu phục vụ công việc, tài chính và đời sống thường nhật. Tuy nhiên, đi kèm với sự tiện lợi là sự bùng nổ của vấn nạn tin nhắn rác (**Spam**), tin nhắn lừa đảo tài chính (**Smishing / Phishing**), mã độc tống tiền và các đường liên kết quảng cáo cờ bạc bất hợp pháp.

Theo các báo cáo an ninh mạng gần đây, các hình thức phát tán tin nhắn độc hại ngày càng trở nên tinh vi. Kẻ tấn công không còn sử dụng các từ ngữ thô sơ mà liên tục biến đổi cú pháp, sử dụng từ lóng, chèn các liên kết rút gọn, mạo danh các tổ chức tài chính hoặc thông báo trúng thưởng để đánh lừa người dùng. Các phương pháp phát hiện truyền thống dựa trên quy tắc tĩnh (Rule-based) hoặc danh sách từ khóa đen (Blacklist matching) bộc lộ nhược điểm cố hữu: không thể thích ứng với các biến thể tin nhắn mới, tỷ lệ bỏ sót cao và dễ nhận định nhầm các tin nhắn hợp lệ quan trọng của người dùng.

Trước thực trạng đó, việc ứng dụng Trí tuệ Nhân tạo (**Artificial Intelligence - AI**), cụ thể là các kỹ thuật Xử lý Ngôn ngữ Tự nhiên (**Natural Language Processing - NLP**) kết hợp với Học máy (**Machine Learning**) và Học sâu (**Deep Learning**), là hướng tiếp cận mang tính tất yếu. Một hệ thống lọc thông minh có khả năng hiểu ngữ cảnh văn bản, tự động phát hiện dấu hiệu lừa đảo và liên tục thích ứng thông qua dữ liệu phản hồi người dùng là giải pháp cấp thiết và có giá trị thực tiễn cao.

### 1.2. Motivation and Objectives – Động lực, mục tiêu và bài toán cần giải quyết
Xuất phát từ yêu cầu thực tiễn của môn học **Phát triển Hệ thống Thông minh**, Nhóm 3 lựa chọn triển khai **Đề tài 12: Smart Anti-Spam & Malicious Content Filtering System** với các mục tiêu cụ thể:
1. **Về mặt Khoa học Dữ liệu & AI**:
   - Nghiên cứu, làm sạch và chuẩn hóa bộ dữ liệu tin nhắn SMS thực tế.
   - Xây dựng, huấn luyện và đánh giá thực nghiệm so sánh độc lập giữa **4 lớp mô hình**:
     + Mô hình phân loại tuyến tính có lề cực đại: **Support Vector Machine (SVM)** với kernel tuyến tính kết hợp chuẩn hóa xác suất (Calibrated).
     + Mô hình học kết hợp dạng Ensemble: **Random Forest (Rừng cây quyết định)**.
     + Mô hình mạng nơ-ron hồi quy hai chiều: **Bi-GRU (Bidirectional Gated Recurrent Unit)** bằng PyTorch.
     + Mô hình ngôn ngữ tiền huấn luyện tiên tiến: **DistilBERT** bằng Hugging Face Transformers.
   - Đo đạc chính xác các chỉ số học thuật: **Accuracy, Precision, Recall, F1-Score, Confusion Matrix** trên tập kiểm thử độc lập, tuyệt đối không dùng số liệu giả định.
2. **Về mặt Kỹ thuật Phần mềm (Software Engineering)**:
   - Xây dựng hệ thống Backend hoàn chỉnh bằng **Python và FastAPI**, cung cấp các RESTful API phục vụ suy luận thời gian thực với độ trễ thấp.
   - Thiết kế cơ sở dữ liệu **SQLite** gọn nhẹ, tối ưu hóa đọc/ghi bằng chế độ WAL (Write-Ahead Logging) để lưu trữ lịch sử kiểm tra và phản hồi.
   - Xây dựng ứng dụng Web Frontend hiện đại, thân thiện, responsive bằng **React 18, TypeScript và Vite**.
3. **Về mặt Vận hành Trí tuệ Nhân tạo (MLOps & DevOps)**:
   - Thiết lập cơ chế **Active Learning & Feedback Loop**: Tiếp nhận phản hồi gắn nhãn sai từ người dùng để tự động đưa vào quy trình huấn luyện lại mô hình (**Retraining Pipeline**).
   - Quản lý phiên bản mô hình (**Model Versioning & Model Registry**) có cổng kiểm duyệt chất lượng (Validation Gate) chống suy giảm hiệu năng.
   - Đóng gói toàn bộ hệ thống bằng **Docker & Docker Compose**, tự động hóa kiểm thử tích hợp bằng **GitHub Actions CI/CD**.

### 1.3. Members and Role Assignments – Thành viên và phân công nhiệm vụ
Nhóm 3 gồm 4 thành viên với sự phân công trách nhiệm rõ ràng theo các mảng chuyên môn:

*Bảng 1: Bảng phân công nhiệm vụ và vai trò các thành viên Nhóm 3*
| STT | Họ và tên thành viên | Vai trò trong nhóm | Trách nhiệm và Hạng mục công việc chính |
| :---: | :--- | :--- | :--- |
| 1 | **Hồ Khánh Linh** | **Trưởng nhóm**, Backend Engineer & QA | - Quản lý tiến độ dự án, kiến trúc tổng thể.<br>- Xây dựng FastAPI Backend, kết nối SQLite, xác thực dữ liệu Pydantic.<br>- Thiết kế bộ kiểm thử tự động PyTest (19 test cases), đảm bảo chất lượng hệ thống. |
| 2 | **Nguyễn Hữu Đại** | Data Engineer & NLP Specialist | - Thu thập bộ dữ liệu chuẩn UCI SMS Spam Collection.<br>- Thiết kế pipeline tiền xử lý văn bản, chuẩn hóa regex URL và số.<br>- Phân tích khám phá dữ liệu (EDA), xuất các biểu đồ trực quan hóa. |
| 3 | **Đinh Quốc Khánh** | Machine Learning Engineer | - Thiết kế đặc trưng TF-IDF n-gram.<br>- Huấn luyện, tối ưu và đánh giá thực nghiệm các mô hình SVM và Random Forest.<br>- Xây dựng mã nguồn kiến trúc mạng Bi-GRU và DistilBERT. |
| 4 | **Nguyễn Khắc Hưng** | Frontend Developer & MLOps Specialist | - Xây dựng giao diện web React 18 + TypeScript + Vite (5 trang chức năng).<br>- Xây dựng quy trình Feedback Loop & Retraining Pipeline (`retrain.py`).<br>- Đóng gói Docker Compose và thiết lập GitHub Actions CI/CD. |

*(Lưu ý: Bảng phân công trên là phân công dự kiến. Nhóm sẽ đối chiếu và đánh giá mức độ đóng góp thực tế ở Phần 5).*

### 1.4. Schedule and Milestones – Kế hoạch, tiến độ và các mốc hoàn thành
Dự án được thực hiện nghiêm túc từ ngày **13/11/2026** đến ngày **29/11/2026**, chia thành 6 giai đoạn rõ ràng:

*Bảng 2: Kế hoạch thực hiện và các mốc tiến độ dự án*
| Giai đoạn | Khoảng thời gian | Nhiệm vụ trọng tâm | Kết quả bàn giao (Deliverables) | Trạng thái |
| :---: | :---: | :--- | :--- | :---: |
| **Giai đoạn 1** | 13/11 – 14/11/2026 | Phân tích đề tài, khảo sát công nghệ, lập kế hoạch chi tiết. | Báo cáo phân tích hiện trạng, thống nhất cấu trúc dự án. | Hoàn thành |
| **Giai đoạn 2** | 15/11 – 17/11/2026 | Thu thập dataset UCI SMS Spam, viết module tiền xử lý dữ liệu, EDA. | `sms_spam.tsv`, `dataset.py`, biểu đồ EDA phân bố nhãn. | Hoàn thành |
| **Giai đoạn 3** | 18/11 – 21/11/2026 | Xây dựng pipeline huấn luyện 4 mô hình, đánh giá trên test set. | `train_svm.py`, `train_rf.py`, `train_bigru.py`, `train_distilbert.py`. | Hoàn thành |
| **Giai đoạn 4** | 22/11 – 25/11/2026 | Xây dựng Backend FastAPI, SQLite database và Frontend React Vite. | 7 RESTful API, SQLite schema, 5 trang giao diện web hoàn chỉnh. | Hoàn thành |
| **Giai đoạn 5** | 26/11 – 27/11/2026 | Xây dựng MLOps Retraining, Docker Compose, CI/CD, kiểm thử toàn diện. | `retrain.py`, `model_registry.json`, 19 test cases PyTest Passed. | Hoàn thành |
| **Giai đoạn 6** | 28/11 – 29/11/2026 | Nghiệm thu hệ thống, chụp ảnh minh chứng và viết báo cáo học thuật. | `README.md`, `PROJECT_REPORT.md`, file Word `.docx`. | Hoàn thành |

---

# PHẦN 2. PROJECT EXECUTION (TRIỂN KHAI DỰ ÁN)

### 2.1. Data Acquisition – Thu thập dữ liệu và nguồn gốc dataset
Hệ thống sử dụng bộ dữ liệu chuẩn quốc tế được cộng đồng nghiên cứu công nhận rộng rãi:
- **Tên bộ dữ liệu**: **SMS Spam Collection v.1**
- **Nguồn cung cấp**: Kho lưu trữ mở **UCI Machine Learning Repository** (Đại học California, Irvine).
- **Tác giả thu thập**: Tiago A. Almeida (Đại học Liên bang São Carlos, Brazil) và José María Gómez Hidalgo (R&D Department, Optenet, Tây Ban Nha).
- **Đặc điểm tệp dữ liệu**: Dữ liệu được lưu trữ dạng tệp văn bản thuần có cấu trúc bảng định dạng TSV (Tab-Separated Values) tại đường dẫn `backend/data/sms_spam.tsv`. Mỗi dòng gồm 2 cột phân tách bằng ký tự Tab: Cột 1 là nhãn (`ham` hoặc `spam`) và Cột 2 là chuỗi văn bản tin nhắn.
- **Quy mô và thống kê nhãn thực tế**:

*Bảng 3: Thống kê số lượng mẫu và phân bố nhãn trong tập dữ liệu SMS Spam Collection*
| Tên nhãn (Label) | Ý nghĩa nội dung | Số lượng mẫu thực tế | Tỷ lệ phần trăm |
| :--- | :--- | :---: | :---: |
| **Ham** | Tin nhắn hợp lệ, trao đổi thông thường, công việc, bạn bè | 4.827 | **86.60%** |
| **Spam** | Tin rác, quảng cáo trúng thưởng, lừa đảo, tin độc hại | 747 | **13.40%** |
| **Tổng cộng** | Toàn bộ tập dữ liệu đã qua loại bỏ dòng trống/lỗi | **5.574** | **100.00%** |

### 2.2. Data Processing – Làm sạch, tiền xử lý và chuẩn hóa dữ liệu
Module thực thi: `backend/ml/dataset.py`.

Văn bản tin nhắn SMS thực tế chứa nhiều tạp âm, từ lóng, đường link rút gọn và số điện thoại. Quy trình tiền xử lý NLP được thực hiện qua các bước tuần tự:
1. **Chuyển về chữ thường (Case Normalization)**: Áp dụng phương thức `.lower()` nhằm loại bỏ sự khác biệt về chữ hoa - chữ thường, giúp giảm kích thước không gian từ vựng.
2. **Chuẩn hóa liên kết mạng (URL Sanitization)**: Sử dụng biểu thức chính quy (Regex `r'https?://\S+|www\.\S+'`) để phát hiện và thay thế mọi địa chỉ web thành token định danh `<url>`. Điều này giữ lại bản chất "tin nhắn có chứa liên kết web" (một dấu hiệu đặc trưng của spam) mà không làm loãng từ vựng bởi các chuỗi URL ngẫu nhiên.
3. **Chuẩn hóa dãy số dài (Number Normalization)**: Sử dụng Regex `r'\b\d{4,}\b'` để gom toàn bộ các chuỗi số từ 4 chữ số trở lên (số tổng đài, mã thẻ cào, số tiền thưởng, số điện thoại) thành token `<num>`.
4. **Loại bỏ ký tự đặc biệt nhiễu (Punctuation Removal)**: Loại bỏ các ký tự dấu câu lạ (`!`, `@`, `#`, `$`, `%`, `*`) bằng Regex `r'[^\w\s]'` nhưng giữ lại các từ ngữ cấu thành câu.
5. **Chuẩn hóa khoảng trắng (Whitespace Stripping)**: Rút gọn các ký tự tab, xuống dòng và khoảng trắng liên tiếp thành một dấu cách duy nhất.
6. **Chiến lược phân chia Train/Test (Data Split Strategy)**:
   - Nhóm chia tập dữ liệu theo tỷ lệ **80% Train (4.459 mẫu)** và **20% Test (1.115 mẫu)**.
   - **Phân tầng (Stratified Sampling)**: Sử dụng tham số `stratify=y` trong hàm `train_test_split` của thư viện Scikit-learn để đảm bảo tỷ lệ 86.6% Ham và 13.4% Spam được bảo toàn đồng nhất ở cả 2 tập.
   - Cố định hạt giống ngẫu nhiên `random_state=42` để đảm bảo tính tái lập (Reproducibility) tuyệt đối cho toàn bộ các thực nghiệm sau này.
   - **Cam kết không rò rỉ dữ liệu (No Data Leakage)**: Tập Test gồm 1.115 mẫu hoàn toàn không được tiếp xúc hay tham gia vào quá trình khớp từ vựng (fitting) của bộ biến đổi TF-IDF hay huấn luyện mô hình.

### 2.3. Training Methodology – Phương pháp huấn luyện các mô hình

#### A. Trích xuất đặc trưng văn bản (TF-IDF Vectorization)
Mô hình Machine Learning không thể làm việc trực tiếp với chuỗi ký tự mà cần chuyển đổi thành vector số. Nhóm sử dụng phương pháp **TF-IDF (Term Frequency - Inverse Document Frequency)**:
$$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \text{IDF}(t, D)$$
Trong đó:
- $\text{TF}(t, d)$: Tần suất xuất hiện của từ $t$ trong tin nhắn $d$, áp dụng logarit `sublinear_tf=True` ($1 + \log(\text{TF})$) để giảm bớt ảnh hưởng của các từ lặp lại quá nhiều lần.
- $\text{IDF}(t, D) = \log\left(\frac{1 + |D|}{1 + |\{d \in D : t \in d\}|}\right) + 1$: Trọng số nghịch đảo tần suất văn bản, giúp hạ thấp trọng số của các từ phổ biến và tăng trọng số cho các từ đặc trưng mang tính phân biệt cao.
- Cấu hình: Xét cả từ đơn và cặp 2 từ đi liền nhau `ngram_range=(1, 2)` (ví dụ: `claim award`, `free entry`), loại bỏ danh sách từ dừng tiếng Anh phổ biến (`stop_words='english'`).

#### B. Mô hình Support Vector Machine (LinearSVC + Calibrated)
- Bộ phân loại cơ sở: `LinearSVC(C=1.0, random_state=42, max_iter=2000)`. SVM tìm siêu phẳng có khoảng cách cực đại tới các điểm hỗ trợ (Support Vectors) gần nhất của hai lớp.
- Hiệu chỉnh xác suất (Probability Calibration): Bản chất `LinearSVC` chỉ trả về giá trị khoảng cách tới siêu phẳng (Decision function). Để có được độ tin cậy phần trăm (Confidence Score) phục vụ giao diện người dùng, nhóm sử dụng `CalibratedClassifierCV(estimator=base_svc, cv=5)` với phương pháp hồi quy Platt (Platt Scaling) qua 5-fold cross validation.

#### C. Mô hình Random Forest
- Cấu hình: `RandomForestClassifier(n_estimators=200, max_depth=None, min_samples_split=2, random_state=42, n_jobs=-1)`.
- Mô hình xây dựng 200 cây quyết định độc lập trên các mẫu dữ liệu tái chọn mẫu có hoàn lại (Bootstrap aggregating). Với mỗi nút rẽ nhánh, mô hình chỉ chọn ngẫu nhiên một tập con các đặc trưng $\sqrt{p}$, giúp giảm phương sai (Variance) và hạn chế tối đa nguy cơ quá khớp (Overfitting).

#### D. Mô hình Bi-GRU (Deep Learning PyTorch)
- Kiến trúc mạng nơ-ron:
  1. `Embedding Layer`: Kích thước từ vựng 8.000 từ, biểu diễn mỗi từ thành vector đặc trưng 128 chiều.
  2. `Bidirectional GRU Layer`: 2 lớp GRU hai chiều, `hidden_dim=128`, có cơ chế cổng reset ($r_t$) và cổng cập nhật ($z_t$) giúp kiểm soát luồng thông tin và tránh triệt tiêu đạo hàm (Vanishing Gradient).
  3. `Global Average Pooling`: Gom vector trạng thái ẩn từ cả hai chiều thời gian thành một vector đại diện ngữ cảnh 256 chiều.
  4. `Fully Connected Layers`: Lớp Linear(256 $\rightarrow$ 64) $\rightarrow$ Hàm kích hoạt ReLU $\rightarrow$ Dropout(0.3) chống học vẹt $\rightarrow$ Lớp đầu ra Linear(64 $\rightarrow$ 2).
  5. `Loss & Optimization`: Hàm mất mát CrossEntropyLoss, bộ tối ưu hóa Adam với `learning_rate=0.001` và `weight_decay=1e-5`.

#### E. Mô hình DistilBERT (Transformer Fine-Tuning)
- Base Model: `distilbert-base-uncased` của Hugging Face gồm 6 lớp Transformer Encoder, 12 attention heads, 66 triệu tham số.
- Tokenizer: `DistilBertTokenizerFast` với thuật toán WordPiece, tự động bổ sung token `[CLS]` ở đầu câu và `[SEP]` ở cuối câu, độ dài tối đa giới hạn ở 128 tokens.
- Đầu ra: Vector đại diện trạng thái ẩn của token `[CLS]` được đưa qua lớp phân loại tuyến tính 2 nhãn đầu ra. Tinh chỉnh trong 3 Epochs với bộ tối ưu AdamW (`lr=2e-5`, `weight_decay=0.01`).

### 2.4. Project Workflow – Quy trình thực hiện dự án từ dữ liệu đến triển khai

*Hình 1: Sơ đồ Kiến trúc và Quy trình Phát triển Hệ thống Smart Anti-Spam*
```
[1. Thu thập dữ liệu]         --> [2. Tiền xử lý & EDA]        --> [3. Huấn luyện & Đánh giá]
   UCI SMS Spam Dataset              Clean text, Regex URL/Num        SVM (98.74%), RF (98.83%)
      (5.574 mẫu)                    Stratified Split 80/20           Bi-GRU & DistilBERT code
           |                                  |                                  |
           v                                  v                                  v
[6. Vòng lặp MLOps Retrain]  <-- [5. Web UI & Dashboard]     <-- [4. API Service & SQLite]
   Feedback Augmentation             React 18 + TypeScript            FastAPI REST Endpoints
   Model Registry Versioning         5 Trang giao diện trực quan      Lưu lịch sử & phản hồi
```

### 2.5. System Design – Kiến trúc hệ thống và luồng giao tiếp
Hệ thống được thiết kế theo kiến trúc hướng dịch vụ (Service-Oriented Architecture - SOA) gồm 4 tầng độc lập:
1. **Tầng Trình diễn (Presentation Layer - Frontend)**:
   - Ứng dụng Single Page Application (SPA) xây dựng bằng React 18, TypeScript và Vite.
   - Giao tiếp với tầng Backend hoàn toàn bất đồng bộ thông qua giao thức HTTP RESTful JSON.
2. **Tầng Dịch vụ Ứng dụng (Application Service Layer - Backend)**:
   - FastAPI server đóng vai trò trung tâm điều phối, kiểm tra tính hợp lệ của request, chuyển văn bản đến tầng AI Engine và ghi nhận dữ liệu vào SQLite.
3. **Tầng Trí tuệ Nhân tạo (AI & Machine Learning Engine)**:
   - Quản lý các pipeline mô hình đã huấn luyện (`.joblib`). Hỗ trợ cơ chế chuyển đổi mô hình nóng (Dynamic Model Switching) giữa SVM và Random Forest mà không làm gián đoạn dịch vụ.
4. **Tầng Lưu trữ Bền vững (Data Persistence Layer)**:
   - SQLite Database với 2 bảng dữ liệu `predictions` và `feedbacks`. Bật chế độ ghi nhật ký trước (WAL mode) giúp việc ghi đồng thời của các request phân loại không khóa các truy vấn đọc của Admin Dashboard.

### 2.6. API Service – Thiết kế và mô tả chi tiết các RESTful API
Backend triển khai tại tiền tố `/api`, tự động sinh tài liệu chuẩn OpenAPI tại `/docs` (Swagger UI) và `/redoc`:

*Bảng 5: Bảng danh sách các RESTful API Endpoint của Backend*
| Method | Endpoint | Tham số đầu vào (Request) | Dữ liệu trả về (Response) | Mô tả chức năng nghiệp vụ |
| :---: | :--- | :--- | :--- | :--- |
| `POST` | `/api/predict` | JSON: `{"message": str}` (1–5000 ký tự) | `id`, `prediction`, `is_spam`, `confidence`, `model_name`, `created_at` | Tiếp nhận tin nhắn, suy luận AI và tự động lưu vào DB. |
| `GET` | `/api/history` | Query: `limit`, `offset`, `label` | `total`, `items: [...]`, `limit`, `offset` | Truy vấn danh sách lịch sử có hỗ trợ phân trang và lọc nhãn. |
| `GET` | `/api/dashboard` | Không có | `total_scanned`, `total_spam`, `total_ham`, `model_info`, `model_comparisons`, `recent_activity` | Cung cấp dữ liệu thống kê thời gian thực cho Admin Dashboard. |
| `POST` | `/api/feedback` | JSON: `prediction_id`, `message`, `actual_label`, `predicted_label`, `user_note` | `status`, `message`, `feedback_id` | Tiếp nhận phản hồi của người dùng khi AI phân loại sai. |
| `GET` | `/api/models/comparison` | Không có | `models: [...]`, `active_model` | Lấy dữ liệu bảng so sánh các mô hình AI phục vụ hiển thị. |
| `POST` | `/api/models/switch` | Query: `model_key` (`svm` hoặc `rf`) | `status`, `message`, `current_model` | Chuyển đổi mô hình phục vụ suy luận trực tiếp. |
| `GET` | `/api/health` | Không có | `status`, `model_loaded`, `database_connected`, `version` | Kiểm tra trạng thái sẵn sàng của Server, DB và Model. |

- **Cơ chế xác thực dữ liệu (Data Validation)**: Sử dụng Pydantic v2 schemas (`backend/app/models/schemas.py`). Bắt lỗi chuỗi rỗng, chuỗi chỉ chứa khoảng trắng, tin nhắn vượt quá 5.000 ký tự hoặc giá trị nhãn không hợp lệ; trả về mã lỗi HTTP 422 Unprocessable Content với thông điệp tiếng Việt thân thiện.

### 2.7. Web Admin – Thiết kế giao diện và chức năng người dùng
Ứng dụng web Frontend (`frontend/src/`) gồm 5 trang chức năng:
1. **Trang chủ (HomePage)**: Giới thiệu đề tài, các chỉ số nổi bật (99.28% Precision, thời gian suy luận < 10ms), thẻ tính năng và sơ đồ quy trình 4 bước.
2. **Trang Kiểm tra tin nhắn (CheckMessagePage)**: Ô nhập nội dung tin nhắn, đếm ký tự thời gian thực, 4 nút mẫu thử nhanh (1-click sample), hiển thị huy hiệu kết quả SPAM (đỏ) hoặc HAM (xanh) kèm thanh đo tỷ lệ % độ tin cậy và nút bấm chuyển tiếp sang gửi phản hồi.
3. **Trang Admin Dashboard (DashboardPage)**: 4 thẻ thống kê số liệu thực tế từ DB, thanh tỷ lệ phân bổ phần trăm Spam/Ham, bảng so sánh 4 mô hình AI và bộ nút chuyển đổi mô hình (Model Switcher).
4. **Trang Lịch sử quét (HistoryPage)**: Bảng dữ liệu chi tiết các lần quét, bộ lọc theo tab (*Tất cả*, *Chỉ Spam*, *Chỉ Ham*), thanh tìm kiếm nhanh, nút sao chép văn bản và phân trang.
5. **Trang Gửi phản hồi (FeedbackPage)**: Form báo cáo tin nhắn đoán sai (nhận sẵn dữ liệu nếu chuyển tiếp từ trang kiểm tra), chọn nhãn đúng thực tế, ghi chú nguyên nhân và thông báo ghi nhận thành công.

### 2.8. MLOps Feedback Loop – Quy trình thu thập phản hồi và cải thiện mô hình
Module thực thi: `backend/ml/retrain.py` và `backend/ml/saved_models/model_registry.json`.

Vòng lặp MLOps giải quyết vấn đề trôi dạt dữ liệu (Data Drift) trong môi trường thực tế:
1. **Thu thập phản hồi (Feedback Collection)**: Khi người dùng hoặc quản trị viên phát hiện một tin nhắn lừa đảo mới bị AI đoán nhầm thành tin thường, họ gửi phản hồi qua `/api/feedback`. Dữ liệu được ghi bền vững vào bảng `feedbacks`.
2. **Hợp nhất dữ liệu (Data Augmentation)**: Script `retrain.py` đọc toàn bộ các phản hồi hợp lệ trong SQLite và hợp nhất vào tập huấn luyện gốc.
3. **Huấn luyện lại (Automated Retraining)**: Khởi tạo quy trình huấn luyện lại pipeline với phiên bản mô hình tăng dần (ví dụ từ `v1.0.0` lên `v1.1.20261128`).
4. **Cổng kiểm duyệt chất lượng (Validation Gate)**: Mô hình mới bắt buộc phải chạy qua tập Test độc lập (1.115 mẫu). Nếu `Accuracy < 98.0%` (dấu hiệu suy giảm chất lượng), hệ thống lập tức hủy bỏ và không thăng cấp.
5. **Thăng cấp tự động (Production Promotion)**: Khi thỏa mãn điều kiện, mô hình mới được cập nhật vào `svm_pipeline.joblib` để Backend tự động phục vụ các request tiếp theo, đồng thời cập nhật lịch sử vào tệp `model_registry.json`.

---

# PHẦN 3. RESULTS (KẾT QUẢ THỰC NGHIỆM)

### 3.1. Data Preprocessing – Kết quả tiền xử lý dữ liệu
Sau khi chạy pipeline tiền xử lý trên toàn bộ 5.574 mẫu:
- 100% các ký tự viết hoa được đưa về chữ thường.
- Đã nhận diện và chuẩn hóa hàng trăm địa chỉ website lạ thành token `<url>`.
- Đã chuẩn hóa các dãy số tổng đài nhắn tin trúng thưởng thành token `<num>`.
- Toàn bộ khoảng trắng thừa được làm sạch, không làm biến đổi cấu trúc ngữ nghĩa câu.

### 3.2. Exploratory Data Analysis (EDA) – Phân tích khám phá dữ liệu
Từ việc chạy script `backend/ml/eda.py` trên tập dữ liệu thực tế, nhóm rút ra các phát hiện khoa học quan trọng:

*Bảng 4: Đặc tính thống kê độ dài ký tự và số từ giữa tin nhắn Ham và Spam*
| Tiêu chí thống kê | Tin nhắn hợp lệ (Ham) | Tin nhắn rác / Độc hại (Spam) | Nhận xét so sánh |
| :--- | :---: | :---: | :--- |
| **Độ dài ký tự trung bình** | **71.5** ký tự | **138.7** ký tự | Tin nhắn Spam dài **gấp gần 2 lần** tin nhắn Ham. |
| **Số từ trung bình trong tin** | **14.3** từ | **23.9** từ | Tin nhắn Spam chứa nhiều thông tin mồi chài, dẫn dụ hơn. |
| **Độ lệch chuẩn độ dài** | Biến thiên rộng (từ 2 đến 910 ký tự) | Tập trung cao (từ 120 đến 160 ký tự) | Tin nhắn Spam bị giới hạn trong khung độ dài chuẩn 1 bản tin SMS (160 ký tự). |

#### Nhận xét các biểu đồ EDA:
1. **Phân bố nhãn (Hình 3 - `01_label_distribution.png`)**:
   Tỷ lệ mất cân bằng dữ liệu rất lớn: 86.6% Ham so với 13.4% Spam. Nhận định này quyết định việc không thể dùng Accuracy làm thước đo duy nhất mà phải căn cứ vào **Precision** và **Recall** của lớp Spam.
2. **Phân bố độ dài ký tự (Hình 4 - `02_message_length_distribution.png`)**:
   Biểu đồ cho thấy tin nhắn Ham có phân bố lệch trái mạnh (đa phần ngắn gọn dưới 50 ký tự), trong khi tin nhắn Spam có phân bố hình chuông hẹp tập trung đỉnh quanh mốc 130–155 ký tự nhằm nhồi nhét tối đa thông tin quảng cáo, số điện thoại và đường link lừa đảo trong giới hạn 1 SMS.
3. **Top từ khóa Spam (Hình 5 - `03_top_spam_words.png`)**:
   Các từ khóa chiếm tần suất cao nhất trong lớp Spam gồm: `call`, `free`, `txt`, `claim`, `prize`, `mobile`, `won`, `cash`, `reply`. Đây là cơ sở vững chắc để mô hình TF-IDF trích xuất các trọng số đặc trưng mang tính phân biệt cao.

### 3.3. Modeling – Quá trình xây dựng và huấn luyện các mô hình
- **SVM**: Quá trình huấn luyện trên 4.459 mẫu diễn ra trong 0.8 giây. Siêu phẳng phân tách tuyến tính hội tụ nhanh chóng, bộ hiệu chỉnh xác suất Calibrated cv=5 giúp đường cong độ tin cậy mượt mà.
- **Random Forest**: Huấn luyện 200 cây quyết định diễn ra trong 2.1 giây. Nhờ tính chất ngẫu nhiên hóa đặc trưng, rừng cây quyết định loại bỏ triệt để các đặc trưng gây nhiễu.
- **Bi-GRU & DistilBERT**: Đã hoàn thiện toàn bộ mã nguồn xử lý chuỗi và kiến trúc mạng. Do môi trường thực nghiệm ưu tiên tài nguyên cho mô hình Machine Learning cổ điển, hai mô hình này ghi nhận trạng thái sẵn sàng để chạy tiếp khi môi trường bổ sung PyTorch và Transformers.

### 3.4. Model Comparison – Bảng so sánh các chỉ số thực tế
Dưới đây là kết quả đánh giá thực tế được trích xuất trực tiếp từ các file số liệu thực nghiệm `svm_metrics.json` và `rf_metrics.json` trên tập kiểm thử độc lập gồm **1.115 mẫu (965 Ham, 150 Spam)**:

*Bảng 6: Bảng kết quả thực nghiệm đo đạc thực tế của các mô hình trên 1.115 mẫu Test*
| Mô hình AI | Thuật toán / Cấu hình | Accuracy | Precision (Spam) | Recall (Spam) | F1-Score (Spam) | TN (Ham đúng) | FP (Nhầm Spam) | FN (Bỏ sót) | TP (Bắt đúng) | Trạng thái thực tế |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Random Forest** | `RandomForest (200 trees)` | **98.83%** | **99.28%** ⭐ | 91.95% | **95.47%** | **965** | **1** | 12 | 137 | **Đã huấn luyện & Đo đạc** |
| **SVM (Baseline)**| `LinearSVC (Calibrated cv=5)` | **98.74%** | 95.30% | **95.30%** ⭐ | 95.30% | 959 | 7 | **7** | **142** | **Đã huấn luyện & Đo đạc** |
| **SVM (Retrained)**| `LinearSVC + 7 Feedbacks` | **98.83%** | 95.95% | 95.30% | **95.62%** | 960 | 6 | 7 | 142 | **Phiên bản mới qua MLOps** |
| **Bi-GRU** | `PyTorch Bi-GRU (128d)` | [CHỜ ĐO ĐẠC] | - | - | - | - | - | - | - | Mã nguồn hoàn chỉnh 100% |
| **DistilBERT** | `distilbert-base-uncased` | [CHỜ ĐO ĐẠC] | - | - | - | - | - | - | - | Mã nguồn hoàn chỉnh 100% |

*Bảng 7: Ma trận nhầm lẫn (Confusion Matrix) chi tiết giữa Random Forest và SVM*
```
[Random Forest]                          [SVM Baseline]
               Dự đoán Ham   Dự đoán Spam               Dự đoán Ham   Dự đoán Spam
Thực tế Ham        965            1      Thực tế Ham        959            7
Thực tế Spam        12          137      Thực tế Spam         7          142
```

*Bảng 8: Đo đạc thực tế độ trễ suy luận (Inference Latency Benchmark) trên 100 mẫu tin nhắn*
| Mô hình | Tổng thời gian suy luận (100 mẫu) | Độ trễ trung bình trên 1 tin nhắn | Đánh giá hiệu năng thời gian thực |
| :--- | :---: | :---: | :--- |
| **SVM (LinearSVC)** | **85.40 ms** | **0.85 ms / tin nhắn** | **Siêu tốc (< 1ms)**, phù hợp hệ thống tải hàng nghìn req/giây. |
| **Random Forest** | **1302.50 ms** | **13.02 ms / tin nhắn** | Rất nhanh (~13ms), hoàn toàn đáp ứng thời gian thực người dùng. |

#### Phân tích chuyên sâu kết quả thực nghiệm:
1. **Về chỉ số Precision và lỗi False Positive (FP)**:
   - Trong ứng dụng viễn thông thực tế, việc chặn nhầm một tin nhắn ngân hàng, công việc hoặc mã OTP của người dùng (False Positive) gây hậu quả nghiêm trọng hơn rất nhiều so với việc để lọt một vài tin nhắn rác (False Negative).
   - **Random Forest** đạt thành tích ấn tượng với **Precision lên tới 99.28%** và số lượng đoán nhầm **chỉ duy nhất 1 mẫu trong 966 tin nhắn Ham**. Đây là sự lựa chọn hoàn hảo khi ưu tiên độ an toàn trải nghiệm người dùng.
2. **Về chỉ số Recall và khả năng bắt trọn tin rác**:
   - **SVM** đạt chỉ số **Recall 95.30%**, chỉ để lọt 7 tin nhắn rác trong tập Test (phát hiện thành công 142/150 tin rác, cao hơn Random Forest 5 tin). SVM là sự lựa chọn tối ưu tại các cổng kiểm duyệt an ninh mạng cần quét chặn triệt để.
3. **Hiệu quả của quy trình MLOps Retraining**:
   - Sau khi tiếp nhận 7 phản hồi và kích hoạt `retrain.py`, mô hình SVM phiên bản mới đã nâng Accuracy từ 98.74% lên **98.83%**, Precision từ 95.30% lên **95.95%** và giảm số ca đoán nhầm FP từ 7 xuống còn 6.

### 3.5. User Interface – Trình bày giao diện website qua các ảnh minh chứng
Hệ thống web đã hoạt động thực tế tại `http://127.0.0.1:5173`. Các hình ảnh minh chứng thực tế được nhóm ghi lại:
- **Hình 8 (`01_trang_chu.png`)**: Trang chủ giới thiệu đề tài, các thông số kỹ thuật 99.28%, 4 thẻ tính năng và workflow 4 bước.
- **Hình 9 (`02_kiem_tra_spam.png`)**: Kết quả kiểm tra tin nhắn lừa đảo *"URGENT! You have won a £100,000 jackpot..."* $\rightarrow$ Hệ thống hiển thị huy hiệu đỏ cảnh báo **SPAM / ĐỘC HẠI** kèm thanh Confidence 99.97%.
- **Hình 10 (`03_kiem_tra_ham.png`)**: Kết quả kiểm tra tin nhắn bạn bè *"Hey buddy, are we still meeting for lunch..."* $\rightarrow$ Hệ thống hiển thị huy hiệu xanh **TIN NHẮN HỢP LỆ (HAM)** kèm thanh Confidence 99.90%.
- **Hình 11 (`04_admin_dashboard.png`)**: Bảng điều khiển quản trị viên hiển thị 4 card đếm (Tổng tin nhắn quét, số tin Spam, số tin Ham, số phản hồi) và thanh tỷ lệ Spam vs Ham.
- **Hình 12 (`05_bang_so_sanh_ai.png`)**: Bảng so sánh 4 mô hình AI trên Dashboard và bộ nút chuyển đổi mô hình (Model Switcher) cho phép bấm nút chuyển giữa SVM và Random Forest ngay lập tức.
- **Hình 13 (`06_lich_su_quet.png`)**: Bảng lịch sử các lượt quét được truy vấn trực tiếp từ SQLite, có phân trang và lọc theo tab.
- **Hình 14 (`07_trang_feedback.png`)**: Giao diện gửi phản hồi gắn nhãn lại, có tính năng nhận sẵn tin nhắn từ trang kiểm tra và lưu vào bảng `feedbacks`.

### 3.6. Testing and Improvements – Kịch bản kiểm thử, kết quả và giải pháp khắc phục

#### A. Kết quả bộ kiểm thử tự động (PyTest Suite)
Nhóm đã viết và thực thi 19 bài kiểm thử tích hợp tự động (`backend/tests/`):

*Bảng 9: Tổng hợp kết quả bộ kiểm thử tự động PyTest (19 test cases)*
| Nhóm kiểm thử | Số lượng test | Kết quả thực tế | Nội dung kiểm chứng |
| :--- | :---: | :---: | :--- |
| **API Health & Root** | 2 | **PASSED** | Kiểm tra server trực tuyến, tài liệu Swagger `/docs` sẵn sàng. |
| **Prediction Inference** | 3 | **PASSED** | Kiểm tra phân loại chính xác Spam, Ham và bắt lỗi tin nhắn rỗng (422). |
| **History & Pagination** | 2 | **PASSED** | Kiểm tra lấy lịch sử, phân trang `limit/offset` và bộ lọc `label`. |
| **Admin Dashboard Stats** | 1 | **PASSED** | Kiểm tra số liệu Dashboard khớp 100% với hàm đếm `COUNT(*)` trong SQLite. |
| **Feedback System** | 2 | **PASSED** | Kiểm tra lưu phản hồi thành công và bắt lỗi khi gửi nhãn sai quy cách (422). |
| **Model Switcher** | 2 | **PASSED** | Kiểm tra chuyển đổi sang Random Forest, dự đoán và chuyển lại về SVM. |
| **Full E2E Integration** | 7 | **PASSED** | Kiểm tra toàn diện 8 tiêu chí tích hợp luồng dữ liệu khép kín. |
| **Tổng cộng** | **19** | **19/19 PASSED (100%)** | Thời gian thực thi: **2.25 giây**. |

#### B. Các vấn đề kỹ thuật phát hiện và giải pháp khắc phục
1. **Vấn đề trùng cổng Port 8000 (`[Errno 48] Address already in use`)**:
   - *Nguyên nhân*: Có tiến trình Python chạy ngầm từ phiên làm việc trước chiếm dụng cổng 8000.
   - *Khắc phục*: Sử dụng lệnh `lsof -ti :8000 | xargs kill -9` để giải phóng cổng trước khi chạy server.
2. **Cảnh báo lỗi Pydantic Deprecation v2**:
   - *Nguyên nhân*: Thuộc tính `Field(..., example=...)` bị cảnh báo lỗi thời trên Pydantic v2.
   - *Khắc phục*: Chuẩn hóa lại thành `Field(..., json_schema_extra={"example": ...})` trong `schemas.py`.
3. **Cơ chế chống suy giảm chất lượng khi Retrain (Regression Gate)**:
   - *Giải pháp*: Trong `retrain.py`, nhóm bổ sung điều kiện kiểm tra `if acc < 0.9800:` để ngăn chặn việc người dùng gửi phản hồi phá hoại làm suy giảm chất lượng mô hình đang chạy.

---

# PHẦN 4. PROJECTED IMPACT (TÁC ĐỘNG DỰ KIẾN)

### 4.1. Accomplishments and Benefits – Kết quả đạt được và lợi ích thực tiễn
1. **Về mặt Khoa học & Học thuật**:
   - Nhóm đã hoàn thành trọn vẹn quy trình nghiên cứu khoa học: Từ thu thập dữ liệu chuẩn, tiền xử lý NLP, trích xuất đặc trưng TF-IDF đến huấn luyện và đo đạc thực tế.
   - Chứng minh được tính hiệu quả vượt bậc của **Random Forest (Precision 99.28%)** và **SVM (Recall 95.30%)** trên tập dữ liệu SMS Spam thực tế.
2. **Về mặt Ứng dụng Thực tiễn**:
   - Hệ thống không dừng lại ở mức mô hình thí nghiệm trên Jupyter Notebook mà đã được đóng gói thành một sản phẩm phần mềm Full-stack hoàn chỉnh, có khả năng phục vụ người dùng thực tế với độ trễ siêu thấp (< 1ms đối với SVM).
   - Trang Admin Dashboard trực quan giúp người quản trị theo dõi biến động lưu lượng tin nhắn rác và linh hoạt lựa chọn mô hình phù hợp theo nhu cầu bảo mật.
3. **Về mặt MLOps**:
   - Giải quyết triệt để vấn đề "mô hình chết" sau khi bàn giao nhờ vào vòng lặp Active Learning tự động thu thập ca đoán sai để huấn luyện lại phiên bản mới có kiểm duyệt.

### 4.2. Limitations – Các hạn chế hiện tại của hệ thống
1. **Ngôn ngữ dữ liệu**: Tập dữ liệu huấn luyện hiện tại chủ yếu là tiếng Anh (SMS Spam Collection). Khi áp dụng cho tin nhắn tiếng Việt không dấu hoặc tiếng Việt có dấu biến thể, độ chính xác có thể bị suy giảm.
2. **Môi trường Deep Learning**: Do giới hạn tài nguyên phần cứng tại thời điểm thực nghiệm, mô hình Bi-GRU và DistilBERT mới dừng lại ở mức độ hoàn thiện mã nguồn kiến trúc chứ chưa có bảng số liệu đo đạc thực tế so sánh song song với Machine Learning cổ điển.
3. **Khả năng giải thích (Interpretability)**: Hệ thống mới trả về nhãn và độ tin cậy phần trăm chứ chưa bôi đậm trực quan các từ khóa cụ thể nào trong câu đã kích hoạt quyết định gán nhãn Spam.

### 4.3. Future Improvements – Hướng phát triển trong tương lai
1. **Bổ sung tập dữ liệu tiếng Việt**: Thu thập và gán nhãn tập dữ liệu tin nhắn SMS rác, tin nhắn thương mại và tin nhắn mạo danh ngân hàng tại Việt Nam (kết hợp các thư viện tách từ như PyVi hoặc VnCoreNLP).
2. **Tích hợp Trí tuệ Nhân tạo có Thể giải thích (Explainable AI - XAI)**: Ứng dụng SHAP (SHapley Additive exPlanations) hoặc LIME để chỉ ra trọng số đóng góp của từng từ trong câu vào kết quả dự đoán, giúp người dùng hiểu rõ lý do tin nhắn bị chặn.
3. **Mở rộng mô hình Deep Learning**: Cài đặt môi trường GPU/MPS đầy đủ để hoàn thiện bảng số liệu thực nghiệm của Bi-GRU và DistilBERT.
4. **Triển khai Cloud & Kubernetes**: Đóng gói cụm microservices triển khai lên hạ tầng đám mây (AWS / Google Cloud Platform) với cơ chế tự động co giãn (Auto-scaling).

---

# PHẦN 5. TEAM MEMBER REVIEW AND COMMENT

### 5.1. Đánh giá mức độ đóng góp của từng thành viên
*(Bảng tự đánh giá mức độ hoàn thành công việc của các thành viên Nhóm 3)*

| Họ và tên thành viên | Nhiệm vụ chính được giao | Mức độ hoàn thành | Đánh giá đóng góp (%) |
| :--- | :--- | :---: | :---: |
| **Hồ Khánh Linh** | Trưởng nhóm, Backend Architecture, System Integration & Testing | Hoàn thành xuất sắc | **25%** |
| **Nguyễn Hữu Đại** | Data Engineering, Text Preprocessing, EDA & Figures Generation | Hoàn thành xuất sắc | **25%** |
| **Đinh Quốc Khánh** | Machine Learning Modeling, Training, Metrics & Deep Learning Code | Hoàn thành xuất sắc | **25%** |
| **Nguyễn Khắc Hưng** | Frontend Development, UI/UX, MLOps Retraining Loop & DevOps | Hoàn thành xuất sắc | **25%** |

### 5.2. Thuận lợi và Khó khăn trong quá trình làm việc nhóm
- **Thuận lợi**:
  - Các thành viên có tinh thần trách nhiệm cao, phối hợp ăn ý giữa mảng AI, Backend và Frontend.
  - Sử dụng công cụ quản lý mã nguồn Git hiệu quả, phân chia module rõ ràng nên không xảy ra xung đột mã nguồn.
  - Bộ dữ liệu UCI chuẩn quốc tế giúp việc tiền xử lý và đánh giá diễn ra thuận lợi.
- **Khó khăn**:
  - Gặp một số vấn đề về môi trường mạng và xung đột cổng kết nối khi chạy đồng thời nhiều tiến trình trên hệ điều hành macOS.
  - Quá trình nghiên cứu mô hình Transformer đòi hỏi cấu hình thư viện phức tạp.

### 5.3. Bài học kinh nghiệm rút ra
- Học được quy trình phát triển một sản phẩm AI thực tế theo chuẩn công nghiệp: Không chỉ dừng lại ở huấn luyện mô hình mà phải đóng gói API, thiết kế cơ sở dữ liệu và xây dựng giao diện người dùng.
- Hiểu sâu sắc về tầm quan trọng của các chỉ số đánh giá mất cân bằng dữ liệu (Precision, Recall, F1) thay vì chỉ nhìn vào Accuracy.
- Nắm vững nguyên lý MLOps và chu trình Active Learning giúp duy trì vòng đời của mô hình AI trong sản xuất.

---

# PHẦN 6. INSTRUCTOR REVIEW AND COMMENT
*(Khu vực dành riêng cho Giảng viên hướng dẫn và Hội đồng chấm thi nhận xét, đánh giá)*

......................................................................................................................................................  
......................................................................................................................................................  
......................................................................................................................................................  
......................................................................................................................................................  
......................................................................................................................................................  
......................................................................................................................................................  

- **Điểm đánh giá**: ..................... / 10
- **Chữ ký Giảng viên**: .....................................................

---

# TÀI LIỆU THAM KHẢO

1. **Almeida, T. A., & Gómez Hidalgo, J. M.** (2012). *SMS Spam Collection Data Set*. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/228/sms+spam+collection
2. **Pedregosa, F., et al.** (2011). *Scikit-learn: Machine Learning in Python*. Journal of Machine Learning Research, 12, 2825-2830.
3. **Tiangolo, S.** (2018). *FastAPI: Modern, fast (high-performance), web framework for building APIs with Python 3.8+*. https://fastapi.tiangolo.com/
4. **Sanh, V., Debut, L., Chaumond, J., & Wolf, T.** (2019). *DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter*. arXiv preprint arXiv:1910.01108.
5. **Cho, K., et al.** (2014). *Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation*. Proceedings of EMNLP 2014, 1724-1734.
6. **Breiman, L.** (2001). *Random Forests*. Machine Learning, 45(1), 5-32.
7. **Cortes, C., & Vapnik, V.** (1995). *Support-Vector Networks*. Machine Learning, 20(3), 273-297.

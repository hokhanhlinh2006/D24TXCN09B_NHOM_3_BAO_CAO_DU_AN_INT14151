"""
BỘ KIỂM THỬ TÍCH HỢP TOÀN DIỆN HỆ THỐNG SMART ANTI-SPAM (E2E INTEGRATION TEST)
Kiểm tra đầy đủ 8 tiêu chí theo yêu cầu của đồ án:
1. Frontend gọi đúng Backend (Contract & Route verification).
2. Backend sử dụng mô hình AI đã huấn luyện (Real AI Inference).
3. Kết quả dự đoán được lưu vào SQLite (Database persistence).
4. Dashboard lấy số liệu thực tế từ Database.
5. Lịch sử hiển thị dữ liệu thực (Pagination & Filter).
6. Feedback được lưu thành công vào SQLite.
7. API xử lý đúng dữ liệu không hợp lệ (Validation & Error handling).
8. Khả năng tương thích và chuyển đổi đa mô hình (SVM & Random Forest).
"""

import sqlite3
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db
from app.config import DATABASE_PATH
from app.services.ml_service import ml_service

@pytest.fixture(scope="session", autouse=True)
def init_environment():
    """Khởi tạo môi trường database sạch trước khi kiểm thử tích hợp."""
    init_db()

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client

# ==================== 1. KIỂM TRA ROUTE VÀ HEALTH ====================
def test_1_system_health_and_contract(client):
    """Tiêu chí 1: Backend sẵn sàng kết nối Frontend và mô hình AI đã nạp."""
    res = client.get("/api/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert data["model_loaded"] is True
    assert data["database_connected"] is True
    assert "version" in data
    print("\n[OK] Tiêu chí 1: Backend online, kết nối SQLite và Model sẵn sàng.")

# ==================== 2 & 3. DỰ ĐOÁN THỰC TẾ & LƯU SQLITE ====================
def test_2_and_3_predict_and_persistence(client):
    """Tiêu chí 2 & 3: Sử dụng AI thực tế & Lưu kết quả vào SQLite."""
    # Đếm số lượng record trước khi quét
    conn = sqlite3.connect(DATABASE_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM predictions")
    initial_count = cur.fetchone()[0]
    conn.close()

    # Tin nhắn Spam rõ ràng
    spam_payload = {
        "message": "WINNER! You have been specially selected to receive a £900 prize or a 5000 prize award! Call 09066364589 now."
    }
    spam_res = client.post("/api/predict", json=spam_payload)
    assert spam_res.status_code == 200
    spam_data = spam_res.json()
    assert spam_data["prediction"] == "spam"
    assert spam_data["is_spam"] is True
    assert spam_data["confidence"] > 0.8
    assert "SVM" in spam_data["model_name"]
    spam_id = spam_data["id"]

    # Tin nhắn Ham rõ ràng
    ham_payload = {
        "message": "Hi mom, I will be home around 6 PM for dinner. See you soon!"
    }
    ham_res = client.post("/api/predict", json=ham_payload)
    assert ham_res.status_code == 200
    ham_data = ham_res.json()
    assert ham_data["prediction"] == "ham"
    assert ham_data["is_spam"] is False
    assert ham_data["confidence"] > 0.8
    ham_id = ham_data["id"]

    # Kiểm tra trực tiếp trong SQLite
    conn = sqlite3.connect(DATABASE_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM predictions")
    new_count = cur.fetchone()[0]
    assert new_count == initial_count + 2

    # Kiểm tra tính toàn vẹn dữ liệu của record spam
    cur.execute("SELECT message_text, prediction, is_spam, confidence FROM predictions WHERE id = ?", (spam_id,))
    row = cur.fetchone()
    assert row is not None
    assert row[0] == spam_payload["message"]
    assert row[1] == "spam"
    assert row[2] == 1
    assert row[3] == spam_data["confidence"]

    # Kiểm tra record ham
    cur.execute("SELECT message_text, prediction, is_spam FROM predictions WHERE id = ?", (ham_id,))
    row_ham = cur.fetchone()
    assert row_ham is not None
    assert row_ham[1] == "ham"
    assert row_ham[2] == 0

    conn.close()
    print("[OK] Tiêu chí 2 & 3: Dự đoán AI thực tế & Lưu trữ chuẩn xác vào SQLite.")

# ==================== 4. DASHBOARD TRUY VẤN TỪ DATABASE ====================
def test_4_dashboard_matches_database(client):
    """Tiêu chí 4: Dashboard lấy số liệu thực tế từ Database."""
    conn = sqlite3.connect(DATABASE_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM predictions")
    expected_total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM predictions WHERE prediction = 'spam'")
    expected_spam = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM predictions WHERE prediction = 'ham'")
    expected_ham = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM feedbacks")
    expected_feedbacks = cur.fetchone()[0]
    conn.close()

    res = client.get("/api/dashboard")
    assert res.status_code == 200
    dash = res.json()

    assert dash["total_scanned"] == expected_total
    assert dash["total_spam"] == expected_spam
    assert dash["total_ham"] == expected_ham
    assert dash["total_feedbacks"] == expected_feedbacks

    if expected_total > 0:
        expected_spam_pct = round((expected_spam / expected_total) * 100, 2)
        assert dash["spam_percentage"] == expected_spam_pct

    # Kiểm tra model info
    assert "model_info" in dash
    assert dash["model_info"]["status"] == "ready"
    assert len(dash["model_comparisons"]) == 4  # 4 mô hình SVM, RF, Bi-GRU, DistilBERT

    print("[OK] Tiêu chí 4: Dashboard khớp 100% với số liệu SQLite thực tế.")

# ==================== 5. LỊCH SỬ HIỂN THỊ DỮ LIỆU THỰC ====================
def test_5_history_pagination_and_filter(client):
    """Tiêu chí 5: Lịch sử hiển thị dữ liệu thực, hỗ trợ phân trang và lọc nhãn."""
    # Lấy toàn bộ
    res_all = client.get("/api/history?limit=10&offset=0")
    assert res_all.status_code == 200
    data_all = res_all.json()
    assert data_all["total"] >= 2
    assert len(data_all["items"]) <= 10

    # Lọc Spam
    res_spam = client.get("/api/history?label=spam")
    assert res_spam.status_code == 200
    data_spam = res_spam.json()
    for item in data_spam["items"]:
        assert item["prediction"] == "spam"
        assert item["is_spam"] is True

    # Lọc Ham
    res_ham = client.get("/api/history?label=ham")
    assert res_ham.status_code == 200
    data_ham = res_ham.json()
    for item in data_ham["items"]:
        assert item["prediction"] == "ham"
        assert item["is_spam"] is False

    print("[OK] Tiêu chí 5: Lịch sử hiển thị chuẩn xác, phân trang & lọc nhãn hoạt động tốt.")

# ==================== 6. FEEDBACK LƯU THÀNH CÔNG VÀO DATABASE ====================
def test_6_feedback_saved_successfully(client):
    """Tiêu chí 6: Feedback lưu thành công vào SQLite."""
    conn = sqlite3.connect(DATABASE_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM feedbacks")
    initial_feedbacks = cur.fetchone()[0]
    conn.close()

    feedback_payload = {
        "prediction_id": 1,
        "message": "Hey! Click here for your exclusive free gift voucher at http://scam.me",
        "actual_label": "spam",
        "predicted_label": "ham",
        "user_note": "AI đoán nhầm thành ham, tin này có link rút gọn lừa đảo."
    }

    res = client.post("/api/feedback", json=feedback_payload)
    assert res.status_code == 201
    res_data = res.json()
    assert res_data["status"] == "success"
    fb_id = res_data["feedback_id"]

    # Kiểm tra trong SQLite
    conn = sqlite3.connect(DATABASE_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM feedbacks")
    new_feedbacks = cur.fetchone()[0]
    assert new_feedbacks == initial_feedbacks + 1

    cur.execute("SELECT message_text, actual_label, predicted_label, user_note FROM feedbacks WHERE id = ?", (fb_id,))
    row = cur.fetchone()
    assert row is not None
    assert row[0] == feedback_payload["message"]
    assert row[1] == "spam"
    assert row[2] == "ham"
    assert row[3] == feedback_payload["user_note"]
    conn.close()

    print("[OK] Tiêu chí 6: Feedback được lưu thành công vào cơ sở dữ liệu SQLite.")

# ==================== 7. XỬ LÝ DỮ LIỆU ĐẦU VÀO KHÔNG HỢP LỆ ====================
def test_7_validation_error_handling(client):
    """Tiêu chí 7: Xử lý đúng dữ liệu không hợp lệ (422, 400)."""
    # 1. Tin nhắn rỗng
    res_empty = client.post("/api/predict", json={"message": ""})
    assert res_empty.status_code == 422
    assert "error" in res_empty.json()

    # 2. Tin nhắn chỉ chứa khoảng trắng
    res_spaces = client.post("/api/predict", json={"message": "     "})
    assert res_spaces.status_code == 422

    # 3. Tin nhắn vượt quá 5000 ký tự
    long_message = "A" * 5001
    res_long = client.post("/api/predict", json={"message": long_message})
    assert res_long.status_code == 422

    # 4. Feedback gửi actual_label sai quy cách (không phải 'spam' hoặc 'ham')
    res_invalid_label = client.post("/api/feedback", json={
        "message": "Test message",
        "actual_label": "unknown_label"
    })
    assert res_invalid_label.status_code == 422

    # 5. Chuyển đổi mô hình không tồn tại
    res_invalid_model = client.post("/api/models/switch?model_key=non_existing_model")
    assert res_invalid_model.status_code == 400

    print("[OK] Tiêu chí 7: Toàn bộ trường hợp dữ liệu không hợp lệ đều bị từ chối với mã lỗi 422 / 400 rõ ràng.")

# ==================== 8. CHUYỂN ĐỔI MÔ HÌNH VÀ KIỂM TRA ĐA MÔ HÌNH ====================
def test_8_multi_model_switching(client):
    """Tiêu chí 8: Chuyển đổi linh hoạt giữa SVM và Random Forest."""
    # Chuyển sang Random Forest
    res_rf = client.post("/api/models/switch?model_key=rf")
    assert res_rf.status_code == 200
    assert "Random Forest" in res_rf.json()["current_model"]["name"]

    # Kiểm tra suy luận với Random Forest
    rf_pred = client.post("/api/predict", json={
        "message": "URGENT! You have won a 1 week FREE membership in our £100,000 prize jackpot! Txt CLAIM to 81010 to receive."
    })
    assert rf_pred.status_code == 200
    assert rf_pred.json()["prediction"] == "spam"
    assert "Random Forest" in rf_pred.json()["model_name"]

    # Chuyển lại về SVM
    res_svm = client.post("/api/models/switch?model_key=svm")
    assert res_svm.status_code == 200
    assert "SVM" in res_svm.json()["current_model"]["name"]

    print("[OK] Tiêu chí 8: Chuyển đổi đa mô hình (SVM <-> Random Forest) hoạt động mượt mà.")

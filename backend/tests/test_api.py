import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db

@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """Khởi tạo database trước khi chạy test suite."""
    init_db()

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client

def test_health_check(client):
    """Kiểm tra endpoint /api/health."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["model_loaded"] is True
    assert data["database_connected"] is True

def test_root_endpoint(client):
    """Kiểm tra endpoint / trả về thông tin chào mừng."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "documentation" in data
    assert data["status"] == "online"

def test_predict_spam_message(client):
    """Kiểm tra dự đoán tin nhắn Spam rõ ràng."""
    payload = {
        "message": "URGENT! You have won a 1 week FREE membership in our £100,000 prize jackpot! Txt CLAIM to 81010 to receive."
    }
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["prediction"] == "spam"
    assert data["is_spam"] is True
    assert 0.0 <= data["confidence"] <= 1.0
    assert "id" in data
    assert data["id"] > 0

def test_predict_ham_message(client):
    """Kiểm tra dự đoán tin nhắn Ham bình thường."""
    payload = {
        "message": "Hey friend, what time are we meeting for lunch at the cafeteria today?"
    }
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["prediction"] == "ham"
    assert data["is_spam"] is False
    assert 0.0 <= data["confidence"] <= 1.0
    assert "id" in data

def test_predict_validation_empty_message(client):
    """Kiểm tra dữ liệu đầu vào: tin nhắn rỗng."""
    payload = {"message": "   "}
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 422
    data = response.json()
    assert "error" in data

def test_history_endpoint(client):
    """Kiểm tra endpoint /api/history."""
    response = client.get("/api/history?limit=10&offset=0")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "items" in data
    assert isinstance(data["items"], list)
    assert len(data["items"]) >= 2  # Ít nhất 2 bản ghi từ các test trước

def test_history_filter_by_label(client):
    """Kiểm tra lọc lịch sử theo nhãn spam/ham."""
    response = client.get("/api/history?label=spam")
    assert response.status_code == 200
    data = response.json()
    for item in data["items"]:
        assert item["prediction"] == "spam"

def test_dashboard_endpoint(client):
    """Kiểm tra endpoint /api/dashboard."""
    response = client.get("/api/dashboard")
    assert response.status_code == 200
    data = response.json()
    assert "total_scanned" in data
    assert "total_spam" in data
    assert "total_ham" in data
    assert "spam_percentage" in data
    assert "model_info" in data
    assert data["total_scanned"] >= 2
    assert data["model_info"]["status"] == "ready"

def test_submit_feedback_valid(client):
    """Kiểm tra gửi phản hồi hợp lệ từ người dùng."""
    payload = {
        "prediction_id": 1,
        "message": "Call this number immediately for your prize",
        "actual_label": "spam",
        "predicted_label": "ham",
        "user_note": "Hệ thống đoán nhầm thành ham, đây là tin lừa đảo trúng thưởng."
    }
    response = client.post("/api/feedback", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "success"
    assert "feedback_id" in data
    assert data["feedback_id"] > 0

def test_submit_feedback_invalid_label(client):
    """Kiểm tra gửi phản hồi với nhãn không hợp lệ (không phải spam/ham)."""
    payload = {
        "message": "Random message",
        "actual_label": "invalid_label"
    }
    response = client.post("/api/feedback", json=payload)
    assert response.status_code == 422

def test_models_comparison_endpoint(client):
    """Kiểm tra API lấy danh sách so sánh 4 mô hình."""
    response = client.get("/api/models/comparison")
    assert response.status_code == 200
    data = response.json()
    assert "models" in data
    assert len(data["models"]) == 4

def test_models_switch_endpoint(client):
    """Kiểm tra chuyển đổi mô hình sang Random Forest và dự đoán."""
    # 1. Chuyển sang Random Forest
    switch_res = client.post("/api/models/switch?model_key=rf")
    assert switch_res.status_code == 200
    assert "Random Forest" in switch_res.json()["current_model"]["name"]

    # 2. Thử dự đoán bằng Random Forest
    pred_res = client.post("/api/predict", json={"message": "URGENT! You have won a 1 week FREE membership in our £100,000 prize jackpot! Txt CLAIM to 81010 to receive."})
    assert pred_res.status_code == 200
    assert pred_res.json()["prediction"] == "spam"
    assert "Random Forest" in pred_res.json()["model_name"]

    # 3. Chuyển lại về SVM
    switch_back = client.post("/api/models/switch?model_key=svm")
    assert switch_back.status_code == 200
    assert "SVM" in switch_back.json()["current_model"]["name"]

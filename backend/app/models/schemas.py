from pydantic import BaseModel, Field, field_validator
from typing import List, Optional, Any, Dict

# ==================== SCHEMAS CHO PREDICT ====================

class PredictRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Nội dung tin nhắn cần kiểm tra",
        json_schema_extra={"example": "Congratulations! You have won a $1,000 Walmart Gift Card. Click here to claim."}
    )

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Nội dung tin nhắn không được để trống hoặc chỉ chứa khoảng trắng.")
        return trimmed

class PredictResponse(BaseModel):
    id: int = Field(..., description="ID của lần quét trong cơ sở dữ liệu")
    message: str = Field(..., description="Nội dung tin nhắn gốc")
    prediction: str = Field(..., description="Kết quả phân loại: 'spam' hoặc 'ham'")
    is_spam: bool = Field(..., description="True nếu là tin nhắn rác / độc hại")
    confidence: float = Field(..., description="Độ tin cậy của mô hình (0.0 đến 1.0)")
    confidence_percentage: str = Field(..., description="Độ tin cậy định dạng phần trăm")
    model_name: str = Field(..., description="Tên mô hình AI được sử dụng")
    created_at: str = Field(..., description="Thời gian kiểm tra")

# ==================== SCHEMAS CHO HISTORY ====================

class HistoryItem(BaseModel):
    id: int
    message_text: str
    prediction: str
    is_spam: bool
    confidence: float
    model_name: str
    created_at: str

class HistoryResponse(BaseModel):
    total: int = Field(..., description="Tổng số bản ghi theo bộ lọc")
    limit: int
    offset: int
    items: List[HistoryItem]

# ==================== SCHEMAS CHO FEEDBACK ====================

class FeedbackRequest(BaseModel):
    prediction_id: Optional[int] = Field(None, description="ID của lần dự đoán (nếu có)")
    message: str = Field(..., min_length=1, max_length=5000, description="Nội dung tin nhắn được phản hồi")
    actual_label: str = Field(..., description="Nhãn thực tế đúng do người dùng cung cấp ('spam' hoặc 'ham')")
    predicted_label: Optional[str] = Field(None, description="Nhãn mà mô hình đã dự đoán trước đó")
    user_note: Optional[str] = Field(None, max_length=500, description="Ghi chú thêm của người dùng")

    @field_validator("actual_label")
    @classmethod
    def validate_actual_label(cls, v: str) -> str:
        label = v.strip().lower()
        if label not in ["spam", "ham"]:
            raise ValueError("actual_label chỉ nhận giá trị 'spam' hoặc 'ham'.")
        return label

    @field_validator("message")
    @classmethod
    def validate_feedback_message(cls, v: str) -> str:
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("Tin nhắn không được để trống.")
        return trimmed

class FeedbackResponse(BaseModel):
    status: str
    message: str
    feedback_id: int

# ==================== SCHEMAS CHO DASHBOARD ====================

class ModelInfo(BaseModel):
    key: Optional[str] = "svm"
    name: str
    algorithm: str
    status: str
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    train_samples: int
    test_samples: int

class DashboardResponse(BaseModel):
    total_scanned: int
    total_spam: int
    total_ham: int
    spam_percentage: float
    ham_percentage: float
    total_feedbacks: int
    model_info: ModelInfo
    model_comparisons: List[Dict[str, Any]] = []
    recent_activity: List[HistoryItem]

# ==================== SCHEMAS CHO HEALTH & ERROR ====================

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    model_name: str
    database_connected: bool
    version: str

class ErrorResponse(BaseModel):
    error: str
    detail: Any

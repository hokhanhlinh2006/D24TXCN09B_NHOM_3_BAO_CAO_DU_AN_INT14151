from fastapi import APIRouter, HTTPException, Query, status
from typing import Optional
from datetime import datetime

from app.models.schemas import (
    PredictRequest,
    PredictResponse,
    HistoryResponse,
    FeedbackRequest,
    FeedbackResponse,
    DashboardResponse,
    HealthResponse
)
from app.services.ml_service import ml_service
from app.services.data_service import data_service
from app.config import APP_VERSION

router = APIRouter(prefix="/api", tags=["Smart Anti-Spam Endpoints"])

@router.post(
    "/predict",
    response_model=PredictResponse,
    status_code=status.HTTP_200_OK,
    summary="Phân loại tin nhắn (Spam / Ham)",
    description="Nhận nội dung tin nhắn, sử dụng mô hình Machine Learning thực tế để phân loại và lưu kết quả vào cơ sở dữ liệu."
)
async def predict_message(request: PredictRequest):
    if not ml_service.is_ready():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Mô hình AI chưa sẵn sàng hoặc đang được huấn luyện."
        )

    try:
        # Thực hiện dự đoán bằng mô hình thực tế
        prediction, confidence, is_spam = ml_service.predict(request.message)

        # Lưu vào database
        record_id = data_service.save_prediction(
            message_text=request.message,
            prediction=prediction,
            confidence=confidence,
            is_spam=is_spam,
            model_name=ml_service.model_name
        )

        return PredictResponse(
            id=record_id,
            message=request.message,
            prediction=prediction,
            is_spam=is_spam,
            confidence=confidence,
            confidence_percentage=f"{confidence * 100:.2f}%",
            model_name=ml_service.model_name,
            created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi trong quá trình phân loại: {str(e)}"
        )

@router.get(
    "/history",
    response_model=HistoryResponse,
    status_code=status.HTTP_200_OK,
    summary="Lấy lịch sử kiểm tra tin nhắn",
    description="Trả về danh sách các tin nhắn đã được kiểm tra kèm nhãn dự đoán và độ tin cậy. Hỗ trợ phân trang và lọc nhãn."
)
async def get_history(
    limit: int = Query(20, ge=1, le=100, description="Số lượng bản ghi mỗi trang (1-100)"),
    offset: int = Query(0, ge=0, description="Vị trí bắt đầu lấy bản ghi"),
    label: Optional[str] = Query(None, description="Bộ lọc nhãn: 'spam', 'ham' hoặc bỏ trống để lấy tất cả")
):
    try:
        result = data_service.get_history(limit=limit, offset=offset, label_filter=label)
        return HistoryResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi truy vấn lịch sử: {str(e)}"
        )

@router.get(
    "/dashboard",
    response_model=DashboardResponse,
    status_code=status.HTTP_200_OK,
    summary="Lấy thống kê cho trang Admin Dashboard",
    description="Cung cấp các chỉ số tổng quan: tổng số tin nhắn đã quét, tỷ lệ spam/ham, số lượng phản hồi và thông tin mô hình."
)
async def get_dashboard():
    try:
        stats = data_service.get_dashboard_stats(ml_service)
        return DashboardResponse(**stats)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi tổng hợp số liệu dashboard: {str(e)}"
        )

@router.post(
    "/feedback",
    response_model=FeedbackResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Tiếp nhận phản hồi người dùng",
    description="Cho phép người dùng hoặc quản trị viên gắn nhãn lại nếu mô hình dự đoán sai, phục vụ cải thiện và huấn luyện lại mô hình."
)
async def submit_feedback(request: FeedbackRequest):
    try:
        feedback_id = data_service.save_feedback(
            prediction_id=request.prediction_id,
            message_text=request.message,
            actual_label=request.actual_label,
            predicted_label=request.predicted_label,
            user_note=request.user_note
        )

        return FeedbackResponse(
            status="success",
            message="Phản hồi đã được ghi nhận thành công để phục vụ retraining.",
            feedback_id=feedback_id
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi lưu phản hồi: {str(e)}"
        )

@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Kiểm tra trạng thái hệ thống",
    description="Kiểm tra tính sẵn sàng của server, kết nối SQLite và mô hình AI."
)
async def health_check():
    return HealthResponse(
        status="healthy",
        model_loaded=ml_service.is_ready(),
        model_name=ml_service.model_name,
        database_connected=True,
        version=APP_VERSION
    )

@router.get(
    "/models/comparison",
    status_code=status.HTTP_200_OK,
    summary="Bảng so sánh 4 mô hình AI",
    description="Lấy danh sách các mô hình được nghiên cứu kèm số liệu đánh giá thực nghiệm (Accuracy, Precision, Recall, F1, Confusion Matrix)."
)
async def get_models_comparison():
    return {
        "models": ml_service.get_comparison(),
        "active_model": ml_service.active_key
    }

@router.post(
    "/models/switch",
    status_code=status.HTTP_200_OK,
    summary="Chuyển đổi mô hình phục vụ suy luận",
    description="Cho phép chọn mô hình phân loại: 'svm' hoặc 'rf' (Random Forest)."
)
async def switch_model(model_key: str = Query(..., description="Mã mô hình ('svm' hoặc 'rf')")):
    try:
        updated_info = ml_service.switch_model(model_key.lower().strip())
        return {
            "status": "success",
            "message": f"Đã chuyển đổi sang mô hình: {ml_service.model_name}",
            "current_model": updated_info
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

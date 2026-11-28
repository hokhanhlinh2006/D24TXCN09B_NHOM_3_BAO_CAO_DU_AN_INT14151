from typing import List, Dict, Any, Optional
from datetime import datetime
from app.database import get_db_connection

class DataService:
    """Service thao tác với cơ sở dữ liệu SQLite cho dự đoán, lịch sử, phản hồi và thống kê."""

    @staticmethod
    def save_prediction(
        message_text: str,
        prediction: str,
        confidence: float,
        is_spam: bool,
        model_name: str
    ) -> int:
        """Lưu kết quả dự đoán vào bảng predictions."""
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO predictions (message_text, prediction, confidence, is_spam, model_name, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    message_text,
                    prediction,
                    confidence,
                    1 if is_spam else 0,
                    model_name,
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                )
            )
            conn.commit()
            return cursor.lastrowid

    @staticmethod
    def get_history(
        limit: int = 20,
        offset: int = 0,
        label_filter: Optional[str] = None
    ) -> Dict[str, Any]:
        """Lấy danh sách lịch sử kiểm tra tin nhắn có hỗ trợ phân trang và lọc nhãn."""
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            where_clause = ""
            params = []
            if label_filter and label_filter.lower() in ["spam", "ham"]:
                where_clause = "WHERE prediction = ?"
                params.append(label_filter.lower())

            # Đếm tổng số bản ghi
            count_query = f"SELECT COUNT(*) as total FROM predictions {where_clause}"
            cursor.execute(count_query, params)
            total = cursor.fetchone()["total"]

            # Lấy danh sách bản ghi
            data_query = f"""
                SELECT id, message_text, prediction, is_spam, confidence, model_name, created_at
                FROM predictions
                {where_clause}
                ORDER BY id DESC
                LIMIT ? OFFSET ?
            """
            cursor.execute(data_query, params + [limit, offset])
            rows = cursor.fetchall()

            items = [
                {
                    "id": row["id"],
                    "message_text": row["message_text"],
                    "prediction": row["prediction"],
                    "is_spam": bool(row["is_spam"]),
                    "confidence": row["confidence"],
                    "model_name": row["model_name"],
                    "created_at": str(row["created_at"])
                }
                for row in rows
            ]

            return {
                "total": total,
                "limit": limit,
                "offset": offset,
                "items": items
            }

    @staticmethod
    def save_feedback(
        message_text: str,
        actual_label: str,
        prediction_id: Optional[int] = None,
        predicted_label: Optional[str] = None,
        user_note: Optional[str] = None
    ) -> int:
        """Lưu phản hồi của người dùng vào bảng feedbacks."""
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO feedbacks (prediction_id, message_text, actual_label, predicted_label, user_note, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    prediction_id,
                    message_text,
                    actual_label,
                    predicted_label,
                    user_note,
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                )
            )
            conn.commit()
            return cursor.lastrowid

    @staticmethod
    def get_dashboard_stats(ml_service_instance) -> Dict[str, Any]:
        """Tính toán các chỉ số thống kê phục vụ trang Admin Dashboard."""
        with get_db_connection() as conn:
            cursor = conn.cursor()

            # Tổng số tin nhắn đã quét
            cursor.execute("SELECT COUNT(*) as total FROM predictions")
            total_scanned = cursor.fetchone()["total"]

            # Số lượng spam và ham
            cursor.execute("SELECT COUNT(*) as cnt FROM predictions WHERE prediction = 'spam'")
            total_spam = cursor.fetchone()["cnt"]

            cursor.execute("SELECT COUNT(*) as cnt FROM predictions WHERE prediction = 'ham'")
            total_ham = cursor.fetchone()["cnt"]

            # Tỉ lệ phần trăm
            spam_percentage = round((total_spam / total_scanned * 100), 2) if total_scanned > 0 else 0.0
            ham_percentage = round((total_ham / total_scanned * 100), 2) if total_scanned > 0 else 0.0

            # Tổng số phản hồi
            cursor.execute("SELECT COUNT(*) as cnt FROM feedbacks")
            total_feedbacks = cursor.fetchone()["cnt"]

            # 5 hoạt động gần đây nhất
            cursor.execute("""
                SELECT id, message_text, prediction, is_spam, confidence, model_name, created_at
                FROM predictions
                ORDER BY id DESC
                LIMIT 5
            """)
            recent_rows = cursor.fetchall()
            recent_activity = [
                {
                    "id": r["id"],
                    "message_text": r["message_text"],
                    "prediction": r["prediction"],
                    "is_spam": bool(r["is_spam"]),
                    "confidence": r["confidence"],
                    "model_name": r["model_name"],
                    "created_at": str(r["created_at"])
                }
                for r in recent_rows
            ]

            return {
                "total_scanned": total_scanned,
                "total_spam": total_spam,
                "total_ham": total_ham,
                "spam_percentage": spam_percentage,
                "ham_percentage": ham_percentage,
                "total_feedbacks": total_feedbacks,
                "model_info": ml_service_instance.get_model_info(),
                "model_comparisons": ml_service_instance.get_comparison(),
                "recent_activity": recent_activity
            }

data_service = DataService()

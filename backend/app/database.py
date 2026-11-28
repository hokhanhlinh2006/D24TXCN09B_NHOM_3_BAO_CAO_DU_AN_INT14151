import sqlite3
from contextlib import contextmanager
from app.config import DATABASE_PATH

def init_db():
    """Khởi tạo bảng cơ sở dữ liệu SQLite nếu chưa tồn tại."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Bật chế độ WAL để tăng hiệu năng đọc/ghi đồng thời
    cursor.execute("PRAGMA journal_mode=WAL;")
    
    # Bảng 1: predictions (lưu lịch sử kiểm tra tin nhắn)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message_text TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence REAL NOT NULL,
            is_spam INTEGER NOT NULL,
            model_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # Bảng 2: feedbacks (lưu phản hồi của người dùng khi AI phân loại sai)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedbacks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction_id INTEGER,
            message_text TEXT NOT NULL,
            actual_label TEXT NOT NULL,
            predicted_label TEXT,
            user_note TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (prediction_id) REFERENCES predictions(id)
        );
    """)

    # Tạo chỉ mục (Index) để truy vấn lịch sử và thống kê nhanh hơn
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_predictions_created ON predictions(created_at DESC);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_predictions_label ON predictions(prediction);")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_feedbacks_created ON feedbacks(created_at DESC);")

    conn.commit()
    conn.close()

@contextmanager
def get_db_connection():
    """Context manager để mở và tự động đóng kết nối SQLite an toàn."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Trả về kết quả dạng dictionary key-value
    try:
        yield conn
    finally:
        conn.close()

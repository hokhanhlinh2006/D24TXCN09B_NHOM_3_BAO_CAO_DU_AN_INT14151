"""
Module xử lý dữ liệu (Data Pipeline) cho toàn bộ các mô hình Machine Learning / Deep Learning.
- Nguồn dữ liệu: SMS Spam Collection Dataset (UCI Machine Learning Repository).
- Địa chỉ tham chiếu: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Mô tả: Tập 5.574 tin nhắn văn bản tiếng Anh gán nhãn 'ham' (hợp lệ) hoặc 'spam' (rác/lừa đảo).
"""

import re
from pathlib import Path
from typing import Tuple
import pandas as pd
from sklearn.model_selection import train_test_split

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "sms_spam.tsv"

def clean_text(text: str) -> str:
    """
    Tiền xử lý văn bản:
    1. Chuyển về chữ thường (lowercase).
    2. Chuẩn hóa liên kết web (URL) thành token <URL>.
    3. Chuẩn hóa chuỗi số (số điện thoại, mã pin) thành token <NUM>.
    4. Loại bỏ các ký tự đặc biệt gây nhiễu nhưng giữ lại từ vựng.
    5. Xóa bỏ khoảng trắng thừa.
    """
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', ' <url> ', text)
    text = re.sub(r'\b\d{4,}\b', ' <num> ', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def load_and_preprocess_data(test_size: float = 0.20, random_state: int = 42) -> Tuple[pd.Series, pd.Series, pd.Series, pd.Series, pd.DataFrame]:
    """
    Nạp dữ liệu từ TSV, tiền xử lý và chia tách tập Train / Test.
    Sử dụng stratify=y để bảo toàn tỉ lệ phân bố giữa Spam và Ham ở cả 2 tập.
    """
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Không tìm thấy tập dữ liệu tại: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH, sep="\t", header=None, names=["label", "message"], quoting=3)
    df = df.dropna(subset=["label", "message"])
    df["label"] = df["label"].str.strip().str.lower()
    df = df[df["label"].isin(["ham", "spam"])].copy()

    # Áp dụng tiền xử lý văn bản
    df["cleaned_message"] = df["message"].apply(clean_text)

    X = df["cleaned_message"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )

    return X_train, X_test, y_train, y_test, df

if __name__ == "__main__":
    X_train, X_test, y_train, y_test, df = load_and_preprocess_data()
    print("=== THÔNG TIN TẬP DỮ LIỆU ===")
    print(f"Tổng số bản ghi: {len(df)}")
    print(f"Phân bố nhãn toàn bộ:\n{df['label'].value_counts()}")
    print(f"Tập Train: {len(X_train)} mẫu (Spam: {(y_train=='spam').sum()}, Ham: {(y_train=='ham').sum()})")
    print(f"Tập Test : {len(X_test)} mẫu (Spam: {(y_test=='spam').sum()}, Ham: {(y_test=='ham').sum()})")

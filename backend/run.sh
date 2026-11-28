#!/bin/bash
# Script khởi chạy Backend FastAPI cho môi trường phát triển

cd "$(dirname "$0")"

if [ -f ".venv/bin/activate" ]; then
    echo "Kích hoạt môi trường ảo Python (.venv)..."
    source .venv/bin/activate
else
    echo "Không tìm thấy .venv, sử dụng python mặc định của hệ thống..."
fi

echo "Khởi động FastAPI server tại http://127.0.0.1:8000"
echo "Tài liệu API Swagger UI: http://127.0.0.1:8000/docs"
echo "Tài liệu ReDoc:          http://127.0.0.1:8000/redoc"

export PYTHONPATH=.
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

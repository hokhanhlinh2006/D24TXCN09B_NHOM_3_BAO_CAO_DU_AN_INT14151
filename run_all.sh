#!/bin/bash
# Script khởi chạy đồng thời Backend FastAPI và Frontend React

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=========================================================="
echo "KHỞI CHẠY HỆ THỐNG SMART ANTI-SPAM & MALICIOUS CONTENT"
echo "=========================================================="

# 1. Khởi động Backend
echo "[1/2] Đang khởi động Backend FastAPI (Port 8000)..."
cd "$ROOT_DIR/backend"
if [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate
fi
export PYTHONPATH=.
uvicorn app.main:app --host 127.0.0.1 --port 8000 &
BACKEND_PID=$!

sleep 2

# 2. Khởi động Frontend
echo "[2/2] Đang khởi động Frontend React + Vite (Port 5173)..."
cd "$ROOT_DIR/frontend"
npm run dev -- --host 127.0.0.1 --port 5173 &
FRONTEND_PID=$!

echo ""
echo "=========================================================="
echo "HỆ THỐNG ĐÃ SẴN SÀNG:"
echo "-> Frontend:     http://127.0.0.1:5173"
echo "-> Backend API:  http://127.0.0.1:8000"
echo "-> Swagger Docs: http://127.0.0.1:8000/docs"
echo "=========================================================="
echo "Nhấn Ctrl+C để dừng toàn bộ hệ thống."

# Bắt tín hiệu Ctrl+C để tắt cả hai tiến trình
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'Đã tắt toàn bộ hệ thống.'; exit" SIGINT SIGTERM

wait

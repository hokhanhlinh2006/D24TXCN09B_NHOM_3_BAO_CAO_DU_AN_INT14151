#!/bin/bash
# Script khởi động Frontend React + Vite

cd "$(dirname "$0")"

echo "Khởi động Frontend tại http://127.0.0.1:5173"
npm run dev -- --host 127.0.0.1 --port 5173

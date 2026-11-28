#!/usr/bin/env python3
import subprocess
import time
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT_DIR = Path("/Users/khanhly/Desktop/smart-anti-spam/screenshots")
OUT_DIR.mkdir(parents=True, exist_ok=True)

urls = [
    ("08_swagger_api_docs.png", "http://127.0.0.1:8000/docs", 1280, 850),
    ("01_trang_chu.png", "http://127.0.0.1:5173/?tab=home", 1280, 850),
    ("02_kiem_tra_spam.png", "http://127.0.0.1:5173/?tab=check&auto=spam", 1280, 850),
    ("03_kiem_tra_ham.png", "http://127.0.0.1:5173/?tab=check&auto=ham", 1280, 850),
    ("04_admin_dashboard.png", "http://127.0.0.1:5173/?tab=dashboard", 1280, 900),
    ("05_bang_so_sanh_ai.png", "http://127.0.0.1:5173/?tab=dashboard&view=models", 1280, 1000),
    ("06_lich_su_quet.png", "http://127.0.0.1:5173/?tab=history", 1280, 850),
    ("07_trang_feedback.png", "http://127.0.0.1:5173/?tab=feedback", 1280, 850),
]

for filename, url, width, height in urls:
    out_path = OUT_DIR / filename
    print(f"[*] Capturing {filename} from {url}...")
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={width},{height}",
        "--virtual-time-budget=2500",
        f"--screenshot={str(out_path)}",
        url
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if out_path.exists():
        print(f"    -> Done: {out_path.stat().st_size} bytes")
    else:
        print(f"    -> FAILED to create {out_path}")

print("[*] All screenshots finished!")

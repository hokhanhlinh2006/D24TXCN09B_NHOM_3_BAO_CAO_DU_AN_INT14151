from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError

from app.config import APP_TITLE, APP_DESCRIPTION, APP_VERSION, ALLOWED_ORIGINS
from app.database import init_db
from app.services.ml_service import ml_service
from app.api.routes import router as api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Quản lý vòng đời ứng dụng: Khởi tạo DB và nạp mô hình khi khởi động."""
    print("[Startup] Khởi tạo cơ sở dữ liệu SQLite...")
    init_db()
    
    print("[Startup] Kiểm tra và nạp mô hình AI...")
    ml_service.load_model()
    if ml_service.is_ready():
        print(f"[Startup] Sẵn sàng phục vụ với mô hình: {ml_service.model_name}")
    else:
        print("[Startup] CẢNH BÁO: Chưa nạp được mô hình. Hãy chạy train_svm.py trước.")
    
    yield
    print("[Shutdown] Ứng dụng Backend dừng an toàn.")

# Khởi tạo FastAPI với tài liệu Swagger / OpenAPI đầy đủ
app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",      # Swagger UI
    redoc_url="/redoc",    # ReDoc
    openapi_url="/openapi.json"
)

# Cấu hình CORS để Frontend kết nối thông suốt
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Xử lý lỗi kiểm tra dữ liệu đầu vào (Validation Error 422) rõ ràng
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for err in exc.errors():
        field = " -> ".join(str(loc) for loc in err.get("loc", []))
        msg = err.get("msg", "Dữ liệu không hợp lệ")
        errors.append(f"Trường '{field}': {msg}")

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "Dữ liệu đầu vào không hợp lệ",
            "details": errors
        }
    )

# Xử lý lỗi máy chủ không mong muốn (500)
@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "Lỗi hệ thống nội bộ",
            "details": str(exc)
        }
    )

# Endpoint gốc giới thiệu API
@app.get("/", tags=["General"])
async def root():
    return {
        "project": APP_TITLE,
        "version": APP_VERSION,
        "status": "online",
        "documentation": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "predict": "POST /api/predict",
            "history": "GET /api/history",
            "dashboard": "GET /api/dashboard",
            "feedback": "POST /api/feedback",
            "health": "GET /api/health"
        }
    }

# Đăng ký các router nghiệp vụ
app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

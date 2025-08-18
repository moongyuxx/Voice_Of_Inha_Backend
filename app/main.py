from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .db import Base, engine
from .routers import call_logs, uploads, realtime

# (DB 모델은 4단계에서 추가 후 자동생성됩니다)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="VoiceGuard API")

# CORS: 프론트 로컬 개발 주소 허용
origins = [o.strip() for o in settings.allowed_origins.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 마운트
app.include_router(call_logs.router)
app.include_router(uploads.router)
app.include_router(realtime.router)

# 헬스체크
@app.get("/health")
def health():
    return {"ok": True}

from fastapi import FastAPI
from api.db import engine, Base
from api.models import disease, gene, mapping, meta, phenotype  # noqa: F401 — registers all ORM tables
from api.routers import predict

# FastAPI 생성 및 엔트리포인트 정의
app = FastAPI(
    title="RareDxAI API Backend",
    description="HPO 기반 희귀질환 후보 예측 및 유전자 우선순위화 연구용 API 엔진",
    version="1.0.0"
)

# 데이터베이스 테이블 자동 생성 (서버 시작 시 스키마 동기화)
Base.metadata.create_all(bind=engine)

# 라우터 등록
app.include_router(predict.router)

@app.get("/")
def root_check():
    return {"status": "healthy", "message": "🧬 RareDxAI API Server System is running successfully."}
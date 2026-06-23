from sqlalchemy import create_engine
from api.db import DATABASE_URL
from api.models.meta import Base

# 테이블 관계 매핑이 반영되도록 모델들을 순서대로 미리 임포트합니다.
import api.models.disease
import api.models.phenotype
import api.models.mapping
import api.models.gene

engine = create_engine(DATABASE_URL, echo=True)

def reset_database():
    """기존 테이블 구조를 모두 드롭하고 새로 마이그레이션하는 함수"""
    print("🔄 RareDxAI PostgreSQL 데이터베이스 마이그레이션을 시작합니다...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("✅ 모든 테이블 스케줄링 및 구조 재생성이 성공적으로 완료되었습니다.")

if __name__ == "__main__":
    reset_database()
# RareDxAI

HPO(Human Phenotype Ontology) 기반 희귀질환 후보 예측 및 유전자 우선순위화 연구용 플랫폼.

---

## 프로젝트 구조

```
funital_raredx_ai/
├── README.md
├── .gitignore
└── RareDX_AI/
    ├── api/
    │   ├── cruds/
    │   │   └── prediction.py       # DB 쿼리 로직
    │   ├── models/
    │   │   ├── disease.py          # 질환 ORM 모델
    │   │   ├── gene.py             # 유전자 ORM 모델
    │   │   ├── mapping.py          # 질환-유전자 매핑 ORM 모델
    │   │   ├── meta.py             # Base 메타데이터
    │   │   └── phenotype.py        # 표현형(HPO) ORM 모델
    │   ├── routers/
    │   │   └── predict.py          # /predict 엔드포인트
    │   ├── schemas/
    │   │   └── predict.py          # 요청/응답 Pydantic 스키마
    │   ├── db.py                   # DB 엔진 및 세션 설정
    │   ├── main.py                 # FastAPI 앱 진입점
    │   └── migrate_db.py           # DB 테이블 초기화 스크립트
    ├── ui/
    │   └── app.py                  # Streamlit 프론트엔드
    ├── .env                        # 환경변수 (gitignore됨)
    ├── .env.example                # 환경변수 템플릿
    ├── docker-compose.yml          # 전체 서비스 오케스트레이션
    ├── Dockerfile                  # API/UI 공통 이미지
    ├── pyproject.toml              # Poetry 의존성 정의
    └── requirements.txt            # pip 의존성 목록
```

---

## 실행 서비스

| 서비스   | URL                          | 설명                    |
|----------|------------------------------|-------------------------|
| API      | http://localhost:8000        | FastAPI 백엔드          |
| API Docs | http://localhost:8000/docs   | Swagger UI              |
| UI       | http://localhost:8501        | Streamlit 프론트엔드    |
| Adminer  | http://localhost:8080        | DB 웹 관리 도구         |

---

## 실행 방법

### 1. 저장소 클론

```bash
git clone https://github.com/Funital/funital_raredx_ai.git
cd funital_raredx_ai/RareDX_AI
```

### 2. 환경변수 설정

```bash
cp .env.example .env
```

`.env` 파일을 열어 값을 채웁니다.

```env
POSTGRES_USER=raredx_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=raredx_db
```

### 3. Docker로 전체 서비스 실행

```bash
docker-compose up --build
```

### 4. (선택) DB 테이블 초기화 / 재마이그레이션

테이블 구조를 드롭하고 새로 생성해야 할 경우 실행합니다.

```bash
docker-compose exec api poetry run python -m api.migrate_db
```

> API 서버는 기동 시 자동으로 테이블을 생성하므로, 최초 실행에는 위 명령이 필요하지 않습니다.

### 5. 서비스 종료

```bash
docker-compose down
```

DB 볼륨까지 함께 삭제하려면:

```bash
docker-compose down -v
```

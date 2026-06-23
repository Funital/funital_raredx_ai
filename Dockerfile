FROM python:3.11-slim

WORKDIR /app

# PostgreSQL 및 컴파일에 필요한 시스템 의존성 설치
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 1. pip로 poetry 설치
RUN pip install "poetry==1.6.1"

# 2. poetry의 정의 파일들을 명시적으로 복사
COPY pyproject.toml poetry.lock* ./

# 3. 가상환경 생성을 끄고 시스템 전역에 안정적으로 설치
RUN poetry config virtualenvs.create false
RUN poetry lock
RUN poetry install --no-root

# 전체 소스 코드 복사
COPY . .

# 4. 🚀 poetry run을 다시 명시하여 streamlit/uvicorn의 PATH 문제를 원천 차단합니다.
CMD ["poetry", "run", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
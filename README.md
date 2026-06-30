# RareDxAI

A research platform for rare disease candidate prediction and gene prioritization based on HPO (Human Phenotype Ontology).

---

## Project Structure

```
funital_raredx_ai/
├── README.md
├── .gitignore
└── RareDX_AI/
    ├── api/
    │   ├── cruds/
    │   │   └── prediction.py       # DB query logic
    │   ├── models/
    │   │   ├── disease.py          # Disease ORM model
    │   │   ├── gene.py             # Gene ORM model
    │   │   ├── mapping.py          # Disease-gene mapping ORM model
    │   │   ├── meta.py             # Base metadata
    │   │   └── phenotype.py        # Phenotype (HPO) ORM model
    │   ├── routers/
    │   │   └── predict.py          # /predict endpoint
    │   ├── schemas/
    │   │   └── predict.py          # Request/response Pydantic schemas
    │   ├── db.py                   # DB engine and session setup
    │   ├── main.py                 # FastAPI app entry point
    │   └── migrate_db.py           # DB table initialization script
    ├── ui/
    │   └── app.py                  # Streamlit frontend
    ├── .env                        # Environment variables (gitignored)
    ├── .env.example                # Environment variables template
    ├── docker-compose.yml          # Full service orchestration
    ├── Dockerfile                  # Shared image for API and UI
    ├── pyproject.toml              # Poetry dependency definitions
    └── requirements.txt            # pip dependency list
```

---

## Services

| Service  | URL                          | Description             |
|----------|------------------------------|-------------------------|
| API      | http://localhost:8000        | FastAPI backend         |
| API Docs | http://localhost:8000/docs   | Swagger UI              |
| UI       | http://localhost:8501        | Streamlit frontend      |
| Adminer  | http://localhost:8080        | Web-based DB admin tool |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Funital/funital_raredx_ai.git
cd funital_raredx_ai/RareDX_AI
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and fill in your values:

```env
POSTGRES_USER=raredx_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=raredx_db
```

### 3. Run all services with Docker

```bash
docker-compose up --build
```

### 4. (Optional) Reset / re-migrate DB tables

Run this if you need to drop and recreate the table schema:

```bash
docker-compose exec api poetry run python -m api.migrate_db
```

> The API server creates tables automatically on startup, so this is not required on first run.

### 5. Stop services

```bash
docker-compose down
```

To also remove the DB volume:

```bash
docker-compose down -v
```

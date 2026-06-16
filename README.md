# FastAPI + PostgreSQL Template

Run:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

uvicorn app.main:app --reload
```

Migrations
```
alembic init alembic
alembic revision --autogenerate
alembic upgrade head
```
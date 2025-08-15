FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
# deps del sistema que suelen necesitarse (psycopg/asyncpg no las requieren, pero Alembic y build tools sí)
RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*
# copiar solo lo mínimo primero para cachear pip si luego agregas requirements.txt
COPY api /app
RUN pip install --no-cache-dir \
    fastapi "uvicorn[standard]" "gunicorn" \
    "sqlalchemy[asyncio]" asyncpg alembic jinja2 pydantic-settings \
    python-multipart "passlib[bcrypt]" bcrypt==4.1.3 \
    httpx pytest itsdangerous
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000","--reload"]

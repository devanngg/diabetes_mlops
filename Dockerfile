FROM python:3.11-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

# Baked in at build time so /health can report which commit is being served
ARG GIT_SHA=dev
ENV APP_VERSION=$GIT_SHA

COPY requirements.txt .
RUN pip install --no-cache-dir --default-timeout=120 --retries=10 -r requirements.txt

COPY src/ ./src/
COPY model/ ./model/

EXPOSE 8000

CMD ["sh", "-c", "exec uvicorn src.app:app --host 0.0.0.0 --port ${PORT:-8000}"]

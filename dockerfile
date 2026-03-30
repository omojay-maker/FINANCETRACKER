FROM python:3.13-slim AS builder

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --upgrade pip \
    && pip install --prefix=/install --no-cache-dir -r requirements.txt


FROM python:3.13-slim AS runtime

WORKDIR /app

RUN groupadd -r financeapp && useradd -r -g financeapp financeapp

COPY --from=builder /install /usr/local

COPY api/        ./api/
COPY core/       ./core/
COPY database/   ./database/
COPY static/     ./static/
COPY templates/  ./templates/
COPY run.py      .
COPY main.py     .

RUN chown -R financeapp:financeapp /app

USER financeapp

EXPOSE 5000

ENV FLASK_ENV=production \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

CMD ["gunicorn", "api.app:app", \
     "--bind", "0.0.0.0:5000", \
     "--workers", "2", \
     "--threads", "2", \
     "--timeout", "60", \
     "--access-logfile", "-", \
     "--error-logfile", "-"]

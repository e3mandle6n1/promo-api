FROM python:3.11-slim AS builder

WORKDIR /app

COPY requirements.txt requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements.txt -r requirements-dev.txt

COPY app ./app
COPY tests ./tests
COPY data ./data
COPY pytest.ini ./

RUN pytest


FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --from=builder /app/app ./app
COPY --from=builder /app/data ./data

EXPOSE 30303
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "30303"]

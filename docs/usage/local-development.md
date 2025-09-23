# Local development

## Prerequisites

Docker Desktop, or Python 3.11+.

## Docker

```bash
git clone https://github.com/e3mandle6n1/lowest-price-api.git
cd lowest-price-api
docker compose up --build
```

Build runs pytest, then Uvicorn on 30303. `./data` is mounted read-only (fixtures included).

- API: `http://localhost:30303`
- Docs: `http://localhost:30303/docs`

## Local venv

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 30303
```

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest
```

CI runs the same split on every push/PR: unit (`test_price_service`) and API (`test_api_endpoints`).

[API](../api/prices.md)

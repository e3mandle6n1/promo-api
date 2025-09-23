# Promo API

[![tests](https://github.com/e3mandle6n1/promo-api/actions/workflows/tests.yml/badge.svg)](https://github.com/e3mandle6n1/promo-api/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=fff)](#)
[![FastAPI](https://img.shields.io/badge/FastAPI-009485.svg?logo=fastapi&logoColor=white)](#)
[![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=fff)](#)
[![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=fff)](#)

Compute the cheapest article price over the last 30 days from price CSVs.
Regular list and promos; run with Docker Compose; OpenAPI at `/docs` on port 30303.

No auth or rate limits. Fixture CSVs under `data/fixtures/` are synthetic so the
repo runs cold; drop your own dumps in `data/` locally (gitignored).

## Responsibilities

- Load fixture CSVs at startup (`data/fixtures/`)
- Lowest price in the 30 days ending on `on_date` (default: today)
- Single-article and all-articles endpoints
- Fail startup if either CSV is missing

## Architecture

```text
caller /docs
    |
    v
FastAPI  --lifespan-->  app.state.prices (PriceService)
    |
    +-- data/fixtures/verkoopprijzen.csv
    +-- data/fixtures/promoties.csv

app/      API + PriceService
data/     fixtures (tracked) + optional local dumps (ignored)
tests/
docs/
.github/  unit + API test workflows
```

- [Local development](docs/usage/local-development.md)
- [API](docs/api/prices.md)

## API

| Endpoint | Purpose |
|----------|---------|
| `GET /articles/{article_id}/lowest-price` | One article |
| `GET /articles/lowest-prices` | All articles with a price in the window |
| `GET /docs` | Swagger UI |

Optional query: `on_date=YYYY-MM-DD`.

## Configuration

Default paths (lifespan):

```bash
data/fixtures/verkoopprijzen.csv
data/fixtures/promoties.csv
```

Compose mounts `./data` read-only.

## Local Development

```bash
git clone https://github.com/e3mandle6n1/promo-api.git
cd promo-api
docker compose up --build
```

`http://localhost:30303` — docs at `/docs`. More: [local development](docs/usage/local-development.md).

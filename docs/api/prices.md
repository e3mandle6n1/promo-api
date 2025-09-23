# API

Base: `http://localhost:30303` — `/docs` for the interactive explorer.

Window: 30 days ending on `on_date` (default today).

Fixture article `1001` is useful for local curls.

## GET /articles/{article_id}/lowest-price

| Param | In | Default |
|-------|-----|---------|
| `article_id` | path | — |
| `on_date` | query | today (`YYYY-MM-DD`) |

```bash
curl "http://localhost:30303/articles/1001/lowest-price?on_date=2025-09-10"
```

`200`:

```json
{
  "article_id": 1001,
  "lowest_price": 19.99,
  "request_date": "2025-09-10"
}
```

`404` if nothing falls in the window.

## GET /articles/lowest-prices

| Param | In | Default |
|-------|-----|---------|
| `on_date` | query | today |

```bash
curl "http://localhost:30303/articles/lowest-prices?on_date=2025-09-10"
```

`200`:

```json
[
  {"article_id": 1001, "lowest_price": 19.99},
  {"article_id": 1002, "lowest_price": 50.0}
]
```

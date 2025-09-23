from datetime import date
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app.api.endpoints import get_price_service
from app.main import app

mock_prices = MagicMock()


def override_get_price_service():
    return mock_prices


@pytest.fixture
def client():
    app.dependency_overrides[get_price_service] = override_get_price_service
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture(autouse=True)
def reset_mock():
    mock_prices.reset_mock()


def test_get_single_article_success(client):
    mock_prices.get_lowest_price_for_article.return_value = 49.99
    response = client.get("/articles/123/lowest-price")
    assert response.status_code == 200
    body = response.json()
    assert body["article_id"] == 123
    assert body["lowest_price"] == 49.99
    assert body["request_date"] == str(date.today())
    mock_prices.get_lowest_price_for_article.assert_called_once_with(
        123, on_date=date.today()
    )


def test_get_single_article_not_found(client):
    mock_prices.get_lowest_price_for_article.return_value = None
    response = client.get("/articles/404/lowest-price")
    assert response.status_code == 404
    assert "No price for article 404" in response.json()["detail"]


def test_get_single_article_with_date_parameter(client):
    mock_prices.get_lowest_price_for_article.return_value = 99.99
    response = client.get("/articles/789/lowest-price?on_date=2025-01-15")
    assert response.status_code == 200
    assert response.json()["request_date"] == "2025-01-15"
    mock_prices.get_lowest_price_for_article.assert_called_once_with(
        789, on_date=date(2025, 1, 15)
    )


def test_get_all_articles_success(client):
    mock_prices.get_lowest_prices_for_all_articles.return_value = [
        {"article_id": 100, "lowest_price": 19.99},
        {"article_id": 200, "lowest_price": 50.00},
    ]
    response = client.get("/articles/lowest-prices")
    assert response.status_code == 200
    assert response.json() == [
        {"article_id": 100, "lowest_price": 19.99},
        {"article_id": 200, "lowest_price": 50.00},
    ]
    mock_prices.get_lowest_prices_for_all_articles.assert_called_once_with(
        on_date=date.today()
    )

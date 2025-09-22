from datetime import date
from io import StringIO

import pytest

from app.services.price_service import PriceService

REGULAR_CSV = """ArtikelNummer,IngangsDatumPrijs,EindDatumPrijs,Prijs
100,2025-08-01,2025-08-15,25.00
100,2025-08-16,2025-09-10,22.50
200,2025-08-01,null,50.00
300,2025-07-01,2025-07-30,15.00
"""

PROMO_CSV = """ArtikelNummer,StartDatumPromotie,EindDatumPromotie,VoorPrijs
100,2025-09-01,2025-09-05,19.99
200,2025-09-20,2025-09-30,45.00
"""


@pytest.fixture
def service() -> PriceService:
    return PriceService(
        regular_prices_path=StringIO(REGULAR_CSV),
        promo_prices_path=StringIO(PROMO_CSV),
    )


def test_lowest_price_is_from_promo(service):
    assert service.get_lowest_price_for_article(100, on_date=date(2025, 9, 10)) == 19.99


def test_lowest_price_is_from_regular(service):
    assert service.get_lowest_price_for_article(200, on_date=date(2025, 9, 10)) == 50.00


def test_lowest_price_with_active_promo(service):
    assert service.get_lowest_price_for_article(200, on_date=date(2025, 9, 25)) == 45.00


def test_article_with_no_price_in_window(service):
    assert service.get_lowest_price_for_article(300, on_date=date(2025, 9, 10)) is None


def test_non_existent_article(service):
    assert service.get_lowest_price_for_article(999, on_date=date(2025, 9, 10)) is None


def test_get_all_articles(service):
    results = service.get_lowest_prices_for_all_articles(on_date=date(2025, 9, 10))
    by_id = {row.article_id: row.lowest_price for row in results}
    assert by_id == {100: 19.99, 200: 50.00}


def test_load_missing_file_fails():
    with pytest.raises(RuntimeError, match="Data file not found"):
        PriceService(
            regular_prices_path="data/missing.csv",
            promo_prices_path="data/promoties.csv",
        )

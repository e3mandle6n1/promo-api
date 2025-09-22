from datetime import date
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, Request

from app.models.price import (
    AllArticlesLowestPriceResponse,
    ArticleLowestPriceResponse,
)
from app.services.price_service import PriceService

router = APIRouter()


def get_price_service(request: Request) -> PriceService:
    return request.app.state.prices


@router.get(
    "/articles/lowest-prices",
    response_model=List[AllArticlesLowestPriceResponse],
)
def get_all_article_prices(
    on_date: Optional[date] = Query(None),
    service: PriceService = Depends(get_price_service),
):
    return service.get_lowest_prices_for_all_articles(on_date=on_date or date.today())


@router.get(
    "/articles/{article_id}/lowest-price",
    response_model=ArticleLowestPriceResponse,
)
def get_single_article_price(
    article_id: int,
    on_date: Optional[date] = Query(None),
    service: PriceService = Depends(get_price_service),
):
    query_date = on_date or date.today()
    price = service.get_lowest_price_for_article(article_id, on_date=query_date)
    if price is None:
        raise HTTPException(
            status_code=404,
            detail=f"No price for article {article_id} in the 30 days before {query_date}",
        )
    return ArticleLowestPriceResponse(
        article_id=article_id,
        lowest_price=price,
        request_date=query_date,
    )

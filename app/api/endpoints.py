from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Request

from app.models.price import ArticleLowestPriceResponse
from app.services.price_service import PriceService

router = APIRouter()


def get_price_service(request: Request) -> PriceService:
    return request.app.state.prices


@router.get(
    "/articles/{article_id}/lowest-price",
    response_model=ArticleLowestPriceResponse,
)
def get_single_article_price(
    article_id: int,
    on_date: date,
    service: PriceService = Depends(get_price_service),
):
    price = service.get_lowest_price_for_article(article_id, on_date=on_date)
    if price is None:
        raise HTTPException(
            status_code=404,
            detail=f"No price for article {article_id} in the 30 days before {on_date}",
        )
    return ArticleLowestPriceResponse(
        article_id=article_id,
        lowest_price=price,
        request_date=on_date,
    )

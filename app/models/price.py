from datetime import date

from pydantic import BaseModel


class ArticleLowestPriceResponse(BaseModel):
    article_id: int
    lowest_price: float
    request_date: date


class AllArticlesLowestPriceResponse(BaseModel):
    article_id: int
    lowest_price: float

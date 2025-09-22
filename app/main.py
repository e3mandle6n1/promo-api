import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import endpoints
from app.services.price_service import PriceService

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.prices = PriceService(
        regular_prices_path="data/fixtures/verkoopprijzen.csv",
        promo_prices_path="data/fixtures/promoties.csv",
    )
    yield


app = FastAPI(
    title="Lowest Price API",
    description="30-day lowest article price from regular and promo CSVs.",
    version="1.0.0",
    lifespan=lifespan,
)
app.include_router(endpoints.router)

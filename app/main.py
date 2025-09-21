from fastapi import FastAPI

from app.api import endpoints

app = FastAPI(
    title="Lowest Price API",
    description="30-day lowest article price from regular and promo CSVs.",
    version="1.0.0",
)
app.include_router(endpoints.router)

import logging
from datetime import date, timedelta
from typing import IO, List, NamedTuple, Optional, Union

import pandas as pd

logger = logging.getLogger(__name__)

CsvSource = Union[str, IO[str]]
OPEN_ENDED = pd.Timestamp("2262-04-11")


class PriceResult(NamedTuple):
    article_id: int
    lowest_price: float


class PriceService:
    def __init__(self, regular_prices_path: CsvSource, promo_prices_path: CsvSource):
        try:
            self.regular_prices_df = pd.read_csv(regular_prices_path)
            self.promo_prices_df = pd.read_csv(promo_prices_path)
        except FileNotFoundError as exc:
            raise RuntimeError(f"Data file not found: {exc}") from exc

        self._preprocess_data()
        logger.info(
            "Loaded %s regular and %s promo rows",
            len(self.regular_prices_df),
            len(self.promo_prices_df),
        )

    def _preprocess_data(self) -> None:
        regular = self.regular_prices_df
        regular["IngangsDatumPrijs"] = pd.to_datetime(regular["IngangsDatumPrijs"])
        regular["EindDatumPrijs"] = pd.to_datetime(
            regular["EindDatumPrijs"], errors="coerce"
        ).fillna(OPEN_ENDED)
        regular["Prijs"] = pd.to_numeric(regular["Prijs"])

        promo = self.promo_prices_df
        promo["StartDatumPromotie"] = pd.to_datetime(promo["StartDatumPromotie"])
        promo["EindDatumPromotie"] = pd.to_datetime(promo["EindDatumPromotie"])
        promo["VoorPrijs"] = pd.to_numeric(promo["VoorPrijs"])

    def get_lowest_price_for_article(
        self, article_id: int, on_date: date
    ) -> Optional[float]:
        window_start = on_date - timedelta(days=30)
        regular = self.regular_prices_df
        promo = self.promo_prices_df

        regular_prices = regular.loc[
            (regular["ArtikelNummer"] == article_id)
            & (regular["IngangsDatumPrijs"].dt.date <= on_date)
            & (regular["EindDatumPrijs"].dt.date >= window_start),
            "Prijs",
        ]
        promo_prices = promo.loc[
            (promo["ArtikelNummer"] == article_id)
            & (promo["StartDatumPromotie"].dt.date <= on_date)
            & (promo["EindDatumPromotie"].dt.date >= window_start),
            "VoorPrijs",
        ]

        prices = pd.concat([regular_prices, promo_prices])
        if prices.empty:
            return None
        return round(float(prices.min()), 2)

    def get_lowest_prices_for_all_articles(self, on_date: date) -> List[PriceResult]:
        article_ids = pd.unique(
            pd.concat(
                [
                    self.regular_prices_df["ArtikelNummer"],
                    self.promo_prices_df["ArtikelNummer"],
                ]
            )
        )
        results = []
        for article_id in article_ids:
            lowest = self.get_lowest_price_for_article(int(article_id), on_date)
            if lowest is not None:
                results.append(
                    PriceResult(article_id=int(article_id), lowest_price=lowest)
                )
        return results

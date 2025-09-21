import logging
from typing import IO, Union

import pandas as pd

logger = logging.getLogger(__name__)

CsvSource = Union[str, IO[str]]
OPEN_ENDED = pd.Timestamp("2262-04-11")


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

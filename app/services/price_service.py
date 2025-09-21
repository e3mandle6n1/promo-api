import logging
from typing import IO, Union

import pandas as pd

logger = logging.getLogger(__name__)

CsvSource = Union[str, IO[str]]


class PriceService:
    def __init__(self, regular_prices_path: CsvSource, promo_prices_path: CsvSource):
        try:
            self.regular_prices_df = pd.read_csv(regular_prices_path)
            self.promo_prices_df = pd.read_csv(promo_prices_path)
        except FileNotFoundError as exc:
            raise RuntimeError(f"Data file not found: {exc}") from exc

        logger.info(
            "Loaded %s regular and %s promo rows",
            len(self.regular_prices_df),
            len(self.promo_prices_df),
        )

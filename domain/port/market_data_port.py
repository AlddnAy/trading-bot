from abc import ABC, abstractmethod
from typing import List
from domain.models.Candle import Candle

class MarketDataPort(ABC):

    @abstractmethod
    def get_recent_candles(
        self,
        symbol: str,
        interval: str, # 1m, 5m, 15m, 1h, 4h
        limit: int #kaç tane mum alcak
    ) -> List[Candle]:

        pass
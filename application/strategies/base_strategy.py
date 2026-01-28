from abc import ABC, abstractmethod
from typing import List

from domain.models.Candle import Candle
from domain.models.Signal import Signal

class BaseStrategy(ABC):
    
    @abstractmethod
    def generate_signal(
        self,
        symbol: str,
        candles: List[Candle]
    ) -> Signal:

        pass
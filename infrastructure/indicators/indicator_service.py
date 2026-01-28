from typing import List
from domain.models.Candle import Candle
from infrastructure.indicators.rsi import calculate_rsi
from infrastructure.indicators.macd import calculate_macd

class IndicatorService:

    def __init__(self, candles: List[Candle]):
        self.candles = candles

    def rsi(self, period: int = 14 ) -> float:
        return calculate_rsi(self.candles, period)

    def macd(self) -> float:
        return calculate_macd(self.candles)
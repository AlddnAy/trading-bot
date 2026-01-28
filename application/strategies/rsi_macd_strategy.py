from typing import List
import time

from domain.models.Candle import Candle
from domain.models.Signal import Signal
from domain.enums.SignalType import SignalType

from application.strategies.base_strategy import BaseStrategy
from infrastructure.indicators.indicator_service import IndicatorService

class RsiMacdStrategy(BaseStrategy):

    def generate_signal(
        self,
        symbol: str,
        candles: List[Candle]
    ) -> Signal:

        indicator_service = IndicatorService(candles)

        rsi = indicator_service.rsi()
        macd = indicator_service.macd()

        reasons = []

        if rsi < 30:
            reasons.append("RSI_OVERSOLD")

        if macd > 0:
            reasons.append("MACD_BULLISH")

        if rsi < 30 and macd > 0:
            confidence = 0.7  # RSI oversold ve MACD bullish olduğunda güven seviyesi
            return Signal(
                symbol=symbol,
                signal_type=SignalType.BUY,
                confidence=confidence,
                reason=reasons,
                timestamp=int(time.time() * 1000)  # milliseconds
            )
        
        # Koşul sağlanmazsa HOLD sinyali döndür
        return Signal(
            symbol=symbol,
            signal_type=SignalType.HOLD,
            confidence=0.0,
            reason=["No buy conditions met"],
            timestamp=int(time.time() * 1000)
        )
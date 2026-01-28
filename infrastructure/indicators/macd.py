from typing import List
import pandas as pd

from domain.models.Candle import Candle

def calculate_macd(
    candles: List[Candle],
    fast_period: int = 12,
    slow_period: int = 26,
    signal_period: int = 9
) -> float:

    closes = [c.close for c in candles]
    series = pd.Series(closes)

    ema_fast = series.ewm(span=fast_period, adjust=False).mean()
    ema_slow = series.ewm(span=slow_period, adjust=False).mean()

    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal_period, adjust=False).mean()

    histogram = macd_line - signal_line

    return float(histogram.iloc[-1])
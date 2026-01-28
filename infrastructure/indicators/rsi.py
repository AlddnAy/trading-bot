from typing import List
import pandas as pd

from domain.models.Candle import Candle

def calculate_rsi(
    candles: List[Candle],
    period: int = 14
) -> float:

    closes = [c.close for c in candles]

    series = pd.Series(closes)

    delta = series.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return float(rsi.iloc[-1])
from dataclasses import dataclass

@dataclass(frozen=True)
class Candle:
    symbol: str  # BTC/USDT, ETH/USDT 
    interval: str  #15m, 1h, 4h
    timestamp: int #başlangı. zamanı ms cinsinden 
    open: float
    high: float
    low: float
    close: float
    volume: float # hacim 


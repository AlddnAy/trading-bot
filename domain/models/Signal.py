from dataclasses import dataclass
from typing import List,Optional
from domain.enums.SignalType import SignalType


@dataclass(frozen=True)
class Signal:
    symbol: str # hangi piyasa için signal: USD/EUR vs.
    signal_type: SignalType # BUY,SELL,HOLD
    confidence: float

    entry_price: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None

    reason: Optional[List[str]] = None  # neden üretildi, loglama ve back test için 
    timestamp: Optional[int] = None #loglama ve back test için 





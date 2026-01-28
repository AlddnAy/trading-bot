from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models.Candle import Candle

class CandleRepositoryPort(ABC):

    @abstractmethod
    def save_candles(self, candles: List[Candle]) -> None:
        pass

    @abstractmethod
    def find_by_symbol_and_interval(
        self,
        symbol: str,
        interval: str,
        limit: Optional[int] = None
    ) -> List[Candle]:
        """
        Belirli bir symbol ve interval için son mumları getir
        En eski tarihten en yeniye sıralı döner
        """
        pass

    @abstractmethod
    def find_latest(
        self,
        symbol: str,
        interval: str
    ) -> Optional[Candle]:
        """Belirli bir symbol ve interval için en son mumu getir"""
        pass

    @abstractmethod
    def exists(
        self,
        symbol: str,
        interval: str,
        timestamp: int
    ) -> bool:
        """
        Belirli bir timestamp için veri var mı kontrol et
        """
        pass
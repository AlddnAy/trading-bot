import time
from typing import List

from domain.models.Candle import Candle
from domain.port.candle_repository_port import CandleRepositoryPort
from domain.port.market_data_port import MarketDataPort

class CandleSyncService:

    def __init__(
        self,
        market_data: MarketDataPort,
        candle_repository: CandleRepositoryPort,
        default_limit: int = 1000,  # Binance tek seferde max 1000 mum döndürür
    ):
        self.market_data = market_data
        self.candle_repository = candle_repository
        self.default_limit = default_limit

    def bootstrap_historical_data(
        self,
        symbol: str,
        interval: str,
        days_back: int = 30,
    ) -> int:
        """
        İlk kurulum: Son X günün mumlarını çekip kaydet.
        days_back: Kaç gün geriye gidilecek (varsayılan 30).
        Dönen değer: Kaydedilen toplam mum sayısı.
        """
        # Şu anki zamanı milisaniye cinsinden al; 1 saniye = 1000 ms
        now_ms = int(time.time() * 1000)
        # Kaç ms geriye gidilecek (gün * 24 saat * 60 dk * 60 sn * 1000 ms)
        window_ms = days_back * 24 * 60 * 60 * 1000
        since_ms = now_ms - window_ms

        total_saved = 0
        current_since = since_ms

        while True:
            candles = self.market_data.get_recent_candles(
                symbol=symbol,
                interval=interval,
                limit=self.default_limit,
                since=current_since,
            )

            if not candles:
                break

            self.candle_repository.save_candles(candles)
            total_saved += len(candles)

            # bir sonraki sayfa: en son çekilen mumun timestamp'inden sonrası
            last_ts = candles[-1].timestamp
            if last_ts >= now_ms:
                # Bugüne kadar geldik, çık
                break
            # Bir sonraki mumun başlangıç zamanı (tekrar aynı mumu çekmemek için)
            current_since = last_ts + 1            

        return total_saved

    def sync_missing_candles(self, symbol: str, interval: str) -> int:
        """
        Eksik mumları doldur: Veritabanındaki en son mumdan bugüne kadar
        eksik olanları çekip kaydet.
        Dönen değer: Bu çağrıda eklenen mum sayısı.
        """
        latest = self.candle_repository.find_latest(symbol, interval)
        if latest is None:
            # Hiç kayıt yoksa bootstrap gibi son 1 gün yeter (veya 0 döndürüp bootstrap çağrılabilir)
            return 0

        now_ms = int(time.time() * 1000)
        # En son mumun bittiği zaman (timestamp zaten o mumun açılış anı)
        # Interval'a göre bir sonraki mumun başlangıcından itibaren çekmeliyiz
        since_ms = latest.timestamp + 1

        if since_ms >= now_ms:
            return 0

        total_saved = 0
        current_since = since_ms

        while True:
            candles = self.market_data.get_recent_candles(
                symbol=symbol,
                interval=interval,
                limit=self.default_limit,
                since=current_since,
            )
            if not candles:
                break

            self.candle_repository.save_candles(candles)
            total_saved += len(candles)

            last_ts = candles[-1].timestamp
            if last_ts >= now_ms:
                break
            current_since = last_ts + 1

        return total_saved
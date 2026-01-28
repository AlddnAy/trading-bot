import ccxt
from typing import List , Optional

from domain.port.market_data_port import MarketDataPort
from domain.models.Candle import Candle

class BinanceMarketDataPort(MarketDataPort):

    def __init__(self):
        self.client = ccxt.binance({
            "enableRateLimit": True,
        })

    def get_recent_candles(
        self,
        symbol: str,
        interval: str,
        limit: int,
        since: Optional[int] = None,  # Unix timestamp (milisaniye)
    ) -> List[Candle]:

        params = {
            "symbol": symbol,
            "timeframe": interval,
            "limit": limit
        }

        # Eğer since parametresi verilmişse, ccxt'ye geçir
        if since is not None:
            params["since"] = since

        raw_candles = self.client.fetch_ohlcv(
            **params
        )

        candles: List[Candle] = []

        for candle in raw_candles:
            candles.append(
                Candle(
                    symbol=symbol,      
                    interval=interval,  
                    timestamp = candle[0],
                    open = candle[1],
                    high = candle[2],
                    low = candle[3],
                    close = candle[4],
                    volume = candle[5]
                )
            )
        
        return candles
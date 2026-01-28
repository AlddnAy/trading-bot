from typing import List

class DataCollectionConfig:
    def __init__(self):
        # Hangi symbol'ler çekilecek (BTC/USDT, ETH/USDT vs.)
        self.symbols: List[str] = [
            "BTC/USDT",
            "ETH/USDT",

        ]
        
        # zaman dilimi 
        self.interval: str = "1h"
        
        # kaç tane mum çekilecek
        self.limit: int = 100
        
        # Ççekme sıklığı 
        # ileride scheduler eklenecek
        self.fetch_interval_minutes: int = 60
    
    def get_symbols(self) -> List[str]:
        """Çekilecek symbol listesini döndür"""
        return self.symbols
    
    def get_interval(self) -> str:
        """Zaman dilimini döndür"""
        return self.interval
    
    def get_limit(self) -> int:
        """Kaç tane mum çekileceğini döndür"""
        return self.limit
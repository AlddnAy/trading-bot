"""
Binance'den gerçek zamanlı veri çekme test scripti
"""
from datetime import datetime
from infrastructure.market_data.biance_market_data import BinanceMarketDataPort

def main():
    # Binance market data port'unu oluştur
    market_data = BinanceMarketDataPort()
    
    # Test parametreleri
    symbol = "BTC/USDT"  # Bitcoin/USDT çifti
    interval = "1h"      # 1 saatlik mumlar
    limit = 10           # Son 10 mum
    
    print(f"Binance'den veri çekiliyor...")
    print(f"Symbol: {symbol}")
    print(f"Interval: {interval}")
    print(f"Limit: {limit} mum\n")
    
    try:
        # Veri çek
        candles = market_data.get_recent_candles(
            symbol=symbol,
            interval=interval,
            limit=limit
        )
        
        print(f"✅ Başarıyla {len(candles)} adet mum verisi çekildi!\n")
        print("=" * 80)
        
        # Verileri göster
        for i, candle in enumerate(candles, 1):
            timestamp_str = datetime.fromtimestamp(candle.timestamp / 1000).strftime('%Y-%m-%d %H:%M:%S')
            print(f"\nMum #{i} - {timestamp_str}")
            print(f"  Open:   ${candle.open:,.2f}")
            print(f"  High:   ${candle.high:,.2f}")
            print(f"  Low:    ${candle.low:,.2f}")
            print(f"  Close:  ${candle.close:,.2f}")
            print(f"  Volume: {candle.volume:,.2f}")
        
        print("\n" + "=" * 80)
        print(f"\nSon mum fiyatı: ${candles[-1].close:,.2f}")
        
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        print("\nKontrol edilecekler:")
        print("1. İnternet bağlantınız var mı?")
        print("2. 'ccxt' kütüphanesi kurulu mu? (pip install ccxt)")
        print("3. Binance API erişilebilir mi?")

if __name__ == "__main__":
    main()

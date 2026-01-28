from typing import List, Optional

from domain.models.Candle import Candle
from domain.port.candle_repository_port import CandleRepositoryPort
from config.database import db_pool


class PgCandleRepository(CandleRepositoryPort):
    """
    CandleRepositoryPort'un PostgreSQL implementasyonu.
    Tablo adı: candles
    Kolonlar: symbol, "interval", timestamp, open, high, low, close, volume
    (PostgreSQL'de interval reserved word olduğu için çift tırnak kullanılır)
    """

    def save_candles(self, candles: List[Candle]) -> None:
        if not candles:
            return
        conn = db_pool.get_connection()
        try:
            with conn.cursor() as cur:
                for c in candles:
                    cur.execute(
                        """
                        INSERT INTO candles (symbol, "interval", timestamp, open, high, low, close, volume)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (symbol, "interval", timestamp) DO NOTHING
                        """,
                        (c.symbol, c.interval, c.timestamp, c.open, c.high, c.low, c.close, c.volume),
                    )
            conn.commit()
        finally:
            db_pool.return_connection(conn)

    def find_by_symbol_and_interval(
        self,
        symbol: str,
        interval: str,
        limit: Optional[int] = None,
    ) -> List[Candle]:
        conn = db_pool.get_connection()
        try:
            with conn.cursor() as cur:
                sql = """
                    SELECT symbol, "interval", timestamp, open, high, low, close, volume
                    FROM candles
                    WHERE symbol = %s AND "interval" = %s
                    ORDER BY timestamp ASC
                """
                params: tuple = (symbol, interval)
                if limit is not None:
                    sql += " LIMIT %s"
                    params = (symbol, interval, limit)
                cur.execute(sql, params)
                rows = cur.fetchall()
            return [
                Candle(
                    symbol=r[0],
                    interval=r[1],
                    timestamp=r[2],
                    open=float(r[3]),
                    high=float(r[4]),
                    low=float(r[5]),
                    close=float(r[6]),
                    volume=float(r[7]),
                )
                for r in rows
            ]
        finally:
            db_pool.return_connection(conn)

    def find_latest(self, symbol: str, interval: str) -> Optional[Candle]:
        conn = db_pool.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT symbol, "interval", timestamp, open, high, low, close, volume
                    FROM candles
                    WHERE symbol = %s AND "interval" = %s
                    ORDER BY timestamp DESC
                    LIMIT 1
                    """,
                    (symbol, interval),
                )
                r = cur.fetchone()
            if r is None:
                return None
            return Candle(
                symbol=r[0],
                interval=r[1],
                timestamp=r[2],
                open=float(r[3]),
                high=float(r[4]),
                low=float(r[5]),
                close=float(r[6]),
                volume=float(r[7]),
            )
        finally:
            db_pool.return_connection(conn)

    def exists(self, symbol: str, interval: str, timestamp: int) -> bool:
        conn = db_pool.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT 1 FROM candles
                    WHERE symbol = %s AND "interval" = %s AND timestamp = %s
                    LIMIT 1
                    """,
                    (symbol, interval, timestamp),
                )
                return cur.fetchone() is not None
        finally:
            db_pool.return_connection(conn)

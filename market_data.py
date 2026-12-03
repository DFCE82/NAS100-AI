
"""
market_data.py

Zentrale Marktdatenversorgung für NAS100-AI.

Datenquelle:
    Capital.com API

Referenzinstrument:
    US100 - US Tech 100

Funktionen:
    - API-Authentifizierung
    - Wiederverwendung einer Session
    - Automatische Session-Erneuerung
    - Abruf historischer OHLC-Daten
    - Bid/Ask-Verarbeitung
    - Berechnung des Mid-Preises

Keine:
    - Order-Funktionen
    - Handelsfunktionen
    - MACD-Berechnung
    - EMA-Berechnung
"""

import os
import time
import logging

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

import pandas as pd
import requests

from dotenv import load_dotenv


# ============================================================
# Konfiguration
# ============================================================

load_dotenv()

BASE_URL = "https://api-capital.backend-capital.com"

API_KEY = os.getenv("CAPITAL_API_KEY")
API_PASSWORD = os.getenv("CAPITAL_API_PASSWORD")
IDENTIFIER = os.getenv("CAPITAL_IDENTIFIER")

DEFAULT_EPIC = "US100"

REQUEST_TIMEOUT = 20

MAX_RETRIES = 3

# Capital.com erlaubt maximal eine Session-Erstellung
# pro Sekunde und API-Key.
SESSION_RETRY_DELAY = 2

# Session nach spätestens 9 Minuten vorsorglich erneuern.
# Die API-Session ist 10 Minuten nach letzter Aktivität gültig.
SESSION_MAX_AGE = 9 * 60


# ============================================================
# Logging
# ============================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


# ============================================================
# Datenmodell
# ============================================================

@dataclass
class MarketDataConfig:

    epic: str = DEFAULT_EPIC

    resolution: str = "DAY"

    max_candles: int = 300


# ============================================================
# Capital.com API Client
# ============================================================

class CapitalComClient:
    """
    Zentraler Read-Only-Client.

    Eine Instanz kann für mehrere Datenabrufe
    und Timeframes verwendet werden.

    Es werden ausschließlich GET- und
    Session-Authentifizierungsrequests ausgeführt.
    """

    def __init__(
        self,
        api_key: str = API_KEY,
        identifier: str = IDENTIFIER,
        password: str = API_PASSWORD,
    ):

        self.api_key = api_key
        self.identifier = identifier
        self.password = password

        self.cst: Optional[str] = None

        self.security_token: Optional[str] = None

        self.session_created_at: Optional[float] = None

        self.last_activity: Optional[float] = None

        self.http = requests.Session()

        self.http.headers.update({
            "X-CAP-API-KEY": self.api_key,
            "Content-Type": "application/json",
        })

    # --------------------------------------------------------
    # Authentifizierung
    # --------------------------------------------------------

    def authenticate(self, force: bool = False) -> None:

        if not all([
            self.api_key,
            self.identifier,
            self.password,
        ]):
            raise RuntimeError(
                "Capital.com Zugangsdaten fehlen. "
                "Bitte .env prüfen."
            )

        if self.is_authenticated() and not force:
            return

        payload = {
            "identifier": self.identifier,
            "password": self.password,
            "encryptedPassword": False,
        }

        for attempt in range(1, MAX_RETRIES + 1):

            try:

                logger.info(
                    "Capital.com Session wird erstellt "
                    "(Versuch %s/%s)",
                    attempt,
                    MAX_RETRIES,
                )

                response = self.http.post(
                    f"{BASE_URL}/api/v1/session",
                    json=payload,
                    timeout=REQUEST_TIMEOUT,
                )

                if response.status_code == 429:

                    if attempt == MAX_RETRIES:
                        response.raise_for_status()

                    logger.warning(
                        "HTTP 429: Session-Limit erreicht. "
                        "Warte %s Sekunden.",
                        SESSION_RETRY_DELAY,
                    )

                    time.sleep(SESSION_RETRY_DELAY)
                    continue

                response.raise_for_status()

                self.cst = response.headers.get("CST")

                self.security_token = response.headers.get(
                    "X-SECURITY-TOKEN"
                )

                if not self.cst or not self.security_token:

                    raise RuntimeError(
                        "Session-Tokens fehlen in der API-Antwort."
                    )

                self.session_created_at = time.monotonic()

                self.last_activity = time.monotonic()

                logger.info(
                    "Capital.com Session erfolgreich erstellt."
                )

                return

            except requests.RequestException:

                if attempt == MAX_RETRIES:
                    raise

                logger.warning(
                    "Verbindungsfehler. Neuer Versuch in 2 Sekunden."
                )

                time.sleep(2)

        raise RuntimeError(
            "Capital.com Authentifizierung fehlgeschlagen."
        )

    # --------------------------------------------------------
    # Session-Status
    # --------------------------------------------------------

    def is_authenticated(self) -> bool:

        if not self.cst or not self.security_token:
            return False

        if self.last_activity is None:
            return False

        inactive_time = (
            time.monotonic() - self.last_activity
        )

        return inactive_time < SESSION_MAX_AGE

    # --------------------------------------------------------
    # Session sicherstellen
    # --------------------------------------------------------

    def ensure_session(self) -> None:

        if not self.is_authenticated():
            logger.info(
                "Keine gültige Session vorhanden. "
                "Authentifizierung erforderlich."
            )

            self.authenticate(force=True)

    # --------------------------------------------------------
    # API Header
    # --------------------------------------------------------

    def _headers(self) -> dict:

        self.ensure_session()

        return {
            "CST": self.cst,
            "X-SECURITY-TOKEN": self.security_token,
        }

    # --------------------------------------------------------
    # API GET Request
    # --------------------------------------------------------

    def _get(
        self,
        endpoint: str,
        params: Optional[dict] = None,
    ) -> dict:

        self.ensure_session()

        url = f"{BASE_URL}/api/v1/{endpoint}"

        for attempt in range(1, MAX_RETRIES + 1):

            response = self.http.get(
                url,
                headers=self._headers(),
                params=params,
                timeout=REQUEST_TIMEOUT,
            )

            self.last_activity = time.monotonic()

            # Session abgelaufen oder ungültig.
            if response.status_code in (401, 403):

                if attempt == MAX_RETRIES:
                    response.raise_for_status()

                logger.warning(
                    "Session ungültig. Erstelle neue Session."
                )

                self.authenticate(force=True)
                continue

            # Zu viele Anfragen.
            if response.status_code == 429:

                if attempt == MAX_RETRIES:
                    response.raise_for_status()

                delay = 2 * attempt

                logger.warning(
                    "HTTP 429. Warte %s Sekunden.",
                    delay,
                )

                time.sleep(delay)
                continue

            response.raise_for_status()

            return response.json()

        raise RuntimeError(
            f"API-Anfrage fehlgeschlagen: {endpoint}"
        )

    # --------------------------------------------------------
    # Kerzendaten abrufen
    # --------------------------------------------------------

    def get_candles(
        self,
        config: MarketDataConfig,
    ) -> pd.DataFrame:

        logger.info(
            "Rufe %s-Kerzen für %s ab.",
            config.resolution,
            config.epic,
        )

        data = self._get(
            endpoint=f"prices/{config.epic}",
            params={
                "resolution": config.resolution,
                "max": config.max_candles,
            },
        )

        candles = data.get("prices", [])

        if not candles:

            raise RuntimeError(
                f"Keine Kerzendaten erhalten: {config.epic}"
            )

        df = self._convert_candles(candles)

        logger.info(
            "%s Kerzen erfolgreich geladen.",
            len(df),
        )

        return df

    # --------------------------------------------------------
    # Kerzen konvertieren
    # --------------------------------------------------------

    @staticmethod
    def _convert_candles(
        candles: list,
    ) -> pd.DataFrame:

        rows = []

        for candle in candles:

            def mid_price(price_type, field):

                bid = candle[price_type][field]["bid"]
                ask = candle[price_type][field]["ask"]

                return (bid + ask) / 2

            rows.append({

                "timestamp": candle["snapshotTimeUTC"],

                "open": mid_price("openPrice", "dummy")
                if False else (
                    candle["openPrice"]["bid"]
                    + candle["openPrice"]["ask"]
                ) / 2,

                "high": (
                    candle["highPrice"]["bid"]
                    + candle["highPrice"]["ask"]
                ) / 2,

                "low": (
                    candle["lowPrice"]["bid"]
                    + candle["lowPrice"]["ask"]
                ) / 2,

                "close": (
                    candle["closePrice"]["bid"]
                    + candle["closePrice"]["ask"]
                ) / 2,

                "bid_close": candle["closePrice"]["bid"],

                "ask_close": candle["closePrice"]["ask"],

            })

        df = pd.DataFrame(rows)

        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            utc=True,
        )

        df = (
            df
            .drop_duplicates(subset="timestamp")
            .sort_values("timestamp")
            .reset_index(drop=True)
        )

        return df

    # --------------------------------------------------------
    # Session schließen
    # --------------------------------------------------------

    def close(self) -> None:

        self.http.close()

        self.cst = None
        self.security_token = None

        logger.info("HTTP-Verbindung geschlossen.")


# ============================================================
# Timeframe Mapping
# ============================================================

RESOLUTION_MAP = {

    "1D": "DAY",

    "4H": "HOUR_4",

    "1H": "HOUR",

}


# ============================================================
# Öffentliche Funktion
# ============================================================

def get_market_data(
    timeframe: str,
    epic: str = DEFAULT_EPIC,
    max_candles: int = 300,
    client: Optional[CapitalComClient] = None,
) -> pd.DataFrame:
    """
    Ruft Marktdaten ab.

    Beispiele:

        df = get_market_data("1D")

        df = get_market_data("4H")

    Optional kann ein bereits authentifizierter
    CapitalComClient übergeben werden.
    """

    if timeframe not in RESOLUTION_MAP:

        raise ValueError(
            f"Unbekannter Timeframe: {timeframe}. "
            f"Erlaubt: {list(RESOLUTION_MAP.keys())}"
        )

    own_client = client is None

    if own_client:
        client = CapitalComClient()

    config = MarketDataConfig(

        epic=epic,

        resolution=RESOLUTION_MAP[timeframe],

        max_candles=max_candles,

    )

    try:

        return client.get_candles(config)

    finally:

        if own_client:
            client.close()


# ============================================================
# Direkter Test
# ============================================================

if __name__ == "__main__":

    print("\nNAS100 Market Data")
    print("Quelle: Capital.com")
    print("Instrument: US100")

    client = CapitalComClient()

    try:

        # Nur eine Authentifizierung für beide Timeframes.
        client.authenticate()

        for timeframe in ["1D", "4H"]:

            print(f"\n===== {timeframe} =====")

            df = get_market_data(
                timeframe=timeframe,
                epic="US100",
                max_candles=300,
                client=client,
            )

            print(
                df.tail(10).to_string(index=False)
            )

            print(
                f"\nAnzahl Kerzen: {len(df)}"
            )

    finally:

        client.close()

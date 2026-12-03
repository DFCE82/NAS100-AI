"""python

technical_indicators.py

Berechnet technische Indikatoren für das NAS100-AI-Projekt.

Aktuell:
    - EMA 200
    - MACD 12/26/9
    - MACD-Signal
    - MACD-Histogramm
    - MACD-Zustand / Kreuzungen

Die Datei ist unabhängig von der Datenquelle.
Sie erwartet ein pandas.DataFrame mit einer 'close'-Spalte.

Keine:
    - API-Aufrufe
    - Order-/Trading-Funktionen
    - Marktinterpretation
"""


import pandas as pd


# ============================================================
# Konfiguration
# ============================================================

DEFAULT_MACD_FAST = 12
DEFAULT_MACD_SLOW = 26
DEFAULT_MACD_SIGNAL = 9

DEFAULT_EMA_PERIOD = 200


# ============================================================
# EMA
# ============================================================

def calculate_ema(
    df: pd.DataFrame,
    period: int = DEFAULT_EMA_PERIOD,
    price_column: str = "close",
) -> pd.DataFrame:
    """
    Berechnet einen Exponential Moving Average.

    Neue Spalte:
        EMA_{period}

    Beispiel:
        EMA_200
    """

    result = df.copy()

    column_name = f"EMA_{period}"

    result[column_name] = (
        result[price_column]
        .ewm(
            span=period,
            adjust=False,
        )
        .mean()
    )

    return result


# ============================================================
# MACD
# ============================================================

def calculate_macd(
    df: pd.DataFrame,
    fast: int = DEFAULT_MACD_FAST,
    slow: int = DEFAULT_MACD_SLOW,
    signal: int = DEFAULT_MACD_SIGNAL,
    price_column: str = "close",
) -> pd.DataFrame:
    """
    Berechnet den klassischen MACD.

    Standard:
        Fast EMA   = 12
        Slow EMA   = 26
        Signal EMA = 9

    Neue Spalten:

        MACD
        MACD_Signal
        MACD_Histogram

    Definition:

        MACD = EMA(12) - EMA(26)

        Signal = EMA(9) des MACD

        Histogram =
            MACD - Signal
    """

    result = df.copy()

    fast_ema = (
        result[price_column]
        .ewm(
            span=fast,
            adjust=False,
        )
        .mean()
    )

    slow_ema = (
        result[price_column]
        .ewm(
            span=slow,
            adjust=False,
        )
        .mean()
    )

    result["MACD"] = fast_ema - slow_ema

    result["MACD_Signal"] = (
        result["MACD"]
        .ewm(
            span=signal,
            adjust=False,
        )
        .mean()
    )

    result["MACD_Histogram"] = (
        result["MACD"]
        - result["MACD_Signal"]
    )

    return result


# ============================================================
# MACD-Zustand
# ============================================================

def add_macd_state(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Fügt zusätzliche Informationen über den MACD-Zustand hinzu.

    Erkannt werden:

        MACD über / unter Null
        MACD über / unter Signal
        Histogramm positiv / negativ
        Histogramm steigend / fallend
        Bullish / Bearish Cross
    """

    result = df.copy()

    # --------------------------------------------------------
    # Position zur Nulllinie
    # --------------------------------------------------------

    result["MACD_Above_Zero"] = (
        result["MACD"] > 0
    )

    result["MACD_Below_Zero"] = (
        result["MACD"] < 0
    )

    # --------------------------------------------------------
    # MACD vs. Signal
    # --------------------------------------------------------

    result["MACD_Above_Signal"] = (
        result["MACD"] > result["MACD_Signal"]
    )

    result["MACD_Below_Signal"] = (
        result["MACD"] < result["MACD_Signal"]
    )

    # --------------------------------------------------------
    # Histogramm
    # --------------------------------------------------------

    result["Histogram_Positive"] = (
        result["MACD_Histogram"] > 0
    )

    result["Histogram_Negative"] = (
        result["MACD_Histogram"] < 0
    )

    # --------------------------------------------------------
    # Histogramm Richtung
    # --------------------------------------------------------

    histogram_change = (
        result["MACD_Histogram"]
        .diff()
    )

    result["Histogram_Rising"] = (
        histogram_change > 0
    )

    result["Histogram_Falling"] = (
        histogram_change < 0
    )

    # --------------------------------------------------------
    # Kreuzungen
    # --------------------------------------------------------

    previous_macd = result["MACD"].shift(1)
    previous_signal = result["MACD_Signal"].shift(1)

    result["MACD_Bullish_Cross"] = (
        (previous_macd <= previous_signal)
        & (
            result["MACD"]
            > result["MACD_Signal"]
        )
    )

    result["MACD_Bearish_Cross"] = (
        (previous_macd >= previous_signal)
        & (
            result["MACD"]
            < result["MACD_Signal"]
        )
    )

    return result


# ============================================================
# Komplette Indikatorberechnung
# ============================================================

def calculate_indicators(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Berechnet alle aktuell benötigten Indikatoren.

    Enthalten:

        EMA200
        MACD 12/26/9
        MACD Signal
        MACD Histogramm
        MACD-Zustand
        MACD-Kreuzungen
    """

    result = calculate_ema(
        df,
        period=200,
    )

    result = calculate_macd(
        result,
        fast=12,
        slow=26,
        signal=9,
    )

    result = add_macd_state(
        result,
    )

    return result


# ============================================================
# Direkter Test
# ============================================================


if __name__ == "__main__":

    from market_data import (
        CapitalComClient,
        get_market_data,
    )

    print("========================================")
    print("NAS100 Technical Indicators")
    print("MACD 12/26/9 + EMA200")
    print("========================================")

    client = CapitalComClient()

    try:

        client.authenticate()

        for timeframe in ["1D", "4H"]:

            print(f"\n===== {timeframe} =====")

            df = get_market_data(
                timeframe=timeframe,
                epic="US100",
                max_candles=300,
                client=client,
            )

            result = calculate_indicators(df)

            columns = [
                "timestamp",
                "close",
                "EMA_200",
                "MACD",
                "MACD_Signal",
                "MACD_Histogram",
                "MACD_Above_Zero",
                "MACD_Above_Signal",
                "MACD_Bullish_Cross",
                "MACD_Bearish_Cross",
            ]

            print(
                result[columns]
                .tail(10)
                .to_string(index=False)
            )

    finally:

        client.close()

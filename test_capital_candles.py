import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CAPITAL_API_KEY")
API_PASSWORD = os.getenv("CAPITAL_API_PASSWORD")
IDENTIFIER = os.getenv("CAPITAL_IDENTIFIER")

BASE_URL = "https://api-capital.backend-capital.com"
EPIC = "US100"


def create_session():
    response = requests.post(
        f"{BASE_URL}/api/v1/session",
        headers={
            "X-CAP-API-KEY": API_KEY,
            "Content-Type": "application/json",
        },
        json={
            "identifier": IDENTIFIER,
            "password": API_PASSWORD,
            "encryptedPassword": False,
        },
        timeout=20,
    )

    response.raise_for_status()

    return (
        response.headers["CST"],
        response.headers["X-SECURITY-TOKEN"],
    )


def get_candles(cst, security_token, resolution):
    response = requests.get(
        f"{BASE_URL}/api/v1/prices/{EPIC}",
        headers={
            "CST": cst,
            "X-SECURITY-TOKEN": security_token,
        },
        params={
            "resolution": resolution,
            "max": 10,
        },
        timeout=20,
    )

    response.raise_for_status()

    return response.json()


def print_candles(data, resolution):
    print(f"\n===== {resolution} =====")

    for candle in data.get("prices", []):
        timestamp = candle.get("snapshotTimeUTC")

        bid = candle.get("closePrice", {}).get("bid")
        ask = candle.get("closePrice", {}).get("ask")

        print(
            f"{timestamp} | "
            f"Close Bid: {bid} | "
            f"Close Ask: {ask}"
        )


def main():
    cst, security_token = create_session()

    print("Capital.com API: Verbindung erfolgreich")
    print(f"Instrument: {EPIC}")

    for resolution in ["DAY", "HOUR_4"]:
        data = get_candles(
            cst,
            security_token,
            resolution
        )

        print_candles(data, resolution)


if __name__ == "__main__":
    main()
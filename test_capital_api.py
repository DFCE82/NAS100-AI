
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CAPITAL_API_KEY")
API_PASSWORD = os.getenv("CAPITAL_API_PASSWORD")
IDENTIFIER = os.getenv("CAPITAL_IDENTIFIER")

BASE_URL = "https://api-capital.backend-capital.com"

if not all([API_KEY, API_PASSWORD, IDENTIFIER]):
    raise RuntimeError("Capital.com Zugangsdaten fehlen in der .env-Datei")

# 1. Sitzung starten
response = requests.post(
    f"{BASE_URL}/api/v1/session",
    headers={
        "X-CAP-API-KEY": API_KEY,
        "Content-Type": "application/json"
    },
    json={
        "identifier": IDENTIFIER,
        "password": API_PASSWORD,
        "encryptedPassword": False
    },
    timeout=20
)

response.raise_for_status()

cst = response.headers.get("CST")
security_token = response.headers.get("X-SECURITY-TOKEN")

if not cst or not security_token:
    raise RuntimeError("Authentifizierung erfolgreich, aber Sitzungstoken fehlen")

print("Capital.com API: Verbindung erfolgreich")

# 2. NAS100 / US 100 Instrument suchen
response = requests.get(
    f"{BASE_URL}/api/v1/markets",
    headers={
        "CST": cst,
        "X-SECURITY-TOKEN": security_token
    },
    params={"searchTerm": "US 100"},
    timeout=20
)

response.raise_for_status()

markets = response.json().get("markets", [])

print("\nGefundene Instrumente:")

for market in markets:
    print(
        f"Name: {market.get('instrumentName')} | "
        f"Epic: {market.get('epic')} | "
        f"Typ: {market.get('instrumentType')}"
    )

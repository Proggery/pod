from config.config import BASE_URL, HEADERS

import requests
import json

# ====== BEÁLLÍTÁSOK ======
OUTPUT_FILE = "data/blueprints.json"

URL = f"{BASE_URL}/catalog/blueprints.json"

# ====== LEKÉRÉS ======
response = requests.get(URL, headers=HEADERS)

if response.status_code != 200:
    print("Hiba történt!")
    print(response.status_code, response.text)
    exit(1)

data = response.json()

# ====== JSON MENTÉS ======
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Siker! Blueprint adatok elmentve ide: {OUTPUT_FILE}")

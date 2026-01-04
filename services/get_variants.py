from config.config import BASE_URL, HEADERS

import requests
import json

# a kívánt print provider
blueprint_id = 6
provider_id = 26

OUTPUT_FILE = f"data/blueprint_{blueprint_id}_provider_{provider_id}_variants.json"

URL = f"{BASE_URL}/catalog/blueprints/{blueprint_id}/print_providers/{provider_id}/variants.json"

response = requests.get(URL, headers=HEADERS)
if response.status_code != 200:
    print("Hiba történt!")
    print(response.status_code, response.text)
    exit(1)

data = response.json()

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Siker! Variáns adatok elmentve ide: {OUTPUT_FILE}")

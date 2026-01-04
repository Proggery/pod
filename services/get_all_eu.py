from config.config import BASE_URL, HEADERS
import requests
import json
import os
import glob

# ====== BEÁLLÍTÁSOK ======
OUTPUT_DIR = "data"
BATCH_SIZE = 500
EU_COUNTRIES = ["DE","FR","ES","IT","PL","NL","BE","CZ","SE","NO"]

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ====== ÖSSZES BLUEPRINT LEKÉRÉSE ======
blueprints_url = f"{BASE_URL}/catalog/blueprints.json"
response = requests.get(blueprints_url, headers=HEADERS)

if response.status_code != 200:
    print("Hiba történt a blueprintek lekérésekor!")
    print(response.status_code, response.text)
    exit(1)

blueprints = response.json()

# ====== MÁR FELDOLGOZOTT BLUEPRINTEK FELISMERÉSE ======
existing_files = glob.glob(os.path.join(OUTPUT_DIR, "blueprint_providers_batch_*.json"))
processed_ids = set()

for file in existing_files:
    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
        for entry in data:
            processed_ids.add(entry["blueprint_id"])

# ====== KIVÁLASZTJUK A MÉG NEM FELDOLGOZOTT BLUEPRINTEKET ======
remaining_blueprints = [bp for bp in blueprints if bp["id"] not in processed_ids]

if not remaining_blueprints:
    print("Minden blueprint már feldolgozva!")
    exit(0)

# ====== VESZÜNK EGY BATCH-ET ======
batch = remaining_blueprints[:BATCH_SIZE]

all_providers = []
eu_providers = []

for bp in batch:
    blueprint_id = bp["id"]
    url = f"{BASE_URL}/catalog/blueprints/{blueprint_id}/print_providers.json"
    resp = requests.get(url, headers=HEADERS)

    if resp.status_code != 200:
        print(f"Hiba a blueprint {blueprint_id} provider lekérésekor!")
        continue

    providers = resp.json()
    for p in providers:
        provider_entry = {
            "blueprint_id": blueprint_id,
            "provider_id": p["id"],
            "provider_title": p["title"]
        }
        all_providers.append(provider_entry)

        # ====== EU szűrés ======
        prov_detail_resp = requests.get(f"{BASE_URL}/catalog/print_providers/{p['id']}.json", headers=HEADERS)
        if prov_detail_resp.status_code != 200:
            continue

        prov_detail = prov_detail_resp.json()
        country = prov_detail.get("location", {}).get("country")
        if country in EU_COUNTRIES:
            eu_providers.append(provider_entry)

# ====== MENTÉS ÚJ FILE-BA ======
batch_index = len(existing_files) + 1
output_file_all = os.path.join(OUTPUT_DIR, f"blueprint_providers_batch_{batch_index}.json")
output_file_eu = os.path.join(OUTPUT_DIR, f"blueprint_providers_batch_{batch_index}_EU.json")

with open(output_file_all, "w", encoding="utf-8") as f:
    json.dump(all_providers, f, ensure_ascii=False, indent=2)

with open(output_file_eu, "w", encoding="utf-8") as f:
    json.dump(eu_providers, f, ensure_ascii=False, indent=2)

print(f"Siker! Batch {batch_index} mentve ide: {output_file_all} és EU szűrt: {output_file_eu}")
print(f"Feldolgozott blueprint-ek száma ebben a batch-ben: {len(batch)}")
print(f"EU-s providerek száma ebben a batch-ben: {len(eu_providers)}")

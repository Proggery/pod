import json
import os

DATA_DIR = "data"
MERGED_FILE = os.path.join(DATA_DIR, "all_blueprints_EU.json")

# 1. Betöltjük a fájl tartalmát
with open(MERGED_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. Szűrés: csak "Textildruck Europa" provider_title marad
filtered_data = [item for item in data if item.get("provider_title") == "Textildruck Europa"]

# 3. Mentés felülírva
with open(MERGED_FILE, "w", encoding="utf-8") as f:
    json.dump(filtered_data, f, indent=2, ensure_ascii=False)

print(f"Szűrés kész. Csak {len(filtered_data)} rekord maradt a fájlban.")

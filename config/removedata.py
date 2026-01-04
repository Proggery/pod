# import os
# import json
# import re

# DATA_DIR = "data"

# # 1. Töröljük az összes nem-EU batch fájlt
# for filename in os.listdir(DATA_DIR):
#     if re.match(r"blueprint_providers_batch_\d+\.json$", filename):
#         file_path = os.path.join(DATA_DIR, filename)
#         os.remove(file_path)
#         print(f"Törölve: {filename}")

# # 2. EU fájlok listázása
# eu_files = []
# for filename in os.listdir(DATA_DIR):
#     match = re.match(r"blueprint_providers_batch_(\d+)_EU\.json$", filename)
#     if match:
#         batch_number = int(match.group(1))
#         eu_files.append((batch_number, filename))

# if not eu_files:
#     print("Nincsenek EU fájlok.")
#     exit()

# # Sorszám szerint rendezés
# eu_files.sort()
# largest_batch_number, largest_file = eu_files[-1]

# # Külön listák a törlendő és összefűzendő fájloknak
# files_to_merge = []

# for batch_number, filename in eu_files:
#     if batch_number == largest_batch_number:
#         continue  # legnagyobb maradjon
#     file_path = os.path.join(DATA_DIR, filename)
#     try:
#         with open(file_path, "r", encoding="utf-8") as f:
#             data = json.load(f)
#     except (json.JSONDecodeError, FileNotFoundError):
#         data = None

#     if data == []:
#         os.remove(file_path)
#         print(f"Üres fájl törölve: {filename}")
#     elif data:
#         files_to_merge.append(file_path)  # nem üres fájlok összefűzésre

# # 3. Nem üres EU fájlok összefűzése és törlése
# merged_data = []
# for file_path in files_to_merge:
#     with open(file_path, "r", encoding="utf-8") as f:
#         data = json.load(f)
#         merged_data.extend(data)
#     os.remove(file_path)
#     print(f"Összefűzés és törlés: {os.path.basename(file_path)}")

# # 4. Mentés egy új JSON fájlba
# merged_file_path = os.path.join(DATA_DIR, "all_blueprints_EU.json")
# with open(merged_file_path, "w", encoding="utf-8") as f:
#     json.dump(merged_data, f, indent=2, ensure_ascii=False)

# print(f"Összesített EU fájl létrehozva: {merged_file_path}")
# print(f"A legnagyobb EU fájl megmarad: {largest_file}")



import os
import json
import re

DATA_DIR = "data"
MERGED_FILE = os.path.join(DATA_DIR, "all_blueprints_EU.json")

# 1. Töröljük az összes nem-EU batch fájlt
for filename in os.listdir(DATA_DIR):
    if re.match(r"blueprint_providers_batch_\d+\.json$", filename):
        os.remove(os.path.join(DATA_DIR, filename))
        print(f"Törölve: {filename}")

# 2. EU fájlok listázása
eu_files = []
for filename in os.listdir(DATA_DIR):
    match = re.match(r"blueprint_providers_batch_(\d+)_EU\.json$", filename)
    if match:
        batch_number = int(match.group(1))
        eu_files.append((batch_number, filename))

if not eu_files:
    print("Nincsenek EU fájlok.")
    exit()

# Legnagyobb batch szám (marad)
eu_files.sort()
largest_batch_number, largest_file = eu_files[-1]

files_to_merge = []

for batch_number, filename in eu_files:
    if batch_number == largest_batch_number:
        continue  # a legnagyobb fájl maradjon
    file_path = os.path.join(DATA_DIR, filename)
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        data = None

    if data == []:
        os.remove(file_path)
        print(f"Üres fájl törölve: {filename}")
    elif data:
        files_to_merge.append(file_path)

# 3. Betöltjük a meglévő összesített fájl adatait, ha létezik
if os.path.exists(MERGED_FILE):
    with open(MERGED_FILE, "r", encoding="utf-8") as f:
        try:
            merged_data = json.load(f)
        except json.JSONDecodeError:
            merged_data = []
else:
    merged_data = []

# Ha már van id mező, használhatjuk a duplikáció elkerülésére
existing_data_set = {json.dumps(item, sort_keys=True) for item in merged_data}

# 4. Nem üres fájlok összefűzése, csak új elemek hozzáadása
for file_path in files_to_merge:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        for item in data:
            item_str = json.dumps(item, sort_keys=True)
            if item_str not in existing_data_set:
                merged_data.append(item)
                existing_data_set.add(item_str)
    os.remove(file_path)
    print(f"Összefűzés és törlés: {os.path.basename(file_path)}")

# 5. Mentés
with open(MERGED_FILE, "w", encoding="utf-8") as f:
    json.dump(merged_data, f, indent=2, ensure_ascii=False)

print(f"Összesített EU fájl frissítve: {MERGED_FILE}")
print(f"A legnagyobb EU fájl megmarad: {largest_file}")

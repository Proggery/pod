import random
from services.printify_api import upload_image, create_product
from services.get_variants import blueprint_id, provider_id
import pandas as pd
import base64
import json

price = 1299


# XLSX_PATH = "pod.xlsx"
XLSX_PATH = "test.xlsx"
MAX_VARIANTS_PER_PRODUCT = 100  # Printify limit

# Betöltjük a valós variánsokat
VARIANTS_FILE = f"data/blueprint_{blueprint_id}_provider_{provider_id}_variants.json"
with open(VARIANTS_FILE, "r", encoding="utf-8") as f:
    actual_data = json.load(f)

actual_variants = actual_data["variants"]
actual_variant_ids = [v["id"] for v in actual_variants]

print(f"Összes variáns ID: {len(actual_variant_ids)}")

# Betöltjük a CSV-t
# image_df = pd.read_csv(XLSX_PATH, sep=";")
image_df = pd.read_excel(XLSX_PATH, engine="openpyxl")


for idx, row in image_df.iterrows():
    # 1️⃣ Kép Base64
    try:
        with open(row["local_path"], "rb") as f:
            img_b64 = base64.b64encode(f.read()).decode("utf-8")
    except FileNotFoundError:
        print(f"✖ {row['local_path']} nem található, kihagyva")
        continue

    # 2️⃣ Kép feltöltés
    try:
        image_id = upload_image(row["file_name"], img_b64)
    except Exception as e:
        print(f"✖ Kép feltöltés sikertelen: {e}")
        continue

    # 3️⃣ Variánsok kiválasztása (max 100 random)
    if len(actual_variant_ids) > MAX_VARIANTS_PER_PRODUCT:
        selected_variant_ids = random.sample(actual_variant_ids, MAX_VARIANTS_PER_PRODUCT)
    else:
        selected_variant_ids = actual_variant_ids

    variants = [
        {"id": var_id, "price": row.get("price", price), "is_enabled": True}
        for var_id in selected_variant_ids
    ]

    # 4️⃣ Termék adat összeállítása
    product_data = {
        "title": row["title"],
        "description": row["description"],
        "tags": [t.strip() for t in row["tags"].split(",")] if pd.notna(row["tags"]) else [],
        "blueprint_id": blueprint_id,
        "print_provider_id": provider_id,
        "variants": variants,
        "print_areas": [
            {
                "variant_ids": [v["id"] for v in variants],
                "placeholders": [
                    {
                        "position": "front",
                        "images": [
                            {
                                "id": image_id,
                                "x": 0.5,
                                "y": 0.5,
                                "scale": 1.0,
                                "angle": 0
                            }
                        ]
                    }
                ]
            }
        ]
    }

    # 5️⃣ Termék létrehozás
    resp = create_product(product_data)
    if resp.ok:
        print(f"✔ Product {idx + 1} létrehozva ({len(variants)} variáns engedélyezve)")
    else:
        print(f"✖ Product {idx + 1} hiba: {resp.text}")

from config.config import HEADERS, BASE_URL, SHOP_ID
import requests
import pandas as pd
import base64
 
# Set your API credentials
csv_path = "pod.csv"  # CSV fájl útvonala

upload_url = f"{BASE_URL}/uploads/images.json"
product_url = f"{BASE_URL}/shops/{SHOP_ID}/products.json"

# ----- CSV beolvasása -----
image_df = pd.read_csv(csv_path, sep=";")

# ----- Termékek létrehozása -----
for idx, row in image_df.iterrows():
    # 1️⃣ Kép Base64 formátumban
    with open(row['local_path'], "rb") as img_file:
        img_b64 = base64.b64encode(img_file.read()).decode('utf-8')

    # 2️⃣ Kép feltöltése
    upload_data = {
        "file_name": row['file_name'],
        "contents": img_b64
    }
    upload_resp = requests.post(upload_url, headers=HEADERS, json=upload_data)
    if upload_resp.status_code < 200 or upload_resp.status_code >= 300:
        print(f"Failed to upload image {row['file_name']}. Response: {upload_resp.text}")
        continue
    image_id = upload_resp.json()["id"]

    # 3️⃣ Lekérjük a blueprint részleteit a variantokhoz
    blueprint_id = 9  # Women's Favorite Tee
    provider_id = 30  # Print provider

    # Fontos: a variant ID-ket a termék létrehozáskor a Printify adja vissza,
    # de ha tudod előre a méret/szín kombinációt, beállíthatod, pl:
    variants = [
        {"id": 17911, "price": 1999, "is_enabled": True},
        {"id": 17745, "price": 1999, "is_enabled": True},
    ]

    # Print areas mező beállítása
    print_areas = [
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

    # 4️⃣ Termék létrehozása
    product_data = {
        "title": row['title'],
        "description": row['description'],
        "tags": row['tags'].split(','),  # Assuming tags are comma-separated in the CSV
        "blueprint_id": blueprint_id,
        "print_provider_id": provider_id,
        "variants": variants,
        "print_areas": print_areas
    }

    product_resp = requests.post(product_url, headers=HEADERS, json=product_data)
    if product_resp.status_code >= 200 and product_resp.status_code < 300:
        print(f"Product {idx+1} created successfully!")
    else:
        print(f"Failed to create product {idx+1}. Server responded with: {product_resp.text}")
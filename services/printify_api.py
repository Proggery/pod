from config.config import BASE_URL, HEADERS, SHOP_ID
import requests


def upload_image(file_name, img_b64):
    upload_url = f"{BASE_URL}/uploads/images.json"

    upload_data = {
        "file_name": file_name,
        "contents": img_b64
    }

    resp = requests.post(upload_url, headers=HEADERS, json=upload_data)
    if resp.status_code < 200 or resp.status_code >= 300:
        raise Exception(resp.text)

    return resp.json()["id"]


def create_product(product_data):
    product_url = f"{BASE_URL}/shops/{SHOP_ID}/products.json"
    return requests.post(product_url, headers=HEADERS, json=product_data)

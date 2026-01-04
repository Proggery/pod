import os
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("PRINTIFY_TOKEN")
SHOP_ID = os.getenv("SHOP_ID")

BASE_URL = "https://api.printify.com/v1"

HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

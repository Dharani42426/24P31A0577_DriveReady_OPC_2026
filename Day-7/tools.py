import csv
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Add GROQ_API_KEY=your_key_here to a local .env file.
# Never upload .env to GitHub.
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

# DEMO prices in rupees. Replace these with your actual campus canteen prices.
MENU = {
    "veg meal": 80,
    "masala dosa": 40,
    "idli": 30,
    "samosa": 20,
    "tea": 10,
    "coffee": 15
}


def save_order(order: dict):
    os.makedirs("Data", exist_ok=True)

    path = os.path.join("Data", "orders.csv")
    file_exists = os.path.exists(path) and os.path.getsize(path) > 0

    fields = [
        "name",
        "item",
        "qty",
        "date",
        "pickup_time",
        "total"
    ]

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        if not file_exists:
            writer.writeheader()

        writer.writerow({key: order[key] for key in fields})

import csv
import logging
from datetime import datetime
from pathlib import Path
from random import choice, randint, uniform

root_folder: Path = Path(__file__).parent / "data"
root_folder.mkdir(exist_ok=True, parents=True)

logger: logging.Logger = logging.getLogger(__name__)
csv_file: Path = root_folder / "sales_data.csv"
field_names: list = [
    "Order_id",
    "Product_name",
    "Category",
    "Quantity",
    "Unit_Price",
    "Total_Price",
    "Region",
    "Date",
]
Product: list[str] = [
    "Computer",
    "Laptop",
    "Camera",
    "Smart Watch",
    "Smart Phone",
    "Mouse",
    "Keyboard",
    "Monitor",
    "Headphone",
    "Mouse Pad",
]
regions: list[str] = ["North", "South", "East", "West"]
product_data: dict[str, dict] = {
    "Computer": {"price": 580, "category": "Gaming"},
    "Laptop": {"price": 480, "category": "office"},
    "Camera": {"price": 1200, "category": "Photo Camera"},
    "Smart Watch": {"price": 200, "category": "Accessories"},
    "Smart Phone": {"price": 450, "category": "Daily Drive"},
    "Mouse": {"price": 600, "category": "Gaming"},
    "Keyboard": {"price": 350, "category": "Gaming"},
    "Headphone": {"price": 250, "category": "Accessories"},
    "Mouse Pad": {"price": 150, "category": "Gaming"},
    "Monitor": {"price": 1500, "category": "Ultra Wide"},
}


def get_date():
    start_timestamp: float = datetime(2025, 1, 1).timestamp()
    end_timestamp: float = datetime(2025, 12, 31).timestamp()

    random_timestamp: float = uniform(start_timestamp, end_timestamp)
    random_date: datetime = datetime.fromtimestamp(random_timestamp)

    return random_date.date()


def generate_product_dict(id: int) -> dict:
    order_id: str = f"ORD-{id:03}"
    product_name: str = choice(Product)
    category: str = product_data.get(product_name).get("category")  # type: ignore
    quantity: int = randint(1, 10)
    unit_price: int = product_data.get(product_name).get("price")  # type: ignore
    total_price: int = unit_price * quantity
    region: str = choice(regions)
    sale_date = get_date()

    return {
        "Order_id": order_id,
        "Product_name": product_name,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Total_Price": total_price,
        "Region": region,
        "Date": sale_date,
    }


def generate_data(nums: int) -> list[dict]:
    return [generate_product_dict(num) for num in range(1, nums + 1)]


def save_to_csv(data: list[dict]) -> None:
    with open(root_folder / "sales_data.csv", "w", encoding="utf-8", newline="") as wf:
        writer = csv.DictWriter(wf, fieldnames=field_names)
        writer.writeheader()

        for row in data:
            writer.writerow(row)

    logger.info("Generated %d rows and saved to %s", len(data), csv_file.name)


if __name__ == "__main__":
    data = generate_data(200)
    save_to_csv(data)

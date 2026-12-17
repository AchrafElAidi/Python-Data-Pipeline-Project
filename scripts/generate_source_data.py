"""
Generates the three raw source files for the project, with DELIBERATE data quality problems.
You do NOT need to modify this file. Run it once (the files are already included in datasets/).

    python scripts/generate_source_data.py

Seeded, so everyone gets the same data.
"""
import json
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
OUT = Path(__file__).resolve().parent.parent / "datasets"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------- products (CSV, from the ERP)
CATEGORIES = {
    "Electronics": [("Wireless Mouse", 19.99), ("USB-C Cable", 9.5), ("Bluetooth Speaker", 45.0),
                    ("Webcam HD", 39.9), ("Phone Charger", 14.25)],
    "Home": [("Desk Lamp", 24.0), ("Coffee Mug", 7.5), ("Throw Pillow", 12.99), ("Wall Clock", 18.0)],
    "Sports": [("Yoga Mat", 22.0), ("Water Bottle", 11.0), ("Jump Rope", 8.75), ("Dumbbell 5kg", 29.9)],
    "Books": [("Python Basics", 29.0), ("SQL Handbook", 34.5), ("Data Engineering 101", 41.0)],
}
products = []
pid = 100
for cat, items in CATEGORIES.items():
    for name, price in items:
        pid += 1
        products.append((f"P{pid}", name, cat, price))

lines = ["product_id,product_name,category,unit_price"]
for p_id, name, cat, price in products:
    # dirt: inconsistent casing / spacing / currency symbol in price
    name_d = random.choice([name, name.upper(), f"  {name} "])
    cat_d = random.choice([cat, cat.lower(), cat.upper()])
    price_d = random.choice([str(price), f"${price}", str(price)])
    lines.append(f"{p_id},{name_d},{cat_d},{price_d}")
lines.append(f"{products[0][0]},{products[0][1]},{products[0][2]},{products[0][3]}")  # duplicate row
lines.append("P999,Mystery Item,,")  # missing category and price
(OUT / "products.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- customers (JSON, from the CRM)
COUNTRIES = [("Morocco", ["MA", "Morocco", "morocco", "MAROC"]),
             ("France", ["FR", "France", "france"]),
             ("Spain", ["ES", "Spain", "SPAIN"]),
             ("Germany", ["DE", "Germany", "germany"])]
FIRST = ["Youssef", "Sara", "Amine", "Lina", "Omar", "Nadia", "Karim", "Salma", "Hamza", "Imane", "Rachid", "Meryem"]
LAST = ["Benali", "El Idrissi", "Martin", "Garcia", "Muller", "Alaoui", "Dubois", "Lopez", "Tazi", "Schmidt"]

customers = []
for i in range(1, 121):
    country, variants = random.choice(COUNTRIES)
    first, last = random.choice(FIRST), random.choice(LAST)
    signup = date(2023, 1, 1) + timedelta(days=random.randint(0, 700))
    fmt = random.choice(["%Y-%m-%d", "%d/%m/%Y", "%Y-%m-%d"])
    customers.append({
        "customer_id": f"C{1000 + i}",
        "first_name": random.choice([first, first.lower(), f" {first}"]),
        "last_name": random.choice([last, last.upper()]),
        "email": random.choice([f"{first}.{last}@example.com".replace(" ", "").lower(),
                                f"{first}.{last}@example.com".replace(" ", "").lower(), None, ""]),
        "country": random.choice(variants),
        "signup_date": signup.strftime(fmt),
        "gender": random.choice(["M", "F", "male", "female", None, "n/a"]),
    })
customers.append(dict(customers[5]))  # duplicate customer
(OUT / "customers.json").write_text(json.dumps(customers, indent=2), encoding="utf-8")

# ---------------------------------------------------------------- orders (CSV, from the web shop)
STATUS = ["completed", "Completed", "COMPLETED", "shipped", "cancelled", "Cancelled", "returned", "pending"]
rows = ["order_id,customer_id,product_id,order_date,quantity,unit_price_paid,status"]
for oid in range(50001, 50801):
    cust = f"C{1000 + random.randint(1, 120)}"
    prod = random.choice(products)
    d = date(2024, 1, 1) + timedelta(days=random.randint(0, 460))
    d_s = random.choice([d.strftime("%Y-%m-%d"), d.strftime("%d/%m/%Y"), d.strftime("%Y-%m-%d")])
    qty = random.choice([1, 1, 1, 2, 2, 3, 4, 5])
    price = prod[3]
    rows.append(f"{oid},{cust},{prod[0]},{d_s},{qty},{price},{random.choice(STATUS)}")

# dirt injected on top of the clean rows
rows.append("50005,C1010,P101,2024-02-02,1,19.99,completed")        # duplicate order_id
rows.append("50900,C1050,P102,2024-03-05,-2,9.5,completed")         # negative quantity
rows.append("50901,C1051,P103,2024-03-06,,45.0,completed")          # missing quantity
rows.append("50902,C9999,P104,2024-03-07,1,39.9,completed")         # customer does not exist
rows.append("50903,C1060,P888,2024-03-08,1,10.0,completed")         # product does not exist
rows.append("50904,C1061,P105,not_a_date,1,14.25,completed")       # invalid date
rows.append("50905,C1062,P106,2031-01-01,1,24.0,completed")        # date in the future
rows.append("50906,C1063,P107,2024-03-09,1,0,completed")           # zero price
random.shuffle(rows[1:])
(OUT / "orders.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")

print("Generated:", [p.name for p in OUT.iterdir()])

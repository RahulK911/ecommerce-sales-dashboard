import pandas as pd
import random

categories = [
    "Electronics",
    "Clothing",
    "Books",
    "Home",
    "Sports",
    "Accessories"
]

cities = [
    "City_1","City_2","City_3","City_4","City_5",
    "City_6","City_7","City_8","City_9","City_10"
]

data = []

for i in range(1000):

    order_id = i + 1
    customer_id = random.randint(1000, 2000)
    customer_name = f"Customer_{i}"
    address = random.choice(cities)

    product_id = random.randint(1, 50)
    product_name = f"Product_{product_id}"

    category = random.choice(categories)

    quantity = random.randint(1, 5)
    unit_price = random.randint(200, 5000)

    total_price = quantity * unit_price

    order_date = pd.Timestamp("2025-01-01") + pd.Timedelta(
        days=random.randint(0, 365),
        hours=random.randint(0,23),
        minutes=random.randint(0,59)
    )

    data.append([
        order_id,
        customer_id,
        customer_name,
        address,
        product_id,
        product_name,
        category,
        quantity,
        unit_price,
        total_price,
        order_date
    ])

df = pd.DataFrame(data, columns=[
    "order_id",
    "customer_id",
    "customer_name",
    "address",
    "product_id",
    "product_name",
    "category",
    "quantity",
    "unit_price",
    "total_price",
    "order_date"
])

df.to_csv("backend/data.csv", index=False)

print("Dataset created successfully with full columns")
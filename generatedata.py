import pandas as pd
import random

# ==========================================
# CUSTOMERS DATASET
# ==========================================

first_names = [
    "Ravi","Teja","Rahul","Arjun","Kiran","Vijay","Sai","Ramesh",
    "Nikhil","Varun","Anil","Praveen","Sandeep","Mahesh","Surya",
    "Priya","Sneha","Divya","Anusha","Keerthi","Pooja","Kavya",
    "Harika","Deepika","Bhavana","Swathi","Nandini","Sravani"
]

last_names = [
    "Reddy","Kumar","Sharma","Patel","Rao","Naidu",
    "Gupta","Singh","Yadav","Verma","Joshi","Mehta"
]

cities = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Pune",
    "Delhi",
    "Kolkata"
]

customers = []

for i in range(1, 801):

    name = random.choice(first_names) + " " + random.choice(last_names)

    customers.append([
        i,
        name,
        random.choice(cities),
        random.randint(18, 60),
        random.choice(["Male", "Female"]),
        f"202{random.randint(1,5)}-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
    ])

customers_df = pd.DataFrame(
    customers,
    columns=[
        "CustomerID",
        "Name",
        "City",
        "Age",
        "Gender",
        "JoinDate"
    ]
)

customers_df.to_csv("customers.csv", index=False)

# ==========================================
# ORDERS DATASET
# ==========================================

products = [
    "Laptop",
    "Mobile",
    "Headphones",
    "Keyboard",
    "Monitor",
    "Smart Watch",
    "Tablet",
    "Mouse"
]

categories = [
    "Electronics",
    "Accessories"
]

orders = []

for i in range(1, 2001):

    orders.append([
        i,
        random.randint(1, 800),
        random.choice(products),
        random.choice(categories),
        random.randint(500, 50000),
        f"2025-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
    ])

orders_df = pd.DataFrame(
    orders,
    columns=[
        "OrderID",
        "CustomerID",
        "Product",
        "Category",
        "Amount",
        "OrderDate"
    ]
)

orders_df.to_csv("orders.csv", index=False)

# ==========================================
# TRANSACTIONS DATASET
# ==========================================

payment_modes = [
    "UPI",
    "Card",
    "Cash",
    "Net Banking"
]

statuses = [
    "Success",
    "Failed"
]

transactions = []

for i in range(1, 2001):

    transactions.append([
        f"T{i}",
        random.randint(1, 800),
        random.choice(payment_modes),
        random.choice(statuses),
        f"2025-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
    ])

transactions_df = pd.DataFrame(
    transactions,
    columns=[
        "TransactionID",
        "CustomerID",
        "Mode",
        "Status",
        "TransactionDate"
    ]
)

transactions_df.to_csv("transactions.csv", index=False)

# ==========================================
# SUMMARY
# ==========================================

print("customers.csv created :", len(customers_df), "rows")
print("orders.csv created :", len(orders_df), "rows")
print("transactions.csv created :", len(transactions_df), "rows")
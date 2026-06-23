import pandas as pd

# ==========================
# Load CSV Files
# ==========================

customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")
transactions = pd.read_csv("transactions.csv")

print("Customers")
print(customers.head())

print("\nOrders")
print(orders.head())

print("\nTransactions")
print(transactions.head())

# ==========================
# Data Cleaning
# ==========================

customers.drop_duplicates(inplace=True)
orders.drop_duplicates(inplace=True)
transactions.drop_duplicates(inplace=True)

customers.fillna("Unknown", inplace=True)
orders.fillna("Unknown", inplace=True)
transactions.fillna("Unknown", inplace=True)

print("\nData Cleaning Completed")

# ==========================
# Customer 360 Merge
# ==========================

customer360 = customers.merge(
    orders,
    on="CustomerID",
    how="left"
)

customer360 = customer360.merge(
    transactions,
    on="CustomerID",
    how="left"
)

print("\nCustomer 360 Data")
print(customer360.head())

# ==========================
# Load Data into MySQL
# ==========================

from sqlalchemy import create_engine

engine = create_engine(
    "mysql+mysqlconnector://root:root123@localhost/customer360"
)

customer360.to_sql(
    name="customer360_data",
    con=engine,
    if_exists="replace",
    index=False
)

print("\nData Loaded Into MySQL Successfully")
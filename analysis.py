import pandas as pd

orders = pd.read_csv("data/orders.csv")
selected = orders
print(len(selected), selected["amount"].sum())

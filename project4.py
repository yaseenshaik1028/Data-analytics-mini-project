import numpy as np
import pandas as pd

# load the 36 row supermarket_sales.csv
df = pd.read_csv('supermarket_sales.csv')

print("--- Dataset Overview ---")
print(f"Total Orders : {df.shape[0]} | Total Columns : {df.shape[1]}")

# map category dicount rate using a dictionary
discount_rules = {
    'Electronics': 0.10, 
    'Clothing': 0.15,
    'Home decor': 0.08,
    'Groceries': 0.05
}

df['Discount_Rate'] = df['Category'].map(discount_rules)

# vectrorized gross sales, discount, gst and net revenue
qty = df['Quantity'].to_numpy()
price = df['Unit_Price'].to_numpy()
disc_rate = df['Discount_Rate'].to_numpy()

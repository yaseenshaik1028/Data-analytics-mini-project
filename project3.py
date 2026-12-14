import numpy as np
import pandas as pd

# load the messy csv file
df = pd.read_csv('raw_employees.csv')

# initial data health report
print("--- Dirty Data Check ---")
print(f"Total Rows Loaded : {len(df)}")

print(f"Duplicate Rows    : {df.duplicated().sum()}")
print("\n Missing values per column :")
print(df.isnull().sum())


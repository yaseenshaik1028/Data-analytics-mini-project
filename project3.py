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

# Remove extra spaces & standardize text casing
df['Name'] = df['Name'].str.strip().str.title()
df['Department'] = df['Department'].str.strip().str.upper()
df['City'] = df['City'].str.strip().str.title()

# fix specific upper case execution ('HR' stays 'HR', 'IT' stays 'IT', others Title Case)
df['Department'] = df['Department'].replace({'FINANCE': 'Finance', 'MARKETING': 'Marketing'})

# Remove duplicate rows & reset row index
df = df.drop_duplicates(subset='EmpID', keep='first').reset_index(drop=True)

print(f"\n Rows after deleting duplicates : {len(df)}")


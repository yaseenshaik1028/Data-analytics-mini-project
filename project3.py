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

# calculate median age and average salary ignoring null values
median_age = int(np.nanmedian(df['Age'].to_numpy()))
mean_salary = np.round(np.nanmean(df['Salary'].to_numpy()), 0)

# Pandas: Fill missing values cleanly
df['Age'] = df['Age'].fillna(median_age).astype(int)
df['Salary'] = df['Salary'].fillna(mean_salary)
df['Department'] = df['Department'].fillna('Unassigned')

print("\n--- Missing Values After Cleaning ---")
print(df.isnull().sum())

# tag salary based on 65000 threshold
salaries = df['Salary'].to_numpy()
df['Salary_Band'] = np.where(salaries >= 65000, 'Senior', 'Junior/Mid')



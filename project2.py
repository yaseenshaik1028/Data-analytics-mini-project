import numpy as np
import pandas as pd

# monthly budget limit (in rupees)
monthly_budget = 15000

# dictionary of 10 daily expense records
expense_data = {
    'Day': ['day1', 'day2', 'day3', 'day4', 'day5', 'day6', 'day7', 'day8', 'day9', 'day10'],
    'Category': ['rent', 'food', 'transport', 'shopping', 'food', 'bills', 'transport', 'food', 'shopping', 'bills'],
    'Amount': [5000, 350, 150, 2200, 450, 1800, 200, 600, 3100, 950]
}


# convert dictionary into a dataframe
df = pd.DataFrame(expense_data)
print(df)


# extract the 'Amount' column as a 1d numpy array 
amounts = df['Amount'].to_numpy()

# basic aggregations
total_spent = np.sum(amounts)
highest_spent = np.max(amounts)
avg_spent = np.round(np.mean(amounts),2)

#vectorized calculations for percentage of total spending
share_percent = np.round((amounts / total_spent)* 100,2)
expense_tag = np.where(amounts > 1000,'High', 'Normal')

# upadte dataframe filter high expenses and summaraize by caterogy

df['Share(%)'] = share_percent
df['Level'] = expense_tag

high_expenses = df[df['Level'] == 'High']
category_summary = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

# budget check and final report
remaining_budget = monthly_budget - total_spent
print("___ UPDATED EXPENSE TABLE ___")
print(df)

print("\n___ HIGH EXPENSES (> 1000) ___")
print(high_expenses)


print("\n ___ CATEGORY WISE TOTAL SPENDING ___")
print(category_summary)


print("\n ___ BUDGET SUMMARY ___")
print(f"Monthly budget : {monthly_budget}")
print(f"Total budget : {total_spent}") 
print(f"Average/day : {avg_spent}")

if remaining_budget >= 0:
    print(f"Status : with in budget Rs. {remaining_budget} remaining")

else:
    print(f"Status : over budget by Rs. {remaining_budget}")



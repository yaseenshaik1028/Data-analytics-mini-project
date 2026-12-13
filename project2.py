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





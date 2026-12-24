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

# map each category to its discount rate
df['Discount_Rate'] = df['Category'].map(discount_rules)

# extract numerical columns into 1d numpy arrays
quantity = df['Quantity'].to_numpy()
price = df['Unit_Price'].to_numpy()
discount_rate = df['Discount_Rate'].to_numpy()

# vectoraized billing calculations
gross_sales = quantity * price 
discount_amt = np.round(gross_sales * discount_rate, 2)
taxable_amt = gross_sales - discount_amt
gts_amt = np.round(taxable_amt * 0.18, 2)
net_revenue = np.round(taxable_amt + gts_amt, 2)

df['Gross_Sales'] = gross_sales
df['Discount_Amt'] = discount_amt
df['Gst_18%'] = gts_amt 
df['Net_Revenue'] = net_revenue

# classify orders using 25th and 75th percentiles
p75 = np.percentile(net_revenue, 75)
p25 = np.percentile(net_revenue, 25)

def classify_orders(amount):
    if amount >= p75:
        return 'High value'
    elif amount >= p25:
        return 'Medium value'
    else:
        return 'low value'
df['Order_tier'] = df('Net_Revenue').apply('classify_orders')

# filter high value orders paid via cradit or upi((
top_digital_orders = df[(df['Order_Tier'] == 'High Value') & (df['Payment_Mode'].isin(['Card', 'UPI']))]

# category performance summery
category_report = (
    df.groupby('Category', as_index=False)
    .agg(
        Orders=('OrderID', 'count'),
        Units_Sold=('Quantity', 'sum'),
        Total_Discount=('Discount_Amt', 'sum'),
        Avg_Net_Sale=('Net_Revenue', 'mean'),
        Total_Net_Revenue=('Net_Revenue', 'sum')
    )
    .sort_values(by='Total_Net_Revenue', ascending=False)
)

category_report['Avg_Net_Sale'] = np.round(category_report['Avg_Net_Sale'], 2)
category_report['Revenue_Share (%)'] = np.round((category_report['Total_Net_Revenue'] / np.sum(net_revenue)) * 100, 2
)

# pivot table (city vs category net revenue)
city_category_pivot = pd.pivot_table(
    df,
    values='Net_Revenue',
    index='City',
    columns='Category',
    aggfunc='sum',
    fill_value=0,
    margins=True,
    margins_name='Total'
).round(2)











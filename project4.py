import numpy as np
import pandas as pd

# Pandas: Load the 36-row supermarket sales CSV
df = pd.read_csv('supermarket_sales.csv')
print("--- Dataset Overview ---")
print(f"Total Orders : {df.shape[0]} | Total Columns : {df.shape[1]}")

# 2. Core Python + Pandas: Map category discount rates using a dictionary
discount_rules = {
    'Electronics': 0.10,
    'Clothing': 0.15,
    'Home Decor': 0.08,
    'Groceries': 0.05
}

# Pandas: Map each category to its discount rate
df['Discount_Rate'] = df['Category'].map(discount_rules)

# 3. NumPy: Extract numerical columns into 1D NumPy arrays
qty = df['Quantity'].to_numpy()
price = df['Unit_Price'].to_numpy()
disc_rate = df['Discount_Rate'].to_numpy()

# NumPy: Vectorized billing calculations
gross_sales = qty * price
discount_amt = np.round(gross_sales * disc_rate, 2)
taxable_amt = gross_sales - discount_amt
gst_amt = np.round(taxable_amt * 0.18, 2)
net_revenue = np.round(taxable_amt + gst_amt, 2)

df['Gross_Sales'] = gross_sales
df['Discount_Amt'] = discount_amt
df['GST_18%'] = gst_amt
df['Net_Revenue'] = net_revenue

# 4. NumPy + Core Python: Classify orders using 25th and 75th percentiles
p75 = np.percentile(net_revenue, 75)
p25 = np.percentile(net_revenue, 25)

def classify_order(amount):
    if amount >= p75:
        return 'High Value'
    elif amount >= p25:
        return 'Medium Value'
    else:
        return 'Low Value'

df['Order_Tier'] = df['Net_Revenue'].apply(classify_order)

# 5. Pandas: Filter High Value orders paid via Card or UPI
top_digital_orders = df[(df['Order_Tier'] == 'High Value') & (df['Payment_Mode'].isin(['Card', 'UPI']))]

# Pandas: Category performance summary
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
category_report['Revenue_Share (%)'] = np.round(
    (category_report['Total_Net_Revenue'] / np.sum(net_revenue)) * 100, 2
)   

# Pandas: Pivot Table (City vs Category Net Revenue)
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

# 6. Core Python + NumPy: Print Executive Summary & Tables
print("\n--- Executive Sales Summary ---")
print(f"Total Gross Sales   : ₹{np.sum(gross_sales):,.2f}")
print(f"Total Discounts     : ₹{np.sum(discount_amt):,.2f}")
print(f"Total GST Collected : ₹{np.sum(gst_amt):,.2f}")
print(f"Total Net Revenue   : ₹{np.sum(net_revenue):,.2f}")
print(f"Revenue Std Dev     : ₹{np.std(net_revenue):,.2f}")

print("\n--- Category Performance Report ---")
print(category_report.to_string(index=False))

print("\n--- City vs Category Net Revenue (Pivot Table) ---")
print(city_category_pivot)

print(f"\n--- Top Digital Orders (High Value + Card/UPI): {len(top_digital_orders)} Orders ---")
print(top_digital_orders[['OrderID', 'City', 'Category', 'Payment_Mode', 'Net_Revenue']].to_string(index=False))
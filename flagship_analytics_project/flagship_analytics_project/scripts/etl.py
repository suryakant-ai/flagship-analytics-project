# etl.py - simple ETL to create merged analytics table
import pandas as pd
cust = pd.read_csv('data/customers.csv', parse_dates=['signup_date'])
sales = pd.read_csv('data/retail_sales_weekly.csv', parse_dates=['week_start'])
loans = pd.read_csv('data/loans.csv', parse_dates=['disbursal_date'])
act = pd.read_csv('data/customer_activity.csv', parse_dates=['last_tx_date'])

sales_agg = sales.groupby(['region','product']).agg(
    total_revenue=('revenue','sum'),
    avg_price=('price','mean'),
    avg_units=('units_sold','mean')
).reset_index()
sales_agg.to_csv('data/sales_agg_by_region_product.csv', index=False)

cust_sample = cust.sample(500)
cust_sample = cust_sample.merge(act, on='customer_id', how='left')
cust_sample = cust_sample.merge(loans.groupby('customer_id').agg(total_loans=('loan_id','count'), defaults=('default_flag','sum')).reset_index(), on='customer_id', how='left')
cust_sample.to_csv('data/customer_analytics_sample.csv', index=False)
print('ETL complete. Outputs in data/ folder.')
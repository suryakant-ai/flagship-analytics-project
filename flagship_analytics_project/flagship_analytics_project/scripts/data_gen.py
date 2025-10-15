# data_gen.py - preview synthetic data
import pandas as pd
for f in ['customers.csv','retail_sales_weekly.csv','loans.csv','customer_activity.csv']:
    df = pd.read_csv('data/'+f)
    print('\n---',f,'---\n', df.head(3).to_string(index=False))
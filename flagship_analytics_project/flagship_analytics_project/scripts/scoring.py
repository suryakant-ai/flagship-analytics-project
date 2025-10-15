# scoring.py - simple risk scoring for customers
import pandas as pd, numpy as np
cust = pd.read_csv('data/customer_analytics_sample.csv')
cust['defaults'] = cust['defaults'].fillna(0)
cust['risk_score'] = (cust['defaults']*50) + (cust['tx_count_90d'].fillna(0)*2) + (np.where(cust['income']<30000,20,0))
cust[['customer_id','risk_score']].to_csv('data/customer_risk_scores.csv', index=False)
print('Scoring complete. customer_risk_scores.csv created.')
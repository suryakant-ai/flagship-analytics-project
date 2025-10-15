# modeling.py - example modeling scripts: revenue regression and credit default classifier
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, mean_squared_error
sales = pd.read_csv('data/retail_sales_weekly.csv')
df = sales.groupby(['week_start','product']).agg(revenue=('revenue','sum'), price=('price','mean'), ad_spend=('ad_spend','sum')).reset_index()
X = df[['price','ad_spend']]
y = df['revenue']
model = LinearRegression().fit(X,y)
pred = model.predict(X)
print('Revenue regression RMSE:', mean_squared_error(y,pred,squared=False))

loans = pd.read_csv('data/loans.csv')
loans['high_risk'] = (loans['credit_score'] < 600) | (loans['loan_amount']>300000)
X = loans[['credit_score','loan_amount','tenure_months']].fillna(0)
y = loans['default_flag']
X_train,X_test,y_train,y_test = train_test_split(X,y, test_size=0.3, random_state=42)
clf = RandomForestClassifier(n_estimators=50, random_state=42).fit(X_train,y_train)
predp = clf.predict_proba(X_test)[:,1]
print('Credit model AUC:', roc_auc_score(y_test,predp))
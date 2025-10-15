import streamlit as st, pandas as pd
st.set_page_config(page_title='Flagship Analytics Demo', layout='wide')
st.title('Flagship Analytics & Consulting Project - Demo')
st.sidebar.header('Navigation')
page = st.sidebar.selectbox('Page', ['Overview','Top Customers','Sales Dashboard','Risk Scoring'])

if page=='Overview':
    st.header('Overview')
    st.markdown('This demo shows project artifacts: EDA, Modeling, Scoring, and Dashboards for decision support.')
if page=='Top Customers':
    df = pd.read_csv('data/customers.csv')
    st.dataframe(df.sort_values('income', ascending=False).head(50))
if page=='Sales Dashboard':
    sales = pd.read_csv('data/retail_sales_weekly.csv')
    prod = st.selectbox('Product', sales['product'].unique())
    st.line_chart(sales[sales['product']==prod].groupby('week_start')['revenue'].sum())
if page=='Risk Scoring':
    rs = pd.read_csv('data/customer_risk_scores.csv') if 'customer_risk_scores.csv' in __import__('os').listdir('data') else pd.DataFrame()
    st.dataframe(rs.sort_values('risk_score', ascending=False).head(50))
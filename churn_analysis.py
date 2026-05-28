# Customer Retention & Churn Analysis

import pandas as pd

df = pd.read_csv('../data/customer_churn.csv')

print(df.head())

# Churn Rate
churn_rate = df['Churn'].value_counts(normalize=True) * 100
print(churn_rate)

# Average Tenure
print(df['Tenure'].mean())

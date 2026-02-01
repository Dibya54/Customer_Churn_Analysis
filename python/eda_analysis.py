import pandas as pd

df = pd.read_csv("../data/cleaned_customer_data.csv")

# 1. Overall churn rate
churn_rate = df['churn'].mean() * 100
print(f"Overall Churn Rate: {churn_rate:.2f}%")

# 2. Churn vs Monthly Charges
monthly_charges_churn = df.groupby('churn')['monthly_charges'].mean()
print("\nAverage Monthly Charges by Churn:")
print(monthly_charges_churn)

# 3. Churn by Contract Type
contract_churn = pd.crosstab(df['contract_type'], df['churn'], normalize='index')
print("\nChurn Rate by Contract Type:")
print(contract_churn)

# 4. Churn by Tenure
tenure_churn = df.groupby('churn')['tenure_months'].mean()
print("\nAverage Tenure by Churn:")
print(tenure_churn)

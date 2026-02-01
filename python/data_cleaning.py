import pandas as pd

# Load raw data
df = pd.read_csv("../data/raw_customer_data.csv")

# 1. Understand data
print(df.info())
print(df.head())

# 2. Check missing values
print(df.isnull().sum())

# 3. Handle missing values
df['total_charges'] = df['total_charges'].fillna(df['total_charges'].median())


# 4. Convert churn to numeric
df['churn'] = df['churn'].map({'Yes': 1, 'No': 0})

# 5. Remove duplicates
df.drop_duplicates(inplace=True)

# 6. Save cleaned data
df.to_csv("../data/cleaned_customer_data.csv", index=False)

print("✅ Data cleaning completed successfully")

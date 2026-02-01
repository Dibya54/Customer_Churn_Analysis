import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cleaned_customer_data.csv")

# 1. Churn Distribution
df['churn'].value_counts().plot(kind='bar')
plt.title("Customer Churn Distribution")
plt.xlabel("Churn (0 = No, 1 = Yes)")
plt.ylabel("Number of Customers")
plt.show()

# 2. Monthly Charges vs Churn
df.boxplot(column='monthly_charges', by='churn')
plt.title("Monthly Charges vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.show()

# 3. Tenure vs Churn
df.boxplot(column='tenure_months', by='churn')
plt.title("Tenure vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Tenure (Months)")
plt.show()

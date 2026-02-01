# 📊 Customer Churn & Behavior Analysis

## 📌 Project Overview
Customer churn is a critical business problem that directly affects revenue and long-term growth.  
This project focuses on analyzing customer data to identify **key churn drivers** and **behavior patterns** using Python, Pandas, SQL, and Matplotlib.

The goal is to help businesses understand:
- Why customers leave
- Which customer segments are at higher risk
- How customer behavior impacts churn

---

## 🎯 Business Objectives
- Analyze customer churn trends
- Identify factors influencing customer attrition
- Understand customer behavior using SQL aggregations
- Visualize insights for data-driven decision-making

---

## 🛠️ Tech Stack
- **Python**
- **Pandas**
- **Matplotlib**
- **SQL**
- **CSV Data**

---

## 📂 Project Structure 

Customer_Churn_Analysis/
│
├── data/
│ ├── raw_customer_data.csv
│ └── cleaned_customer_data.csv
│
├── python/
│ ├── data_cleaning.py
│ ├── eda_analysis.py
│ └── visualization.py
│
├── sql/
│ └── churn_analysis.sql
│
└── README.md


> 📌 All scripts use **relative file paths**, ensuring the project runs correctly after cloning or downloading from GitHub.

---

## 📊 Dataset Description
The dataset contains customer-level information, including:
- Customer demographics
- Subscription tenure
- Monthly and total charges
- Contract type and payment method
- Churn status (Yes / No)

---

## ⚙️ Project Workflow

### 1️⃣ Data Cleaning
- Handled missing values
- Removed duplicate records
- Converted churn labels into numerical format
- Saved a cleaned dataset for analysis

### 2️⃣ Exploratory Data Analysis (EDA)
- Calculated overall churn rate
- Analyzed churn across contract types
- Compared tenure and pricing behavior
- Identified key churn drivers

### 3️⃣ SQL Analysis
- Used SQL aggregations (`COUNT`, `SUM`, `AVG`)
- Calculated churn rate by customer segments
- Compared the spending behavior of churned vs retained customers

### 4️⃣ Data Visualization
- Bar charts for churn distribution
- Box plots for pricing vs churn
- Tenure comparison between churned and retained customers

---

## 📈 Key Insights
- Customers on **month-to-month contracts** show higher churn rates
- **Higher monthly charges** are associated with increased churn
- Customers with **shorter tenure** are more likely to leave

---

## ✅ Conclusion
This project demonstrates a real-world **customer churn analysis workflow** using Python and SQL.  
It highlights how data analytics can help businesses identify churn risks early and improve customer retention strategies.

---

## 🚀 How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/your-username/Customer_Churn_Analysis.git

2. Navigate to the Python directory and run scripts in order:
python data_cleaning.py
python eda_analysis.py
python visualization.py

👤 Author
Dibyajyoti Roy
Aspiring Data Analyst | Python | SQL | Data Analytics





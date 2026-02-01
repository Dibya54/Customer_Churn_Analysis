-- 1. Overall churn rate
SELECT
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers;

-- 2. Churn by contract type
SELECT
    contract_type,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(*), 2) AS churn_rate
FROM customers
GROUP BY contract_type;

-- 3. Monthly charges comparison
SELECT
    churn,
    ROUND(AVG(monthly_charges), 2) AS avg_monthly_charge
FROM customers
GROUP BY churn;

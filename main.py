import pandas as pd
import sqlite3

# Step 1: Load CSV
df = pd.read_csv("C:\\Users\\User\\OneDrive\\Desktop\\customer-churn\\Data\\Raw\\WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Step 2: Create / connect database
conn = sqlite3.connect('data/churn.db')

# Step 3: Store data into SQL table
df.to_sql('customers', conn, if_exists='replace', index=False)

print("Database created and data inserted successfully!")

# Step 4: Verify
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM customers")
print("Total rows in table:", cursor.fetchone())

# Step 5: Close connection
conn.close()
import sqlite3

conn = sqlite3.connect('data/churn.db')
cursor = conn.cursor()
query = """
SELECT
    Churn,
    COUNT(*) AS count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM customers), 2) AS pct
FROM customers
GROUP BY Churn;
"""

cursor.execute(query)

results = cursor.fetchall()

for row in results:
    print(row)
    query = """
SELECT
    Contract,
    COUNT(*) AS total,
    SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) AS churned,
    ROUND(100.0 * SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END)
          / COUNT(*), 2) AS churn_rate
FROM customers
GROUP BY Contract
ORDER BY churn_rate DESC;
"""

cursor.execute(query)

for row in cursor.fetchall():
    print(row)

create_view_query = """
CREATE VIEW IF NOT EXISTS churn_clean AS
SELECT *,
       CAST(TotalCharges AS FLOAT) AS TotalCharges_num
FROM customers
WHERE TotalCharges IS NOT NULL
  AND TRIM(TotalCharges) != '';
"""

cursor.execute(create_view_query)
conn.commit()
conn.close()
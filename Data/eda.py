import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("C:\\Users\\User\\OneDrive\\Desktop\\customer-churn\\Data\\Raw\\WA_Fn-UseC_-Telco-Customer-Churn.csv")

print("Data loaded successfully!")
print(df.head())
# Convert to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Remove invalid rows
df.dropna(subset=['TotalCharges'], inplace=True)

print("After cleaning:", df.shape)
print("\nData types:\n", df.dtypes)

print("\nMissing values:\n", df.isnull().sum())

print("\nChurn distribution:\n", df['Churn'].value_counts(normalize=True))
df['Churn'].value_counts().plot(
    kind='bar',
    title='Churn distribution',
    color=['#1D9E75','#D85A30']
)

plt.tight_layout()
plt.savefig('plots/churn_dist.png')
plt.show()
#churn by contract type
contract_churn = df.groupby('Contract')['Churn'].apply(
    lambda x: (x == 'Yes').mean() * 100
).reset_index()

contract_churn.columns = ['Contract', 'Churn_Rate']

sns.barplot(data=contract_churn, x='Contract', y='Churn_Rate', palette='Set2')
plt.title('Churn rate by contract type')
plt.show()
#scatter plot of tenure vs monthly charges colored by churn
sns.scatterplot(
    data=df,
    x='tenure',
    y='MonthlyCharges',
    hue='Churn',
    alpha=0.5
)
#correlation heatmap of numeric features
plt.title('Tenure vs Monthly Charges')
plt.show()

num_cols = ['tenure','MonthlyCharges','TotalCharges']
df_num = df[num_cols].copy()

df_num['Churn'] = (df['Churn'] == 'Yes').astype(int)

sns.heatmap(df_num.corr(), annot=True, fmt='.2f', cmap='coolwarm')
plt.show()
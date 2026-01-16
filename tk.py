import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Refined_TK_data ver 2.csv')
df.head()
def clean_value(x):
    if pd.isna(x): return 0
    x = str(x).replace(',', '').replace('Rs.', '').strip()
    try:
        return float(x)
    except:
        return 0

df['Assessed Value'] = df['Assessed Value'].apply(clean_value)
df['Retention Cost'] = df['Retention Cost'].apply(clean_value)

total_value = df['Assessed Value'].sum()
total_retention = df['Retention Cost'].sum()
loss_to_pakistan = total_value - total_retention

print(f"💰 Total Assessed Value: Rs. {total_value:,.0f}")
print(f"💸 Total Retention Cost Paid: Rs. {total_retention:,.0f}")
print(f"⚠️ Estimated Loss to Pakistan: Rs. {loss_to_pakistan:,.0f}")

top_recipients = (
    df.groupby('Name of Recipient')['Assessed Value']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))
sns.barplot(x=top_recipients.values, y=top_recipients.index, palette='viridis')
plt.title("🏆 Top 10 Recipients by Total Gift Value")
plt.xlabel("Total Assessed Value (Rs.)")
plt.ylabel("Recipient")
plt.show()

top_categories = df['Item Category'].value_counts().head(10)

plt.figure(figsize=(8,5))
sns.barplot(x=top_categories.values, y=top_categories.index, palette='coolwarm')
plt.title("🎁 Most Common Gift Categories")
plt.xlabel("Number of Gifts")
plt.ylabel("Category")
plt.show()

retained_counts = df['Retained'].value_counts()

plt.figure(figsize=(6,4))
sns.barplot(x=retained_counts.index, y=retained_counts.values, palette='Set2')
plt.title("Retention Status")
plt.ylabel("Count")
plt.show()

retained_group = (
    df.groupby('Retained')[['Assessed Value', 'Retention Cost']]
    .sum()
)

retained_group.plot(kind='bar', figsize=(8,5), color=['#f39c12', '#27ae60'])
plt.title("💰 Financial Breakdown by Retention Status")
plt.ylabel("Amount (Rs.)")
plt.show()

retained_items = df[df['Retained'].str.lower() == 'yes']
top_retained = retained_items.sort_values(by='Assessed Value', ascending=False).head(10)

top_retained[['Name of Recipient', 'Detail of Gifts', 'Assessed Value', 'Retention Cost']]

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Year'] = df['Date'].dt.year

yearly_value = df.groupby('Year')['Assessed Value'].sum().dropna()

plt.figure(figsize=(10,5))
sns.lineplot(x=yearly_value.index, y=yearly_value.values, marker='o')
plt.title("📈 Total Assessed Value Over the Years")
plt.ylabel("Total Value (Rs.)")
plt.xlabel("Year")
plt.show()

print("🏁 --- Summary ---")
print(f"Total Gifts: {len(df)}")
print(f"Total Assessed Value: Rs. {total_value:,.0f}")
print(f"Total Retention Paid: Rs. {total_retention:,.0f}")
print(f"Estimated Loss: Rs. {loss_to_pakistan:,.0f}")
print(f"Most Expensive Recipient: {top_recipients.index[0]}")

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

df_model = df.dropna(subset=['Assessed Value', 'Retention Cost', 'Item Category'])
le = LabelEncoder()
df_model['Item Category Enc'] = le.fit_transform(df_model['Item Category'])

X = df_model[['Assessed Value', 'Item Category Enc']]
y = df_model['Retention Cost']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)

print("🔮 R² Score:", model.score(X_test, y_test))

df.to_excel("tosha_analysis_results.xlsx", index=False)
df[df["Name of Recipient"].str.contains("Imran", case=False)]
df.sort_values("Assessed Value", ascending=False).head(10)

import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/expenses.csv")

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month

# Category-wise spending
category_spending = df.groupby('Category')['Amount'].sum()

print("Category-wise Spending:")
print(category_spending)

# Plot
category_spending.plot(kind='bar', title='Spending by Category')
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()

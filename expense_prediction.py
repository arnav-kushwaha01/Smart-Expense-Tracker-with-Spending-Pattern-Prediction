import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Load data
df = pd.read_csv("data/expenses.csv")
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month

# Monthly total
monthly_expense = df.groupby('Month')['Amount'].sum().reset_index()

X = monthly_expense[['Month']]
y = monthly_expense['Amount']

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict next month
next_month = np.array([[monthly_expense['Month'].max() + 1]])
prediction = model.predict(next_month)

print("Predicted expense for next month:", round(prediction[0], 2))

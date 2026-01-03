print("STARTING DATA VISUALIZATION")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales_data.csv")

# Line Chart
plt.figure()
plt.plot(df["Month"], df["Sales"])
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Bar Chart
plt.figure()
plt.bar(df["Month"], df["Sales"])
plt.title("Monthly Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# Scatter Plot
plt.figure()
plt.scatter(df["Month"], df["Sales"])
plt.title("Sales Distribution")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

print("DATA VISUALIZATION COMPLETED")

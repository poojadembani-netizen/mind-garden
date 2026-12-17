"""E-commerce sales analysis - sample data only, not real company data.
Skills: pandas cleaning, grouping, charts. Based on e-commerce support experience.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Sample data created for learning
data = [
    ["2026-01-05","Home","Kitchen",24,18.99],
    ["2026-01-12","Beauty","Skincare",31,14.50],
    ["2026-02-03","Home","Kitchen",28,18.99],
    ["2026-02-14","Beauty","Skincare",40,14.50],
    ["2026-03-02","Home","Decor",19,22.00],
    ["2026-03-18","Beauty","Hair",26,12.75],
    ["2026-04-06","Home","Kitchen",35,18.99],
    ["2026-04-20","Beauty","Skincare",38,14.50],
]
df = pd.DataFrame(data, columns=["date","category","product","orders","price"])
df["date"] = pd.to_datetime(df["date"])
df["revenue"] = df["orders"] * df["price"]
df["month"] = df["date"].dt.to_period("M").astype(str)

print(df)
print("\nRevenue by category")
print(df.groupby("category")["revenue"].sum())
print("\nRevenue by month")
print(df.groupby("month")["revenue"].sum())

df.groupby("category")["revenue"].sum().plot(kind="bar", title="Revenue by Category (sample data)")
plt.ylabel("Revenue ($)")
plt.tight_layout(); plt.savefig("revenue_by_category.png"); plt.close()

df.groupby("month")["revenue"].sum().plot(kind="line", marker="o", title="Monthly Revenue (sample data)")
plt.ylabel("Revenue ($)")
plt.tight_layout(); plt.savefig("monthly_revenue.png"); plt.close()
print("Charts saved.")

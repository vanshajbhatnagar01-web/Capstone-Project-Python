


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


sales_data = pd.read_csv("dataset/cleaned_sales.csv")


sales_data["Date"] = pd.to_datetime(sales_data["Date"])


sns.set_style("whitegrid")


os.makedirs("visualizations", exist_ok=True)



plt.figure(figsize=(10, 6))

product_sales = sales_data.groupby("Product line")["Total"].sum()
product_sales = product_sales.sort_values(ascending=False)

sns.barplot(x=product_sales.index, y=product_sales.values)

plt.title("Revenue by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig("visualizations/product_line_revenue.png")
plt.show()
plt.close()



plt.figure(figsize=(8, 5))

branch_sales = sales_data.groupby("Branch")["Total"].sum()

sns.barplot(x=branch_sales.index, y=branch_sales.values)

plt.title("Branch-wise Revenue")
plt.xlabel("Branch")
plt.ylabel("Total Revenue")
plt.tight_layout()

plt.savefig("visualizations/branch_revenue.png")
plt.show()
plt.close()



plt.figure(figsize=(7, 7))

payment_counts = sales_data["Payment"].value_counts()

plt.pie(
    payment_counts.values,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Payment Method Distribution")
plt.tight_layout()

plt.savefig("visualizations/payment_methods.png")
plt.show()
plt.close()



plt.figure(figsize=(8, 5))

customer_sales = sales_data.groupby("Customer type")["Total"].sum()

sns.barplot(x=customer_sales.index, y=customer_sales.values)

plt.title("Revenue by Customer Type")
plt.xlabel("Customer Type")
plt.ylabel("Total Revenue")
plt.tight_layout()

plt.savefig("visualizations/customer_type_revenue.png")
plt.show()
plt.close()



plt.figure(figsize=(12, 5))

daily_sales = sales_data.groupby("Date")["Total"].sum()

plt.plot(daily_sales.index, daily_sales.values, marker="o")

plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visualizations/daily_sales_trend.png")
plt.show()
plt.close()



plt.figure(figsize=(8, 5))

sns.histplot(sales_data["Rating"], bins=10, kde=True)

plt.title("Customer Rating Distribution")
plt.xlabel("Customer Rating")
plt.ylabel("Number of Transactions")
plt.tight_layout()

plt.savefig("visualizations/customer_rating_distribution.png")
plt.show()
plt.close()


print("\nAll six visualizations created successfully!")

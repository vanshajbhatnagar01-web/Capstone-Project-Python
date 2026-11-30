

import pandas as pd


sales_data = pd.read_csv("dataset/cleaned_sales.csv")


sales_data["Date"] = pd.to_datetime(sales_data["Date"])


total_revenue = sales_data["Total"].sum()
total_quantity = sales_data["Quantity"].sum()
total_transactions = sales_data["Invoice ID"].nunique()
average_sales = sales_data["Total"].mean()

print("\n========== OVERALL SALES ANALYSIS ==========")

print("Total Revenue:", round(total_revenue, 2))
print("Total Quantity Sold:", total_quantity)
print("Total Transactions:", total_transactions)
print("Average Transaction Value:", round(average_sales, 2))



print("\n========== PRODUCT LINE ANALYSIS ==========")

product_sales = sales_data.groupby("Product line")["Total"].sum()

print(product_sales.sort_values(ascending=False))



print("\n========== BRANCH-WISE SALES ==========")

branch_sales = sales_data.groupby("Branch")["Total"].sum()

print(branch_sales.sort_values(ascending=False))



print("\n========== CUSTOMER TYPE ANALYSIS ==========")

customer_analysis = sales_data.groupby("Customer type").agg(
    Total_Revenue=("Total", "sum"),
    Total_Transactions=("Invoice ID", "nunique")
)

print(customer_analysis)



print("\n========== PAYMENT METHOD ANALYSIS ==========")

payment_analysis = sales_data["Payment"].value_counts()

print(payment_analysis)



print("\n========== CUSTOMER RATING ANALYSIS ==========")

average_rating = sales_data["Rating"].mean()

print("Average Customer Rating:", round(average_rating, 2))


print("\nEDA completed successfully!")

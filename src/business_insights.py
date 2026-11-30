


import pandas as pd


sales_data = pd.read_csv("dataset/cleaned_sales.csv")


total_revenue = sales_data["Total"].sum()
total_quantity = sales_data["Quantity"].sum()
average_rating = sales_data["Rating"].mean()


product_sales = sales_data.groupby("Product line")["Total"].sum()
best_product = product_sales.idxmax()
lowest_product = product_sales.idxmin()


branch_sales = sales_data.groupby("Branch")["Total"].sum()
best_branch = branch_sales.idxmax()


payment_counts = sales_data["Payment"].value_counts()
popular_payment = payment_counts.idxmax()


customer_sales = sales_data.groupby("Customer type")["Total"].sum()
best_customer_type = customer_sales.idxmax()


print("\n========== BUSINESS INSIGHTS ==========")

print("\n1. Overall Performance")
print("Total Revenue:", round(total_revenue, 2))
print("Total Quantity Sold:", total_quantity)
print("Average Customer Rating:", round(average_rating, 2))

print("\n2. Product Performance")
print("Highest Revenue Product Line:", best_product)
print("Lowest Revenue Product Line:", lowest_product)

print("\n3. Branch Performance")
print("Best Performing Branch:", best_branch)

print("\n4. Payment Analysis")
print("Most Popular Payment Method:", popular_payment)

print("\n5. Customer Analysis")
print("Highest Revenue Customer Type:", best_customer_type)


print("\n========== BUSINESS RECOMMENDATIONS ==========")

print("1. Focus on maintaining stock for the best-selling product line.")
print("2. Investigate why the lowest-performing product line generates less revenue.")
print("3. Study the best-performing branch and learn from its practices.")
print("4. Continue supporting popular payment methods.")
print("5. Improve customer satisfaction through better service.")

print("\nBusiness insights generated successfully!")

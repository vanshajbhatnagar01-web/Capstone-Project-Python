


import pandas as pd


file_path = "dataset/supermarket_sales.csv"

sales_data = pd.read_csv(file_path)


print("\nMISSING VALUES")
print(sales_data.isnull().sum())


print("\nDUPLICATE RECORDS")
print(sales_data.duplicated().sum())


print("\nDATA TYPES BEFORE CLEANING")
print(sales_data.dtypes)


sales_data["Date"] = pd.to_datetime(
    sales_data["Date"],
    format="%m/%d/%Y",
    errors="coerce"
)


sales_data["Time"] = pd.to_datetime(
    sales_data["Time"],
    format="%H:%M",
    errors="coerce"
).dt.time


sales_data = sales_data.drop_duplicates()


print("\nDATA TYPES AFTER CLEANING")
print(sales_data.dtypes)


print("\nMISSING VALUES AFTER CLEANING")
print(sales_data.isnull().sum())


sales_data.to_csv(
    "dataset/cleaned_sales.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

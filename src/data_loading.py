


import pandas as pd

file_path = "dataset/supermarket_sales.csv"

sales_data = pd.read_csv(file_path)

print("\nFIRST FIVE RECORDS")
print(sales_data.head())

print("\nDATASET SHAPE")
print(sales_data.shape)

print("\nCOLUMN NAMES")
print(sales_data.columns)

print("\nDATASET INFORMATION")
sales_data.info()

print("\nSTATISTICAL SUMMARY")
print(sales_data.describe())

print("\nDataset loaded successfully!")

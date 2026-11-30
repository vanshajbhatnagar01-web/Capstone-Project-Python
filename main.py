

import runpy

print("\n====================================")
print("   SUPERMARKET SALES ANALYSIS")
print("====================================")


print("\nSTEP 1: LOADING DATASET")
runpy.run_path("src/data_loading.py")


print("\nSTEP 2: DATA CLEANING")
runpy.run_path("src/data_cleaning.py")


print("\nSTEP 3: EXPLORATORY DATA ANALYSIS")
runpy.run_path("src/exploratory_analysis.py")


print("\nSTEP 4: DATA VISUALIZATION")
runpy.run_path("src/visualization.py")


print("\nSTEP 5: BUSINESS INSIGHTS")
runpy.run_path("src/business_insights.py")

print("\n====================================")
print("   PROJECT COMPLETED SUCCESSFULLY!")
print("====================================")

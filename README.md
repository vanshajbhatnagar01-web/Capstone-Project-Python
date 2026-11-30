# Supermarket Sales Analysis

## Project Overview
Supermarket Sales Analysis is a data analytics project developed using Python. The project analyses supermarket transaction data to understand sales performance, customer behaviour, product performance, branch performance and payment preferences.

The main objective is to convert raw supermarket data into meaningful business insights that can help improve business decisions.

## Objectives
- Analyse overall supermarket sales performance.
- Identify the highest and lowest revenue-generating product lines.
- Compare sales performance across branches.
- Understand customer purchasing behaviour.
- Analyse payment methods.
- Study customer ratings.
- Generate business insights and recommendations.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

## Dataset Information
The dataset contains 1,000 supermarket transactions and 17 columns.

Important columns include:
- Invoice ID
- Branch
- City
- Customer type
- Gender
- Product line
- Unit price
- Quantity
- Total
- Date
- Time
- Payment
- Gross income
- Rating

## Project Structure

```text
Supermarket-Sales-Analysis/
│
├── dataset/
│   ├── supermarket_sales.csv
│   └── cleaned_sales.csv
│
├── src/
│   ├── data_loading.py
│   ├── data_cleaning.py
│   ├── exploratory_analysis.py
│   ├── visualization.py
│   └── business_insights.py
│
├── visualizations/
│   ├── product_line_revenue.png
│   ├── branch_revenue.png
│   ├── payment_methods.png
│   ├── customer_type_revenue.png
│   ├── daily_sales_trend.png
│   └── customer_rating_distribution.png
│
├── reports/
│
├── main.py
├── requirements.txt
└── README.md
```

## Project Workflow

1. Dataset collection and loading using Pandas.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis (EDA).
4. Data visualization using Matplotlib and Seaborn.
5. Business insights generation.
6. Business recommendations.

## Key Findings

- Total revenue: 322,966.75
- Total quantity sold: 5,510
- Total transactions: 1,000
- Average customer rating: 6.97
- Highest revenue product line: Food and beverages
- Lowest revenue product line: Health and beauty
- Best performing branch: Branch C
- Most popular payment method: E-wallet
- Highest revenue customer type: Member

*Note: Monetary values are reported in the original dataset's currency.*

## Business Recommendations

1. Maintain sufficient stock of high-performing products.
2. Investigate the lower revenue performance of Health and beauty.
3. Study Branch C's performance to identify practices that could benefit other branches.
4. Continue supporting popular digital payment methods.
5. Improve customer satisfaction through better service and customer feedback analysis.

## How to Run the Project

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run data loading

```bash
python src/data_loading.py
```

### 3. Run data cleaning

```bash
python src/data_cleaning.py
```

### 4. Run exploratory analysis

```bash
python src/exploratory_analysis.py
```

### 5. Generate visualizations

```bash
python src/visualization.py
```

### 6. Generate business insights

```bash
python src/business_insights.py
```

## Conclusion

This project demonstrates how Python-based data analytics can be used to analyse supermarket transactions, identify business trends and generate useful recommendations. It provides a foundation for making data-driven business decisions.

## Future Scope

- Sales forecasting using machine learning.
- Customer segmentation.
- Product recommendation analysis.
- More advanced customer behaviour analysis.
- Interactive dashboards.

## Author
Developed as a college capstone project.
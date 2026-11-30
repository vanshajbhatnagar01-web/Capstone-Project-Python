# SUPERMARKET SALES ANALYSIS
## Final Capstone Project Report

### 1. Introduction

Supermarket Sales Analysis is a Python-based data analytics project designed to examine supermarket transaction data and identify meaningful business insights.

The project focuses on understanding sales performance, customer purchasing behaviour, product category performance, branch performance and payment preferences.

The purpose is to transform raw transaction data into useful information that can support better business decisions.

### 2. Problem Statement

Supermarkets generate large amounts of transaction data. However, without proper analysis, it can be difficult to identify which products generate the highest revenue, which branches perform better, what payment methods customers prefer and where improvements are needed.

This project uses Python data analytics libraries to examine supermarket sales data and generate meaningful insights.

### 3. Objectives

- Analyse overall supermarket sales performance.
- Identify the highest and lowest revenue-generating product categories.
- Compare sales across different branches.
- Understand customer purchasing behaviour.
- Analyse customer payment preferences.
- Examine customer ratings.
- Generate business insights and recommendations.

### 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading, cleaning and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| VS Code | Development environment |

### 5. Dataset Description

The project uses a public educational supermarket sales dataset.

- Total records: 1,000
- Total columns: 17
- Each record represents a supermarket transaction.

Important attributes include:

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

### 6. Methodology

The project was completed through the following stages:

**Stage 1: Data Loading**

The dataset was loaded using Pandas and examined using functions such as `head()`, `shape()`, `info()` and `describe()`.

**Stage 2: Data Cleaning**

The dataset was checked for missing values and duplicate records. Date and time fields were converted into appropriate formats.

Results:
- Missing values: 0
- Duplicate records: 0
- Records retained: 1,000

**Stage 3: Exploratory Data Analysis**

Pandas was used to analyse:
- Overall revenue and quantity sold.
- Product line performance.
- Branch-wise revenue.
- Customer type performance.
- Payment method distribution.
- Average customer rating.

**Stage 4: Data Visualization**

Matplotlib and Seaborn were used to create six visualizations:
1. Revenue by product line.
2. Branch-wise revenue.
3. Payment method distribution.
4. Revenue by customer type.
5. Daily sales trend.
6. Customer rating distribution.

**Stage 5: Business Insights**

The analysis results were used to identify business strengths, areas for improvement and possible recommendations.

### 7. Results and Findings

| Metric | Result |
|---|---:|
| Total revenue | 322,966.75 |
| Total quantity sold | 5,510 |
| Total transactions | 1,000 |
| Average transaction value | 322.97 |
| Average customer rating | 6.97 / 10 |

**Product Performance**

- Food and beverages generated the highest revenue.
- Health and beauty generated the lowest revenue.

**Branch Performance**

- Branch C generated the highest revenue.
- Branches A and B had nearly equal revenue.

**Customer Analysis**

- Members generated higher revenue than normal customers.
- Members accounted for 501 transactions, compared with 499 normal customer transactions.

**Payment Analysis**

- E-wallet was the most frequently used payment method.
- Cash was a close second.
- Credit card was the third most frequently used method.

### 8. Business Recommendations

1. Maintain sufficient inventory for high-performing product categories.
2. Investigate the sales performance of Health and beauty to identify possible improvement opportunities.
3. Study Branch C's performance to identify practices that may benefit other branches.
4. Continue supporting popular payment methods, including e-wallets and cash.
5. Analyse customer feedback and ratings to identify opportunities to improve customer satisfaction.

### 9. Limitations

- The project uses a dataset containing 1,000 transactions, so findings may not represent every supermarket.
- The analysis describes the available historical data and does not establish the causes of sales differences.
- The project does not currently include machine learning-based sales forecasting.
- The recommendations are based on the patterns observed in this dataset.

### 10. Future Scope

The project can be extended through:

- Sales forecasting using machine learning.
- Customer segmentation.
- Product recommendation systems.
- Advanced customer behaviour analysis.
- Interactive business dashboards.
- Automated sales reporting.

### 11. Conclusion

Supermarket Sales Analysis demonstrates how Python can be used to transform raw transaction data into meaningful business insights.

Through data loading, cleaning, exploratory analysis and visualization, the project identified important patterns in product performance, branch revenue, customer types, payment preferences and customer ratings.

The findings provide a foundation for data-driven business decisions and demonstrate the practical application of Python in data analytics.

### 12. References

- Public supermarket sales educational dataset.
- Python documentation: https://docs.python.org/3/
- Pandas documentation: https://pandas.pydata.org/docs/
- Matplotlib documentation: https://matplotlib.org/stable/
- Seaborn documentation: https://seaborn.pydata.org/
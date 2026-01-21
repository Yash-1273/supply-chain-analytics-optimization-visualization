# Enhancing Supply Chain Efficiency through Data Optimization

## Project Overview

This project focuses on solving various business problems related to supply chain management using **SQL queries, data analytics, and data visualization**. The dataset represents an e-commerce platform's supply chain operations, including transactions, orders, customer details, and shipment data.

## 🎯 Key Features

- **SQL-based Analysis**: Comprehensive SQL queries for data extraction and analysis
- **Python Data Analytics**: Advanced analytics using pandas, numpy, and scipy
- **Interactive Visualizations**: Beautiful graphs and charts using matplotlib, seaborn, and plotly
- **Jupyter Notebook**: Interactive analysis environment
- **Automated Reports**: Generate comprehensive analysis reports

## 📊 Sample Visualizations

<div align="center">

### Transaction Analysis
![Transaction Types](output/charts/1_transaction_types_bar.png)

### Customer Insights
![Top Customers](output/charts/2_top_customers.png)

### Shipping & Department Efficiency
![Shipping Heatmap](output/charts/3_shipping_department_heatmap.png)

</div>

> **💡 Tip**: Run `python supply_chain_analytics.py` to generate all visualizations. See the [Visualization Gallery](#-visualization-gallery) section below for more examples.

## Problem Statement

The primary goal is to leverage **data analytics and visualization** to optimize e-commerce operations and enhance customer experience. By addressing key business questions through comprehensive data analysis, we aim to overcome challenges such as:

- Fragmented data
- Real-time decision-making needs
- Demand forecasting inaccuracies
- Logistics inefficiencies

## Objectives

1. **Transaction Analysis**: Identify and analyze the most common types of transactions, excluding fraudulent cases and specific cities
2. **Customer Segmentation**: Identify top customers based on completed orders to understand behavior and sales contributions
3. **Shipping and Department Efficiency**: Analyze shipping modes and departmental preferences
4. **Shipment Compliance**: Evaluate shipment delays against scheduled shipping days
5. **Order Cancellation Trends**: Calculate cancellation percentage by state to identify problem areas
6. **Sales Trends**: Analyze sales patterns over time
7. **Product Performance**: Identify top-performing products

## Dataset

The dataset includes:
- **Transactions**: DEBIT, TRANSFER, PAYMENT, CASH
- **Orders**: Status, shipment details, customer information
- **Customers**: IDs, names, cities, states, segments
- **Products**: Product details, categories, departments, prices
- **Shipments**: Modes, scheduled vs. actual shipping days, cancellation reasons

## 📁 Project Structure

```
├── supply_db.sql                    # Database schema and data
├── Supply_chain_base.sql            # SQL queries for business problems
├── config.py                        # Database configuration
├── database_connection.py          # Database connection module
├── supply_chain_analytics.py       # Main analytics script with visualizations
├── Supply_Chain_Analysis.ipynb     # Jupyter notebook for interactive analysis
├── requirements.txt                 # Python dependencies
├── output/                          # Generated outputs
│   ├── charts/                     # All visualization charts
│   └── reports/                    # Analysis reports
└── README.md                        # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/supply-chain-data-analysis.git
   cd supply-chain-data-analysis
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL database**:
   - Import the database schema:
     ```sql
     source supply_db.sql;
     ```
   - Or run it in your MySQL client

4. **Configure database connection**:
   - Open `config.py`
   - Update database credentials:
     ```python
     DB_CONFIG = {
         'host': 'localhost',
         'user': 'your_username',
         'password': 'your_password',
         'database': 'supply_db',
         'port': 3306
     }
     ```

5. **Run the analytics**:
   ```bash
   python supply_chain_analytics.py
   ```

6. **Or use Jupyter Notebook** for interactive analysis:
   ```bash
   jupyter notebook Supply_Chain_Analysis.ipynb
   ```

## 📊 Visualizations Generated

The analytics script generates the following visualizations:

1. **Transaction Types Analysis**
   - Bar chart showing order count by transaction type
   - Pie chart showing distribution
   - Interactive Plotly chart

2. **Top Customers Analysis**
   - Horizontal bar charts for top customers by orders and sales
   - Interactive scatter plot (Orders vs Sales)

3. **Shipping & Department Analysis**
   - Heatmap showing orders by shipping mode and department
   - Grouped bar chart

4. **Shipment Compliance Analysis**
   - Bar chart showing compliance distribution
   - Delayed orders by shipping mode
   - Pie chart for compliance categories

5. **Order Cancellation Analysis**
   - Top states by cancellation percentage
   - Cancelled vs Total orders comparison

6. **Additional Analyses**
   - Monthly sales trends
   - Top products by sales

All charts are saved in `output/charts/` directory.

## 📈 Visualization Gallery

Here are some examples of the visualizations generated by the analytics script:

### Transaction Types Analysis
![Transaction Types Bar Chart](output/charts/1_transaction_types_bar.png)
*Bar chart showing order count by transaction type*

![Transaction Types Pie Chart](output/charts/1_transaction_types_pie.png)
*Pie chart showing transaction type distribution*

### Top Customers Analysis
![Top Customers](output/charts/2_top_customers.png)
*Top customers by completed orders and total sales*

### Shipping & Department Analysis
![Shipping Department Heatmap](output/charts/3_shipping_department_heatmap.png)
*Heatmap showing orders by shipping mode and department*

![Shipping Department Bar Chart](output/charts/3_shipping_department_bar.png)
*Grouped bar chart for shipping modes across departments*

### Shipment Compliance Analysis
![Shipment Compliance](output/charts/4_shipment_compliance.png)
*Shipment compliance distribution*

![Delayed Orders](output/charts/4_delayed_orders.png)
*Delayed orders by shipping mode*

### Order Cancellation Analysis
![Cancellation by State](output/charts/5_cancellation_by_state.png)
*Top states by order cancellation percentage*

![Cancelled vs Total Orders](output/charts/5_cancelled_vs_total.png)
*Comparison of cancelled vs total orders by state*

### Sales Trends & Product Performance
![Sales Trends](output/charts/6_sales_trends.png)
*Monthly sales trend over time*

![Top Products](output/charts/7_top_products.png)
*Top products by total sales*

> **Note**: These images will be generated automatically when you run `python supply_chain_analytics.py`. The paths shown above are relative to the project root. If images don't appear, ensure you've run the analytics script first.

## 🔍 Business Problems Addressed

1. **Transaction Analysis**: Identify most common transaction types (excluding Sangli, Srinagar, and fraud cases)
2. **Customer Insights**: Top customers by completed orders with sales details
3. **Shipping & Department**: Order counts by shipping mode and department (40+ completed orders)
4. **Shipment Compliance**: Classification and delay analysis by shipping mode
5. **Order Cancellation**: Cancellation percentage by state, ranked

## 💡 Key Insights

- **Popular Transaction Types**: DEBIT transactions are most common
- **Top Customers**: Key customers identified with significant sales contributions
- **Shipping Preferences**: Standard Class is the preferred shipping method
- **Shipment Delays**: Shipping modes with highest delays identified
- **Cancellation Trends**: States with higher cancellation rates identified

## 🛠️ Technologies Used

- **SQL**: MySQL for database management and querying
- **Python**: Data analysis and processing
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Matplotlib**: Static visualizations
- **Seaborn**: Statistical visualizations
- **Plotly**: Interactive visualizations
- **Jupyter**: Interactive notebook environment
- **SQLAlchemy**: Database connectivity

## 📈 Adding Your Own Analysis

You can extend the project by:

1. **Adding new analysis functions** in `supply_chain_analytics.py`
2. **Creating custom visualizations** in the Jupyter notebook
3. **Modifying SQL queries** in `Supply_chain_base.sql`
4. **Adding new metrics** and KPIs

Example: Add a new analysis function:
```python
def analyze_custom_metric(self):
    # Your custom analysis code here
    pass
```

## 📝 Output Files

After running the analysis, you'll find:

- **Charts**: PNG images and HTML interactive charts in `output/charts/`
- **Reports**: Text reports in `output/reports/`
- **Summary**: Comprehensive summary report with key metrics

## 🤝 Contributing

Feel free to add your own analyses and visualizations! This project is designed to be extensible.

## 📄 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

This project demonstrates how SQL, Python, and data visualization can be combined to provide actionable insights for supply chain optimization.

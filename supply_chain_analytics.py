"""
Supply Chain Data Analytics and Visualization
Comprehensive analysis with graphs and insights
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from datetime import datetime
from database_connection import get_db_connection
from config import PLOT_STYLE, FIGURE_SIZE, DPI, COLOR_PALETTE, OUTPUT_DIR, CHARTS_DIR, REPORTS_DIR

# Set style
plt.style.use(PLOT_STYLE)
sns.set_palette(COLOR_PALETTE)

# Create output directories
os.makedirs(CHARTS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)


class SupplyChainAnalytics:
    """Main analytics class for supply chain data analysis"""
    
    def __init__(self, db_connection):
        self.db = db_connection
        self.df_orders = None
        self.df_customers = None
        self.df_products = None
        self.df_order_items = None
        self.df_departments = None
        self.df_categories = None
        self.merged_data = None
        
    def load_data(self):
        """Load all tables from database"""
        print("\n" + "="*60)
        print("Loading Data from Database...")
        print("="*60)
        
        try:
            self.df_orders = self.db.execute_query("SELECT * FROM orders")
            self.df_customers = self.db.execute_query("SELECT * FROM customer_info")
            self.df_products = self.db.execute_query("SELECT * FROM product_info")
            self.df_order_items = self.db.execute_query("SELECT * FROM ordered_items")
            self.df_departments = self.db.execute_query("SELECT * FROM department")
            self.df_categories = self.db.execute_query("SELECT * FROM category")
            
            print(f"✓ Orders: {len(self.df_orders)} records")
            print(f"✓ Customers: {len(self.df_customers)} records")
            print(f"✓ Products: {len(self.df_products)} records")
            print(f"✓ Order Items: {len(self.df_order_items)} records")
            print(f"✓ Departments: {len(self.df_departments)} records")
            print(f"✓ Categories: {len(self.df_categories)} records")
            
            # Create merged dataset for comprehensive analysis
            self._create_merged_dataset()
            return True
        except Exception as e:
            print(f"✗ Error loading data: {e}")
            return False
    
    def _create_merged_dataset(self):
        """Create comprehensive merged dataset"""
        # Merge order items with products
        df_temp = self.df_order_items.merge(
            self.df_products, 
            left_on='Item_Id', 
            right_on='Product_Id', 
            how='left'
        )
        
        # Merge with departments
        df_temp = df_temp.merge(
            self.df_departments,
            left_on='Department_Id',
            right_on='Id',
            how='left',
            suffixes=('', '_dept')
        )
        
        # Merge with orders
        df_temp = df_temp.merge(
            self.df_orders,
            on='Order_Id',
            how='left'
        )
        
        # Merge with customers
        self.merged_data = df_temp.merge(
            self.df_customers,
            left_on='Customer_Id',
            right_on='Id',
            how='left',
            suffixes=('', '_cust')
        )
        
        print(f"✓ Merged dataset created: {len(self.merged_data)} records")
    
    # ==================== ANALYSIS 1: TRANSACTION ANALYSIS ====================
    def analyze_transactions(self):
        """Analyze transaction types with visualizations"""
        print("\n" + "="*60)
        print("ANALYSIS 1: Transaction Type Analysis")
        print("="*60)
        
        # Query from Supply_chain_base.sql
        query = """
        SELECT 
            Type,
            COUNT(Order_Id) AS Orders
        FROM 
            Orders
        WHERE 
            Order_City NOT IN ('Sangli', 'Srinagar')
            AND Order_Status != 'SUSPECTED_FRAUD'
        GROUP BY 
            Type
        ORDER BY 
            Orders DESC
        """
        
        df_transactions = self.db.execute_query(query)
        
        if df_transactions is None or len(df_transactions) == 0:
            print("No transaction data found")
            return
        
        print("\nTransaction Summary:")
        print(df_transactions.to_string(index=False))
        
        # Visualization 1: Bar Chart
        plt.figure(figsize=(10, 6))
        bars = plt.bar(df_transactions['Type'], df_transactions['Orders'], 
                      color=sns.color_palette(COLOR_PALETTE, len(df_transactions)))
        plt.title('Transaction Types by Order Count', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Transaction Type', fontsize=12)
        plt.ylabel('Number of Orders', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/1_transaction_types_bar.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/1_transaction_types_bar.png")
        plt.close()
        
        # Visualization 2: Pie Chart
        plt.figure(figsize=(10, 8))
        colors = sns.color_palette(COLOR_PALETTE, len(df_transactions))
        plt.pie(df_transactions['Orders'], labels=df_transactions['Type'], 
               autopct='%1.1f%%', startangle=90, colors=colors,
               textprops={'fontsize': 11, 'fontweight': 'bold'})
        plt.title('Transaction Types Distribution', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/1_transaction_types_pie.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/1_transaction_types_pie.png")
        plt.close()
        
        # Interactive Plotly Chart
        fig = px.bar(df_transactions, x='Type', y='Orders',
                    title='Transaction Types Analysis',
                    labels={'Type': 'Transaction Type', 'Orders': 'Number of Orders'},
                    color='Orders', color_continuous_scale='Blues')
        fig.update_layout(title_font_size=16, title_x=0.5)
        fig.write_html(f'{CHARTS_DIR}/1_transaction_types_interactive.html')
        print(f"✓ Saved: {CHARTS_DIR}/1_transaction_types_interactive.html")
        
        return df_transactions
    
    # ==================== ANALYSIS 2: TOP CUSTOMERS ====================
    def analyze_top_customers(self, top_n=10):
        """Analyze top customers with visualizations"""
        print("\n" + "="*60)
        print(f"ANALYSIS 2: Top {top_n} Customers Analysis")
        print("="*60)
        
        query = """
        SELECT 
            c.Id AS Customer_Id,
            c.First_Name AS Customer_First_Name,
            c.City AS Customer_City,
            c.State AS Customer_State,
            COUNT(distinct o.Order_Id) AS Completed_orders,
            SUM(oi.Sales) AS Total_Sales
        FROM 
            customer_info c 
        LEFT JOIN Orders o ON c.Id = o.Customer_Id
        LEFT JOIN ordered_items oi ON o.Order_Id = oi.Order_Id
        WHERE 
            o.Order_Status = 'Complete'
        GROUP BY 
            c.Id, c.First_Name, c.City, c.State
        ORDER BY completed_orders DESC, total_sales DESC
        LIMIT %s
        """ % top_n
        
        df_top_customers = self.db.execute_query(query)
        
        if df_top_customers is None or len(df_top_customers) == 0:
            print("No customer data found")
            return
        
        print("\nTop Customers Summary:")
        print(df_top_customers.to_string(index=False))
        
        # Visualization 1: Top Customers by Orders
        plt.figure(figsize=(14, 8))
        plt.subplot(2, 1, 1)
        bars = plt.barh(range(len(df_top_customers)), 
                       df_top_customers['Completed_orders'],
                       color=sns.color_palette(COLOR_PALETTE, len(df_top_customers)))
        plt.yticks(range(len(df_top_customers)), 
                  df_top_customers['Customer_First_Name'] + ' (' + df_top_customers['State'] + ')')
        plt.xlabel('Completed Orders', fontsize=12)
        plt.title(f'Top {top_n} Customers by Completed Orders', fontsize=14, fontweight='bold')
        plt.gca().invert_yaxis()
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            plt.text(width, bar.get_y() + bar.get_height()/2,
                    f'{int(width)}', ha='left', va='center', fontweight='bold')
        
        # Visualization 2: Top Customers by Sales
        plt.subplot(2, 1, 2)
        bars = plt.barh(range(len(df_top_customers)), 
                       df_top_customers['Total_Sales'],
                       color=sns.color_palette('viridis', len(df_top_customers)))
        plt.yticks(range(len(df_top_customers)), 
                  df_top_customers['Customer_First_Name'] + ' (' + df_top_customers['State'] + ')')
        plt.xlabel('Total Sales ($)', fontsize=12)
        plt.title(f'Top {top_n} Customers by Total Sales', fontsize=14, fontweight='bold')
        plt.gca().invert_yaxis()
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            plt.text(width, bar.get_y() + bar.get_height()/2,
                    f'${width:,.0f}', ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/2_top_customers.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/2_top_customers.png")
        plt.close()
        
        # Interactive Scatter Plot
        fig = px.scatter(df_top_customers, 
                        x='Completed_orders', 
                        y='Total_Sales',
                        size='Total_Sales',
                        color='Customer_State',
                        hover_data=['Customer_First_Name', 'Customer_City'],
                        title='Customer Performance: Orders vs Sales',
                        labels={'Completed_orders': 'Completed Orders', 
                               'Total_Sales': 'Total Sales ($)'})
        fig.update_layout(title_font_size=16, title_x=0.5)
        fig.write_html(f'{CHARTS_DIR}/2_top_customers_interactive.html')
        print(f"✓ Saved: {CHARTS_DIR}/2_top_customers_interactive.html")
        
        return df_top_customers
    
    # ==================== ANALYSIS 3: SHIPPING & DEPARTMENT ====================
    def analyze_shipping_departments(self):
        """Analyze shipping modes and departments"""
        print("\n" + "="*60)
        print("ANALYSIS 3: Shipping Mode & Department Analysis")
        print("="*60)
        
        query = """
        WITH joined_tables AS (
          SELECT o.Order_Id, o.Shipping_Mode, o.Order_Status, d.Name AS Department_Name
          FROM orders o
          JOIN ordered_items oi ON o.Order_Id = oi.Order_Id
          JOIN product_info pi ON oi.Item_Id = pi.Product_Id
          JOIN department d ON pi.Department_Id = d.Id
        ),
        filtered_orders AS (
          SELECT *
          FROM joined_tables
          WHERE Order_Status IN ('COMPLETE', 'CLOSED')
        ),
        department_orders AS (
          SELECT Department_Name, COUNT(DISTINCT Order_Id) AS Order_Count
          FROM filtered_orders
          GROUP BY Department_Name
        ),
        filtered_departments AS (
          SELECT Department_Name
          FROM department_orders
          WHERE Order_Count > 40
        )
        SELECT jt.Shipping_Mode, jt.Department_Name, COUNT(DISTINCT jt.Order_Id) AS Orders
        FROM joined_tables jt
        WHERE jt.Department_Name IN (SELECT Department_Name FROM filtered_departments)
        GROUP BY jt.Shipping_Mode, jt.Department_Name
        ORDER BY Orders DESC
        """
        
        df_shipping_dept = self.db.execute_query(query)
        
        if df_shipping_dept is None or len(df_shipping_dept) == 0:
            print("No shipping/department data found")
            return
        
        print("\nShipping & Department Summary:")
        print(df_shipping_dept.head(20).to_string(index=False))
        
        # Pivot table for heatmap
        pivot_data = df_shipping_dept.pivot_table(
            values='Orders', 
            index='Department_Name', 
            columns='Shipping_Mode', 
            fill_value=0
        )
        
        # Visualization 1: Heatmap
        plt.figure(figsize=(14, 10))
        sns.heatmap(pivot_data, annot=True, fmt='d', cmap='YlOrRd', 
                   cbar_kws={'label': 'Number of Orders'}, linewidths=0.5)
        plt.title('Orders by Shipping Mode and Department (Heatmap)', 
                 fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Shipping Mode', fontsize=12)
        plt.ylabel('Department Name', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.yticks(rotation=0)
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/3_shipping_department_heatmap.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/3_shipping_department_heatmap.png")
        plt.close()
        
        # Visualization 2: Grouped Bar Chart
        plt.figure(figsize=(16, 8))
        df_shipping_dept_pivot = df_shipping_dept.pivot(index='Department_Name', 
                                                       columns='Shipping_Mode', 
                                                       values='Orders').fillna(0)
        df_shipping_dept_pivot.plot(kind='bar', stacked=False, width=0.8, figsize=(16, 8))
        plt.title('Orders by Shipping Mode and Department', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Department Name', fontsize=12)
        plt.ylabel('Number of Orders', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.legend(title='Shipping Mode', bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/3_shipping_department_bar.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/3_shipping_department_bar.png")
        plt.close()
        
        return df_shipping_dept
    
    # ==================== ANALYSIS 4: SHIPMENT COMPLIANCE ====================
    def analyze_shipment_compliance(self):
        """Analyze shipment compliance and delays"""
        print("\n" + "="*60)
        print("ANALYSIS 4: Shipment Compliance Analysis")
        print("="*60)
        
        # Get shipment compliance data
        query = """
        SELECT *,
            CASE 
              WHEN Order_Status IN ('SUSPECTED_FRAUD', 'CANCELED') THEN 'Cancelled shipment'
              WHEN Real_Shipping_Days < Scheduled_Shipping_Days THEN 'Within schedule'
              WHEN Real_Shipping_Days = Scheduled_Shipping_Days THEN 'On time'
              WHEN Real_Shipping_Days - Scheduled_Shipping_Days <= 2 THEN 'Upto 2 days of delay'
              ELSE 'Beyond 2 days of delay'
            END AS Shipment_Compliance
        FROM orders
        """
        
        df_compliance = self.db.execute_query(query)
        
        if df_compliance is None or len(df_compliance) == 0:
            print("No compliance data found")
            return
        
        # Compliance summary
        compliance_summary = df_compliance['Shipment_Compliance'].value_counts()
        print("\nShipment Compliance Summary:")
        print(compliance_summary.to_string())
        
        # Delayed orders by shipping mode
        delayed_query = """
        WITH shipment_compliance AS (
          SELECT *,
            CASE 
              WHEN Order_Status IN ('SUSPECTED_FRAUD', 'CANCELED') THEN 'Cancelled shipment'
              WHEN Real_Shipping_Days < Scheduled_Shipping_Days THEN 'Within schedule'
              WHEN Real_Shipping_Days = Scheduled_Shipping_Days THEN 'On time'
              WHEN Real_Shipping_Days - Scheduled_Shipping_Days <= 2 THEN 'Upto 2 days of delay'
              ELSE 'Beyond 2 days of delay'
            END AS Shipment_Compliance
          FROM orders
        )
        SELECT Shipping_Mode, COUNT(*) AS Delayed_Orders
        FROM shipment_compliance
        WHERE Shipment_Compliance IN ('Upto 2 days of delay', 'Beyond 2 days of delay')
        GROUP BY Shipping_Mode
        ORDER BY Delayed_Orders DESC
        """
        
        df_delayed = self.db.execute_query(delayed_query)
        print("\nDelayed Orders by Shipping Mode:")
        print(df_delayed.to_string(index=False))
        
        # Visualization 1: Compliance Distribution
        plt.figure(figsize=(12, 8))
        colors = sns.color_palette(COLOR_PALETTE, len(compliance_summary))
        bars = plt.bar(range(len(compliance_summary)), compliance_summary.values, color=colors)
        plt.xticks(range(len(compliance_summary)), compliance_summary.index, rotation=45, ha='right')
        plt.ylabel('Number of Orders', fontsize=12)
        plt.title('Shipment Compliance Distribution', fontsize=16, fontweight='bold', pad=20)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/4_shipment_compliance.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/4_shipment_compliance.png")
        plt.close()
        
        # Visualization 2: Delayed Orders by Shipping Mode
        if df_delayed is not None and len(df_delayed) > 0:
            plt.figure(figsize=(10, 6))
            bars = plt.bar(df_delayed['Shipping_Mode'], df_delayed['Delayed_Orders'],
                          color=sns.color_palette('Reds', len(df_delayed)))
            plt.title('Delayed Orders by Shipping Mode', fontsize=16, fontweight='bold', pad=20)
            plt.xlabel('Shipping Mode', fontsize=12)
            plt.ylabel('Number of Delayed Orders', fontsize=12)
            plt.xticks(rotation=45, ha='right')
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}', ha='center', va='bottom', fontweight='bold')
            
            plt.tight_layout()
            plt.savefig(f'{CHARTS_DIR}/4_delayed_orders.png', dpi=DPI, bbox_inches='tight')
            print(f"✓ Saved: {CHARTS_DIR}/4_delayed_orders.png")
            plt.close()
        
        # Visualization 3: Compliance Pie Chart
        plt.figure(figsize=(12, 10))
        colors = sns.color_palette(COLOR_PALETTE, len(compliance_summary))
        plt.pie(compliance_summary.values, labels=compliance_summary.index, 
               autopct='%1.1f%%', startangle=90, colors=colors,
               textprops={'fontsize': 10})
        plt.title('Shipment Compliance Distribution', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/4_compliance_pie.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/4_compliance_pie.png")
        plt.close()
        
        return df_compliance, df_delayed
    
    # ==================== ANALYSIS 5: ORDER CANCELLATION ====================
    def analyze_cancellations(self):
        """Analyze order cancellations by state"""
        print("\n" + "="*60)
        print("ANALYSIS 5: Order Cancellation Analysis")
        print("="*60)
        
        query = """
        WITH cancelled_orders AS (
          SELECT Order_State, COUNT(Order_Id) AS Cancelled_Orders
          FROM orders
          WHERE Order_Status IN ('CANCELED', 'SUSPECTED_FRAUD')
          GROUP BY Order_State
        ),
        total_orders AS (
          SELECT Order_State, COUNT(Order_Id) AS Total_Orders
          FROM orders
          GROUP BY Order_State
        ),
        joined_orders AS (
          SELECT c_o.Order_State, c_o.Cancelled_Orders, t_o.Total_Orders
          FROM cancelled_orders c_o
          JOIN total_orders t_o ON c_o.Order_State = t_o.Order_State
        )
        SELECT Order_State, 
               Cancelled_Orders, 
               Total_Orders,
               (Cancelled_Orders * 100.0 / Total_Orders) AS Cancellation_Percentage
        FROM joined_orders
        ORDER BY Cancellation_Percentage DESC
        """
        
        df_cancellations = self.db.execute_query(query)
        
        if df_cancellations is None or len(df_cancellations) == 0:
            print("No cancellation data found")
            return
        
        print("\nCancellation by State (Top 15):")
        print(df_cancellations.head(15).to_string(index=False))
        
        # Visualization 1: Cancellation Percentage by State
        top_states = df_cancellations.head(15)
        plt.figure(figsize=(14, 8))
        bars = plt.barh(range(len(top_states)), top_states['Cancellation_Percentage'],
                       color=sns.color_palette('Reds', len(top_states)))
        plt.yticks(range(len(top_states)), top_states['Order_State'])
        plt.xlabel('Cancellation Percentage (%)', fontsize=12)
        plt.title('Top 15 States by Order Cancellation Percentage', 
                 fontsize=16, fontweight='bold', pad=20)
        plt.gca().invert_yaxis()
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            plt.text(width, bar.get_y() + bar.get_height()/2.,
                    f'{width:.2f}%', ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/5_cancellation_by_state.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/5_cancellation_by_state.png")
        plt.close()
        
        # Visualization 2: Cancelled vs Total Orders
        top_states = df_cancellations.head(10)
        x = np.arange(len(top_states))
        width = 0.35
        
        fig, ax = plt.subplots(figsize=(14, 8))
        bars1 = ax.bar(x - width/2, top_states['Cancelled_Orders'], width, 
                      label='Cancelled Orders', color='#d62728')
        bars2 = ax.bar(x + width/2, top_states['Total_Orders'], width, 
                      label='Total Orders', color='#2ca02c')
        
        ax.set_xlabel('State', fontsize=12)
        ax.set_ylabel('Number of Orders', fontsize=12)
        ax.set_title('Cancelled vs Total Orders by State (Top 10)', 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(top_states['Order_State'], rotation=45, ha='right')
        ax.legend()
        
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/5_cancelled_vs_total.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/5_cancelled_vs_total.png")
        plt.close()
        
        return df_cancellations
    
    # ==================== ADDITIONAL ANALYSES ====================
    def analyze_sales_trends(self):
        """Analyze sales trends over time"""
        print("\n" + "="*60)
        print("ADDITIONAL ANALYSIS: Sales Trends")
        print("="*60)
        
        if self.merged_data is None:
            print("Merged data not available")
            return
        
        # Convert Order_Date to datetime
        self.merged_data['Order_Date'] = pd.to_datetime(self.merged_data['Order_Date'], errors='coerce')
        
        # Monthly sales
        monthly_sales = self.merged_data.groupby(
            self.merged_data['Order_Date'].dt.to_period('M')
        )['Sales'].sum().reset_index()
        monthly_sales['Order_Date'] = monthly_sales['Order_Date'].astype(str)
        
        # Visualization
        plt.figure(figsize=(16, 6))
        plt.plot(monthly_sales['Order_Date'], monthly_sales['Sales'], 
                marker='o', linewidth=2, markersize=8)
        plt.title('Monthly Sales Trend', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Month', fontsize=12)
        plt.ylabel('Total Sales ($)', fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/6_sales_trends.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/6_sales_trends.png")
        plt.close()
        
        return monthly_sales
    
    def analyze_product_performance(self, top_n=15):
        """Analyze top performing products"""
        print("\n" + "="*60)
        print(f"ADDITIONAL ANALYSIS: Top {top_n} Products")
        print("="*60)
        
        if self.merged_data is None:
            print("Merged data not available")
            return
        
        product_performance = self.merged_data.groupby('Product_Name').agg({
            'Sales': 'sum',
            'Quantity': 'sum',
            'Order_Id': 'nunique'
        }).reset_index()
        product_performance.columns = ['Product_Name', 'Total_Sales', 'Total_Quantity', 'Order_Count']
        product_performance = product_performance.sort_values('Total_Sales', ascending=False).head(top_n)
        
        print("\nTop Products:")
        print(product_performance.to_string(index=False))
        
        # Visualization
        plt.figure(figsize=(14, 8))
        bars = plt.barh(range(len(product_performance)), product_performance['Total_Sales'],
                       color=sns.color_palette('viridis', len(product_performance)))
        plt.yticks(range(len(product_performance)), product_performance['Product_Name'])
        plt.xlabel('Total Sales ($)', fontsize=12)
        plt.title(f'Top {top_n} Products by Sales', fontsize=16, fontweight='bold', pad=20)
        plt.gca().invert_yaxis()
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            plt.text(width, bar.get_y() + bar.get_height()/2.,
                    f'${width:,.0f}', ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{CHARTS_DIR}/7_top_products.png', dpi=DPI, bbox_inches='tight')
        print(f"✓ Saved: {CHARTS_DIR}/7_top_products.png")
        plt.close()
        
        return product_performance
    
    def generate_summary_report(self):
        """Generate comprehensive summary report"""
        print("\n" + "="*60)
        print("Generating Summary Report...")
        print("="*60)
        
        report = []
        report.append("="*80)
        report.append("SUPPLY CHAIN DATA ANALYTICS - COMPREHENSIVE REPORT")
        report.append("="*80)
        report.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        
        # Dataset Summary
        report.append("DATASET SUMMARY")
        report.append("-"*80)
        report.append(f"Total Orders: {len(self.df_orders)}")
        report.append(f"Total Customers: {len(self.df_customers)}")
        report.append(f"Total Products: {len(self.df_products)}")
        report.append(f"Total Order Items: {len(self.df_order_items)}")
        report.append("")
        
        # Key Metrics
        if self.merged_data is not None:
            total_sales = self.merged_data['Sales'].sum()
            avg_order_value = self.merged_data.groupby('Order_Id')['Sales'].sum().mean()
            report.append("KEY METRICS")
            report.append("-"*80)
            report.append(f"Total Sales: ${total_sales:,.2f}")
            report.append(f"Average Order Value: ${avg_order_value:,.2f}")
            report.append("")
        
        # Save report
        report_text = "\n".join(report)
        with open(f'{REPORTS_DIR}/summary_report.txt', 'w') as f:
            f.write(report_text)
        
        print(f"✓ Report saved: {REPORTS_DIR}/summary_report.txt")
        print("\n" + report_text)
    
    def run_all_analyses(self):
        """Run all analyses"""
        print("\n" + "="*80)
        print("SUPPLY CHAIN DATA ANALYTICS - COMPREHENSIVE ANALYSIS")
        print("="*80)
        
        if not self.load_data():
            return
        
        # Run all analyses
        self.analyze_transactions()
        self.analyze_top_customers(top_n=10)
        self.analyze_shipping_departments()
        self.analyze_shipment_compliance()
        self.analyze_cancellations()
        self.analyze_sales_trends()
        self.analyze_product_performance(top_n=15)
        self.generate_summary_report()
        
        print("\n" + "="*80)
        print("ANALYSIS COMPLETE!")
        print("="*80)
        print(f"\nAll charts saved in: {CHARTS_DIR}/")
        print(f"Reports saved in: {REPORTS_DIR}/")
        print("\nYou can now review the visualizations and add your own insights!")


def main():
    """Main function"""
    # Connect to database
    db = get_db_connection()
    if db is None:
        print("\nPlease update database credentials in config.py and ensure MySQL is running.")
        return
    
    try:
        # Initialize analytics
        analytics = SupplyChainAnalytics(db)
        
        # Run all analyses
        analytics.run_all_analyses()
        
    except Exception as e:
        print(f"\nError during analysis: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Close database connection
        db.close()


if __name__ == "__main__":
    main()

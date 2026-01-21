"""
Example: How to Add Your Own Custom Analysis

This file demonstrates how to extend the SupplyChainAnalytics class
with your own custom analyses and visualizations.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from supply_chain_analytics import SupplyChainAnalytics
from database_connection import get_db_connection
from config import CHARTS_DIR, DPI, COLOR_PALETTE

# Example 1: Add a new method to analyze customer segments
def analyze_customer_segments(self):
    """Analyze sales by customer segment"""
    print("\n" + "="*60)
    print("CUSTOM ANALYSIS: Customer Segments")
    print("="*60)
    
    if self.merged_data is None:
        print("Merged data not available")
        return
    
    # Group by customer segment
    segment_analysis = self.merged_data.groupby('Segment').agg({
        'Sales': ['sum', 'mean', 'count'],
        'Order_Id': 'nunique'
    }).reset_index()
    
    segment_analysis.columns = ['Segment', 'Total_Sales', 'Avg_Sales', 'Item_Count', 'Order_Count']
    segment_analysis = segment_analysis.sort_values('Total_Sales', ascending=False)
    
    print("\nCustomer Segment Analysis:")
    print(segment_analysis.to_string(index=False))
    
    # Visualization
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Total Sales by Segment
    axes[0].bar(segment_analysis['Segment'], segment_analysis['Total_Sales'],
               color=sns.color_palette(COLOR_PALETTE, len(segment_analysis)))
    axes[0].set_title('Total Sales by Customer Segment', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Segment', fontsize=12)
    axes[0].set_ylabel('Total Sales ($)', fontsize=12)
    axes[0].tick_params(axis='x', rotation=45)
    
    # Order Count by Segment
    axes[1].bar(segment_analysis['Segment'], segment_analysis['Order_Count'],
               color=sns.color_palette('viridis', len(segment_analysis)))
    axes[1].set_title('Order Count by Customer Segment', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Segment', fontsize=12)
    axes[1].set_ylabel('Number of Orders', fontsize=12)
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(f'{CHARTS_DIR}/custom_customer_segments.png', dpi=DPI, bbox_inches='tight')
    print(f"✓ Saved: {CHARTS_DIR}/custom_customer_segments.png")
    plt.close()
    
    return segment_analysis


# Example 2: Add a method to analyze regional performance
def analyze_regional_performance(self):
    """Analyze sales performance by region"""
    print("\n" + "="*60)
    print("CUSTOM ANALYSIS: Regional Performance")
    print("="*60)
    
    if self.merged_data is None:
        print("Merged data not available")
        return
    
    # Group by region
    regional_analysis = self.merged_data.groupby('Order_Region').agg({
        'Sales': 'sum',
        'Order_Id': 'nunique',
        'Customer_Id': 'nunique'
    }).reset_index()
    
    regional_analysis.columns = ['Region', 'Total_Sales', 'Order_Count', 'Customer_Count']
    regional_analysis = regional_analysis.sort_values('Total_Sales', ascending=False)
    
    print("\nRegional Performance:")
    print(regional_analysis.to_string(index=False))
    
    # Visualization
    plt.figure(figsize=(14, 8))
    x = range(len(regional_analysis))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(14, 8))
    bars1 = ax.bar([i - width/2 for i in x], regional_analysis['Total_Sales'], 
                   width, label='Total Sales', color='steelblue')
    bars2 = ax.bar([i + width/2 for i in x], regional_analysis['Order_Count'] * 100, 
                   width, label='Order Count (×100)', color='coral')
    
    ax.set_xlabel('Region', fontsize=12)
    ax.set_ylabel('Value', fontsize=12)
    ax.set_title('Regional Performance: Sales and Orders', fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(regional_analysis['Region'], rotation=45, ha='right')
    ax.legend()
    
    plt.tight_layout()
    plt.savefig(f'{CHARTS_DIR}/custom_regional_performance.png', dpi=DPI, bbox_inches='tight')
    print(f"✓ Saved: {CHARTS_DIR}/custom_regional_performance.png")
    plt.close()
    
    return regional_analysis


# Example 3: Add a method to analyze product categories
def analyze_category_performance(self):
    """Analyze sales by product category"""
    print("\n" + "="*60)
    print("CUSTOM ANALYSIS: Category Performance")
    print("="*60)
    
    if self.merged_data is None:
        print("Merged data not available")
        return
    
    # Merge with categories
    df_with_categories = self.merged_data.merge(
        self.df_categories,
        left_on='Category_Id',
        right_on='Id',
        how='left',
        suffixes=('', '_cat')
    )
    
    category_analysis = df_with_categories.groupby('Name_y').agg({
        'Sales': 'sum',
        'Order_Id': 'nunique',
        'Product_Id': 'nunique'
    }).reset_index()
    
    category_analysis.columns = ['Category', 'Total_Sales', 'Order_Count', 'Product_Count']
    category_analysis = category_analysis.sort_values('Total_Sales', ascending=False)
    
    print("\nCategory Performance:")
    print(category_analysis.to_string(index=False))
    
    # Visualization
    plt.figure(figsize=(14, 8))
    bars = plt.barh(range(len(category_analysis)), category_analysis['Total_Sales'],
                   color=sns.color_palette('coolwarm', len(category_analysis)))
    plt.yticks(range(len(category_analysis)), category_analysis['Category'])
    plt.xlabel('Total Sales ($)', fontsize=12)
    plt.title('Sales by Product Category', fontsize=16, fontweight='bold', pad=20)
    plt.gca().invert_yaxis()
    
    # Add value labels
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2.,
                f'${width:,.0f}', ha='left', va='center', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'{CHARTS_DIR}/custom_category_performance.png', dpi=DPI, bbox_inches='tight')
    print(f"✓ Saved: {CHARTS_DIR}/custom_category_performance.png")
    plt.close()
    
    return category_analysis


# How to use these custom analyses:
if __name__ == "__main__":
    # Connect to database
    db = get_db_connection()
    if db is None:
        print("Please update database credentials in config.py")
        exit()
    
    try:
        # Initialize analytics
        analytics = SupplyChainAnalytics(db)
        analytics.load_data()
        
        # Add custom methods to the analytics object
        analytics.analyze_customer_segments = analyze_customer_segments.__get__(analytics, SupplyChainAnalytics)
        analytics.analyze_regional_performance = analyze_regional_performance.__get__(analytics, SupplyChainAnalytics)
        analytics.analyze_category_performance = analyze_category_performance.__get__(analytics, SupplyChainAnalytics)
        
        # Run custom analyses
        analytics.analyze_customer_segments()
        analytics.analyze_regional_performance()
        analytics.analyze_category_performance()
        
        print("\n✓ Custom analyses completed!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        db.close()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import os


def perform_eda():
    """
    Perform Exploratory Data Analysis on the cleaned Online Retail dataset.
    """
    # Define paths
    cleaned_data_path = Path("data/processed/online_retail_cleaned.csv")
    figures_path = Path("reports/figures")
    
    # Create figures directory if it doesn't exist
    os.makedirs(figures_path, exist_ok=True)
    
    # Set style
    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (12, 6)
    
    # Load cleaned data
    print("Loading cleaned data...")
    df = pd.read_csv(cleaned_data_path)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    print(f"Data loaded: {len(df)} rows")
    
    # 1. Monthly Revenue Trend
    print("\n1. Creating monthly revenue trend chart...")
    monthly_revenue = df.groupby(['Year', 'Month'])['Revenue'].sum().reset_index()
    monthly_revenue['Date'] = pd.to_datetime(monthly_revenue['Year'].astype(str) + '-' + monthly_revenue['Month'].astype(str) + '-01')
    monthly_revenue['Month_Name'] = monthly_revenue['Date'].dt.month_name()
    monthly_revenue = monthly_revenue.sort_values('Date')
    
    plt.figure(figsize=(14, 6))
    plt.plot(monthly_revenue['Date'], monthly_revenue['Revenue'], marker='o', linewidth=2)
    plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Revenue (£)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(figures_path / 'monthly_revenue_trend.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. Monthly Order Count
    print("2. Creating monthly order count chart...")
    monthly_orders = df.groupby(['Year', 'Month'])['InvoiceNo'].nunique().reset_index()
    monthly_orders['Date'] = pd.to_datetime(monthly_orders['Year'].astype(str) + '-' + monthly_orders['Month'].astype(str) + '-01')
    monthly_orders = monthly_orders.sort_values('Date')
    
    plt.figure(figsize=(14, 6))
    plt.bar(monthly_orders['Date'], monthly_orders['InvoiceNo'], color='steelblue')
    plt.title('Monthly Order Count', fontsize=14, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Number of Orders')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(figures_path / 'monthly_order_count.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 3. Top 10 Countries by Revenue
    print("3. Creating top 10 countries by revenue chart...")
    country_revenue = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x=country_revenue.values, y=country_revenue.index, palette='viridis')
    plt.title('Top 10 Countries by Revenue', fontsize=14, fontweight='bold')
    plt.xlabel('Revenue (£)')
    plt.ylabel('Country')
    plt.tight_layout()
    plt.savefig(figures_path / 'top_10_countries_revenue.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 4. Top 10 Products by Revenue
    print("4. Creating top 10 products by revenue chart...")
    product_revenue = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x=product_revenue.values, y=product_revenue.index, palette='rocket')
    plt.title('Top 10 Products by Revenue', fontsize=14, fontweight='bold')
    plt.xlabel('Revenue (£)')
    plt.ylabel('Product Description')
    plt.tight_layout()
    plt.savefig(figures_path / 'top_10_products_revenue.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 5. Top 10 Products by Quantity Sold
    print("5. Creating top 10 products by quantity sold chart...")
    product_quantity = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x=product_quantity.values, y=product_quantity.index, palette='mako')
    plt.title('Top 10 Products by Quantity Sold', fontsize=14, fontweight='bold')
    plt.xlabel('Quantity Sold')
    plt.ylabel('Product Description')
    plt.tight_layout()
    plt.savefig(figures_path / 'top_10_products_quantity.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 6. Revenue by Hour
    print("6. Creating revenue by hour chart...")
    hourly_revenue = df.groupby('Hour')['Revenue'].sum()
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x=hourly_revenue.index, y=hourly_revenue.values, palette='cubehelix')
    plt.title('Revenue by Hour of Day', fontsize=14, fontweight='bold')
    plt.xlabel('Hour')
    plt.ylabel('Revenue (£)')
    plt.tight_layout()
    plt.savefig(figures_path / 'revenue_by_hour.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 7. Average Order Value Trend
    print("7. Creating average order value trend chart...")
    monthly_aov = df.groupby(['Year', 'Month']).apply(
        lambda x: x['Revenue'].sum() / x['InvoiceNo'].nunique()
    ).reset_index(name='AvgOrderValue')
    monthly_aov['Date'] = pd.to_datetime(monthly_aov['Year'].astype(str) + '-' + monthly_aov['Month'].astype(str) + '-01')
    monthly_aov = monthly_aov.sort_values('Date')
    
    plt.figure(figsize=(14, 6))
    plt.plot(monthly_aov['Date'], monthly_aov['AvgOrderValue'], marker='o', linewidth=2, color='orange')
    plt.title('Average Order Value Trend', fontsize=14, fontweight='bold')
    plt.xlabel('Date')
    plt.ylabel('Average Order Value (£)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(figures_path / 'average_order_value_trend.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 8. Customer Type Breakdown
    print("8. Creating customer type breakdown chart...")
    customer_type_counts = df['Customer_Type'].value_counts()
    
    plt.figure(figsize=(8, 6))
    plt.pie(customer_type_counts.values, labels=customer_type_counts.index, autopct='%1.1f%%', 
            colors=['lightcoral', 'lightblue'], startangle=90)
    plt.title('Customer Type Breakdown', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(figures_path / 'customer_type_breakdown.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 9. Revenue Distribution
    print("9. Creating revenue distribution chart...")
    plt.figure(figsize=(12, 6))
    plt.hist(df['Revenue'], bins=50, color='skyblue', edgecolor='black')
    plt.title('Revenue Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Revenue (£)')
    plt.ylabel('Frequency')
    plt.xlim(0, df['Revenue'].quantile(0.95))  # Limit to 95th percentile for better visualization
    plt.tight_layout()
    plt.savefig(figures_path / 'revenue_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # Print Business Insights
    print("\n" + "="*60)
    print("BUSINESS INSIGHTS")
    print("="*60)
    
    total_revenue = df['Revenue'].sum()
    total_orders = df['InvoiceNo'].nunique()
    total_customers = df['CustomerID'].nunique()
    avg_order_value = total_revenue / total_orders
    
    print(f"\n OVERALL METRICS:")
    print(f"   Total Revenue: £{total_revenue:,.2f}")
    print(f"   Total Orders: {total_orders:,}")
    print(f"   Total Unique Customers: {total_customers:,}")
    print(f"   Average Order Value: £{avg_order_value:.2f}")
    
    print(f"\n TIME-BASED INSIGHTS:")
    peak_month = monthly_revenue.loc[monthly_revenue['Revenue'].idxmax()]
    print(f"   Peak Revenue Month: {peak_month['Month_Name']} {peak_month['Year']} (£{peak_month['Revenue']:,.2f})")
    
    peak_hour = hourly_revenue.idxmax()
    print(f"   Peak Revenue Hour: {peak_hour}:00 (£{hourly_revenue[peak_hour]:,.2f})")
    
    print(f"\n GEOGRAPHIC INSIGHTS:")
    top_country = country_revenue.index[0]
    top_country_revenue = country_revenue.iloc[0]
    print(f"   Top Country: {top_country} (£{top_country_revenue:,.2f})")
    print(f"   Revenue Share: {(top_country_revenue/total_revenue)*100:.1f}%")
    
    print(f"\n PRODUCT INSIGHTS:")
    top_product = product_revenue.index[0]
    top_product_revenue = product_revenue.iloc[0]
    print(f"   Top Product by Revenue: {top_product}")
    print(f"   Revenue: £{top_product_revenue:,.2f}")
    
    top_quantity_product = product_quantity.index[0]
    top_quantity = product_quantity.iloc[0]
    print(f"   Top Product by Quantity: {top_quantity_product}")
    print(f"   Quantity Sold: {top_quantity:,}")
    
    print(f"\n CUSTOMER INSIGHTS:")
    known_customers = df[df['Customer_Type'] == 'Known Customer']['CustomerID'].nunique()
    unknown_customer_orders = df[df['Customer_Type'] == 'Unknown Customer']['InvoiceNo'].nunique()
    print(f"   Known Customers: {known_customers:,}")
    print(f"   Orders from Unknown Customers: {unknown_customer_orders:,}")
    print(f"   Unknown Customer Order Share: {(unknown_customer_orders/total_orders)*100:.1f}%")
    
    print(f"\n TREND INSIGHTS:")
    aov_trend = monthly_aov['AvgOrderValue'].iloc[-1] - monthly_aov['AvgOrderValue'].iloc[0]
    print(f"   Average Order Value Change: £{aov_trend:.2f} ({'+' if aov_trend > 0 else ''}{aov_trend:.2f})")
    
    print("\n" + "="*60)
    print(f" All charts saved to: {figures_path}")
    print("="*60)


if __name__ == "__main__":
    perform_eda()

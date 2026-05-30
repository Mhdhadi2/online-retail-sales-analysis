import pandas as pd
from pathlib import Path
from typing import Dict, List, Any, Optional


class DataService:
    def __init__(self):
        self.data_path = Path("data/processed/online_retail_cleaned.csv")
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load the cleaned data from CSV."""
        if not self.data_path.exists():
            raise FileNotFoundError(
                f"Cleaned data file not found at {self.data_path}. "
                "Please run data_cleaning.py first."
            )
        self.df = pd.read_csv(self.data_path, low_memory=False)
        self.df['InvoiceDate'] = pd.to_datetime(self.df['InvoiceDate'])
    
    def get_stats(self) -> Dict[str, Any]:
        """Calculate and return overall statistics."""
        total_revenue = self.df['Revenue'].sum()
        total_orders = self.df['InvoiceNo'].nunique()
        total_products_sold = self.df['Quantity'].sum()
        total_customers = self.df['CustomerID'].nunique()
        average_order_value = total_revenue / total_orders if total_orders > 0 else 0
        
        # Top country by revenue
        country_revenue = self.df.groupby('Country')['Revenue'].sum()
        top_country = country_revenue.idxmax()
        
        # Top product by revenue
        product_revenue = self.df.groupby('Description')['Revenue'].sum()
        top_product = product_revenue.idxmax()
        
        return {
            "total_revenue": float(total_revenue),
            "total_orders": int(total_orders),
            "total_products_sold": int(total_products_sold),
            "total_customers": int(total_customers),
            "average_order_value": float(average_order_value),
            "top_country": top_country,
            "top_product": top_product
        }
    
    def get_charts(self) -> Dict[str, List[Dict[str, Any]]]:
        """Calculate and return chart data."""
        # Monthly revenue
        monthly_revenue = self.df.groupby(['Year', 'Month'])['Revenue'].sum().reset_index()
        monthly_revenue['Date'] = pd.to_datetime(
            monthly_revenue['Year'].astype(str) + '-' + monthly_revenue['Month'].astype(str) + '-01'
        )
        monthly_revenue = monthly_revenue.sort_values('Date')
        monthly_revenue_data = monthly_revenue[['Date', 'Revenue']].to_dict('records')
        for item in monthly_revenue_data:
            item['Date'] = item['Date'].strftime('%Y-%m-%d')
        
        # Monthly orders
        monthly_orders = self.df.groupby(['Year', 'Month'])['InvoiceNo'].nunique().reset_index()
        monthly_orders['Date'] = pd.to_datetime(
            monthly_orders['Year'].astype(str) + '-' + monthly_orders['Month'].astype(str) + '-01'
        )
        monthly_orders = monthly_orders.sort_values('Date')
        monthly_orders_data = monthly_orders[['Date', 'InvoiceNo']].to_dict('records')
        for item in monthly_orders_data:
            item['Date'] = item['Date'].strftime('%Y-%m-%d')
            item['Orders'] = item.pop('InvoiceNo')
        
        # Top countries
        country_revenue = self.df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)
        top_countries_data = [
            {"country": country, "revenue": float(revenue)}
            for country, revenue in country_revenue.items()
        ]
        
        # Top products by revenue
        product_revenue = self.df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)
        top_products_revenue_data = [
            {"product": product, "revenue": float(revenue)}
            for product, revenue in product_revenue.items()
        ]
        
        # Top products by quantity
        product_quantity = self.df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)
        top_products_quantity_data = [
            {"product": product, "quantity": int(quantity)}
            for product, quantity in product_quantity.items()
        ]
        
        # Revenue by hour
        hourly_revenue = self.df.groupby('Hour')['Revenue'].sum()
        revenue_by_hour_data = [
            {"hour": int(hour), "revenue": float(revenue)}
            for hour, revenue in hourly_revenue.items()
        ]
        
        # Customer type breakdown
        customer_type_counts = self.df['Customer_Type'].value_counts()
        customer_type_breakdown_data = [
            {"type": ctype, "count": int(count)}
            for ctype, count in customer_type_counts.items()
        ]
        
        # Average order value trend
        monthly_aov = self.df.groupby(['Year', 'Month']).apply(
            lambda x: x['Revenue'].sum() / x['InvoiceNo'].nunique()
        ).reset_index(name='AvgOrderValue')
        monthly_aov['Date'] = pd.to_datetime(
            monthly_aov['Year'].astype(str) + '-' + monthly_aov['Month'].astype(str) + '-01'
        )
        monthly_aov = monthly_aov.sort_values('Date')
        average_order_value_trend_data = monthly_aov[['Date', 'AvgOrderValue']].to_dict('records')
        for item in average_order_value_trend_data:
            item['Date'] = item['Date'].strftime('%Y-%m-%d')
            item['average_order_value'] = item.pop('AvgOrderValue')
        
        return {
            "monthly_revenue": monthly_revenue_data,
            "monthly_orders": monthly_orders_data,
            "top_countries": top_countries_data,
            "top_products_revenue": top_products_revenue_data,
            "top_products_quantity": top_products_quantity_data,
            "revenue_by_hour": revenue_by_hour_data,
            "customer_type_breakdown": customer_type_breakdown_data,
            "average_order_value_trend": average_order_value_trend_data
        }
    
    def get_transactions(
        self,
        country: Optional[str] = None,
        month: Optional[int] = None,
        product: Optional[str] = None,
        customer_type: Optional[str] = None,
        limit: int = 100
    ) -> Dict[str, Any]:
        """Get transactions with optional filters."""
        filtered_df = self.df.copy()
        filters_applied = {}
        
        if country:
            filtered_df = filtered_df[filtered_df['Country'] == country]
            filters_applied['country'] = country
        
        if month:
            filtered_df = filtered_df[filtered_df['Month'] == month]
            filters_applied['month'] = month
        
        if product:
            filtered_df = filtered_df[filtered_df['Description'].str.contains(product, case=False, na=False)]
            filters_applied['product'] = product
        
        if customer_type:
            filtered_df = filtered_df[filtered_df['Customer_Type'] == customer_type]
            filters_applied['customer_type'] = customer_type
        
        total_count = len(filtered_df)
        
        # Select relevant columns and limit results
        columns = ['InvoiceNo', 'StockCode', 'Description', 'Quantity', 'InvoiceDate', 
                   'UnitPrice', 'CustomerID', 'Country', 'Customer_Type', 'Revenue']
        transactions_df = filtered_df[columns].head(limit)
        
        # Convert to list of dicts with proper formatting
        transactions = []
        for _, row in transactions_df.iterrows():
            transaction = row.to_dict()
            transaction['InvoiceDate'] = transaction['InvoiceDate'].strftime('%Y-%m-%d %H:%M:%S')
            if pd.isna(transaction['CustomerID']):
                transaction['CustomerID'] = None
            else:
                transaction['CustomerID'] = int(transaction['CustomerID'])
            transactions.append(transaction)
        
        return {
            "transactions": transactions,
            "total_count": total_count,
            "filters_applied": filters_applied
        }


# Global data service instance
data_service = DataService()

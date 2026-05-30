import pandas as pd
import numpy as np
from pathlib import Path
import os


def clean_online_retail_data():
    """
    Clean the UCI Online Retail dataset.
    """
    # Define paths
    raw_data_path = Path("data/real/Online Retail.xlsx")
    processed_data_path = Path("data/processed/online_retail_cleaned.csv")
    
    # Create processed directory if it doesn't exist
    os.makedirs(processed_data_path.parent, exist_ok=True)
    
    # Load data
    print("Loading data from Excel file...")
    df = pd.read_excel(raw_data_path, engine='openpyxl')
    rows_before = len(df)
    print(f"Initial rows: {rows_before}")
    
    # Remove duplicates
    duplicates_before = df.duplicated().sum()
    df = df.drop_duplicates()
    print(f"Duplicates removed: {duplicates_before}")
    
    # Identify cancelled invoices (InvoiceNo starts with 'C')
    cancelled_mask = df['InvoiceNo'].astype(str).str.startswith('C')
    cancelled_count = cancelled_mask.sum()
    print(f"Cancelled invoices identified: {cancelled_count}")
    
    # Remove cancelled invoices from main cleaned dataset
    df = df[~cancelled_mask]
    print(f"Cancelled invoices removed from main dataset: {cancelled_count}")
    
    # Remove rows with Quantity <= 0 or UnitPrice <= 0
    invalid_quantity = (df['Quantity'] <= 0).sum()
    invalid_price = (df['UnitPrice'] <= 0).sum()
    invalid_mask = (df['Quantity'] <= 0) | (df['UnitPrice'] <= 0)
    invalid_total = invalid_mask.sum()
    df = df[~invalid_mask]
    print(f"Invalid rows removed (Quantity <= 0 or UnitPrice <= 0): {invalid_total}")
    
    # Handle missing Description
    missing_description = df['Description'].isna().sum()
    print(f"Missing Description count: {missing_description}")
    # Fill missing descriptions with 'Unknown'
    df['Description'] = df['Description'].fillna('Unknown')
    
    # Keep missing CustomerID but create Customer_Type
    missing_customer_id = df['CustomerID'].isna().sum()
    print(f"Missing CustomerID count: {missing_customer_id}")
    df['Customer_Type'] = df['CustomerID'].apply(
        lambda x: 'Known Customer' if pd.notna(x) else 'Unknown Customer'
    )
    
    # Create Revenue = Quantity * UnitPrice
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    
    # Extract date features from InvoiceDate
    df['Year'] = df['InvoiceDate'].dt.year
    df['Month'] = df['InvoiceDate'].dt.month
    df['Month_Name'] = df['InvoiceDate'].dt.month_name()
    df['Day'] = df['InvoiceDate'].dt.day
    df['Hour'] = df['InvoiceDate'].dt.hour
    
    # Calculate total revenue
    total_revenue = df['Revenue'].sum()
    
    # Save cleaned data
    df.to_csv(processed_data_path, index=False)
    rows_after = len(df)
    
    # Print cleaning summary
    print("\n" + "="*50)
    print("DATA CLEANING SUMMARY")
    print("="*50)
    print(f"Rows before cleaning: {rows_before}")
    print(f"Rows after cleaning: {rows_after}")
    print(f"Rows removed: {rows_before - rows_after}")
    print(f"Duplicates removed: {duplicates_before}")
    print(f"Cancelled invoices removed: {cancelled_count}")
    print(f"Invalid rows removed (Quantity <= 0 or UnitPrice <= 0): {invalid_total}")
    print(f"Missing CustomerID count: {missing_customer_id}")
    print(f"Total revenue: £{total_revenue:,.2f}")
    print(f"Cleaned data saved to: {processed_data_path}")
    print("="*50)
    
    return df


if __name__ == "__main__":
    cleaned_df = clean_online_retail_data()

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

print("Creating sales dataset...")

# Set random seed for reproducibility
np.random.seed(42)

# Generate 10,000 sales records
num_records = 10000

# Date range: Last 12 months
end_date = datetime(2024, 12, 31)
start_date = datetime(2024, 1, 1)
date_list = [start_date + timedelta(days=x) for x in range((end_date - start_date).days + 1)]

# Products with categories
products = {
    'Laptop Pro': 'Electronics', 
    'Wireless Mouse': 'Electronics', 
    'USB Cable': 'Electronics', 
    'Desk Chair': 'Furniture',
    'Office Desk': 'Furniture', 
    'LED Monitor': 'Electronics',
    'Coffee Maker': 'Appliances', 
    'Blender': 'Appliances',
    'Notebook': 'Stationery', 
    'Pen Set': 'Stationery'
}

# Regions
regions = ['North', 'South', 'East', 'West']

# Generate data
print("Generating 10,000 records...")
data = {
    'Date': [random.choice(date_list) for _ in range(num_records)],
    'Product': [random.choice(list(products.keys())) for _ in range(num_records)],
    'Region': [random.choice(regions) for _ in range(num_records)],
    'Quantity': [random.randint(1, 10) for _ in range(num_records)],
    'Unit_Price': [round(random.uniform(10, 1000), 2) for _ in range(num_records)]
}

df = pd.DataFrame(data)

# Calculate Total Sales
df['Total_Sales'] = df['Quantity'] * df['Unit_Price']

# Add Product Category
df['Category'] = df['Product'].map(products)

# Sort by date
df = df.sort_values('Date')

# Save to files
print("Saving files...")
df.to_excel('sales_data.xlsx', index=False)
df.to_csv('sales_data.csv', index=False)

print(f"✅ Dataset created successfully!")
print(f"   - Total records: {len(df):,}")
print(f"   - File saved: sales_data.xlsx")
print(f"   - File saved: sales_data.csv")
print(f"\nFirst 5 rows of data:")
print(df.head())
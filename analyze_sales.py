import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print("=" * 60)
print("SALES DATA ANALYSIS SYSTEM")
print("=" * 60)

# Load the data
print("\n📂 Loading sales data...")
try:
    df = pd.read_excel('sales_data.xlsx')
    print("✅ Data loaded successfully!")
except:
    print("❌ Error: Could not find sales_data.xlsx")
    print("   Please run create_data.py first")
    exit()

print(f"\n📊 BASIC INFORMATION")
print("-" * 40)
print(f"Total Records: {len(df):,}")
print(f"Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
print(f"Total Revenue: ${df['Total_Sales'].sum():,.2f}")
print(f"Average Order Value: ${df['Total_Sales'].mean():,.2f}")
print(f"Total Units Sold: {df['Quantity'].sum():,}")

# Top Selling Products
print("\n🏆 TOP 10 PRODUCTS BY REVENUE")
print("-" * 40)
top_products = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
for i, (product, revenue) in enumerate(top_products.head(10).items(), 1):
    print(f"{i}. {product}: ${revenue:,.2f}")

# Monthly Sales
print("\n📈 MONTHLY SALES (Last 6 months)")
print("-" * 40)
df['Month'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Total_Sales'].sum()
for month, sales in monthly_sales.tail(6).items():
    print(f"{month}: ${sales:,.2f}")

# Regional Performance
print("\n🌍 SALES BY REGION")
print("-" * 40)
regional_sales = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
for region, sales in regional_sales.items():
    percentage = (sales/regional_sales.sum()*100)
    print(f"{region}: ${sales:,.2f} ({percentage:.1f}%)")

# Category Analysis
print("\n📦 SALES BY CATEGORY")
print("-" * 40)
category_sales = df.groupby('Category')['Total_Sales'].sum().sort_values(ascending=False)
for category, sales in category_sales.items():
    percentage = (sales/category_sales.sum()*100)
    print(f"{category}: ${sales:,.2f} ({percentage:.1f}%)")

# Create Visualizations
print("\n🎨 Creating visualizations...")

# Create figure with multiple charts
fig = plt.figure(figsize=(16, 12))

# 1. Monthly Sales Trend
ax1 = plt.subplot(3, 3, 1)
monthly_sales.plot(kind='line', marker='o', ax=ax1, color='darkblue', linewidth=2)
ax1.set_title('Monthly Sales Trend', fontsize=12, fontweight='bold')
ax1.set_xlabel('Month')
ax1.set_ylabel('Revenue ($)')
ax1.tick_params(axis='x', rotation=45)

# 2. Top Products
ax2 = plt.subplot(3, 3, 2)
top_products.head(8).plot(kind='barh', ax=ax2, color='coral')
ax2.set_title('Top 8 Products by Revenue', fontsize=12, fontweight='bold')
ax2.set_xlabel('Revenue ($)')

# 3. Regional Sales
ax3 = plt.subplot(3, 3, 3)
regional_sales.plot(kind='pie', autopct='%1.1f%%', ax=ax3)
ax3.set_title('Sales Distribution by Region', fontsize=12, fontweight='bold')
ax3.set_ylabel('')

# 4. Category Sales
ax4 = plt.subplot(3, 3, 4)
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
category_sales.plot(kind='bar', ax=ax4, color=colors)
ax4.set_title('Sales by Category', fontsize=12, fontweight='bold')
ax4.set_xlabel('Category')
ax4.set_ylabel('Revenue ($)')
ax4.tick_params(axis='x', rotation=45)

# 5. Daily Sales Distribution
ax5 = plt.subplot(3, 3, 5)
daily_sales = df.groupby('Date')['Total_Sales'].sum()
ax5.hist(daily_sales, bins=30, edgecolor='black', alpha=0.7, color='green')
ax5.set_title('Daily Sales Distribution', fontsize=12, fontweight='bold')
ax5.set_xlabel('Daily Revenue ($)')
ax5.set_ylabel('Number of Days')

# 6. Quantity vs Sales
ax6 = plt.subplot(3, 3, 6)
sample = df.sample(n=min(1000, len(df)))
ax6.scatter(sample['Quantity'], sample['Total_Sales'], alpha=0.5, color='purple')
ax6.set_title('Quantity vs Total Sales', fontsize=12, fontweight='bold')
ax6.set_xlabel('Quantity')
ax6.set_ylabel('Total Sales ($)')

# 7. Top Products by Quantity
ax7 = plt.subplot(3, 3, 7)
top_by_qty = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(8)
top_by_qty.plot(kind='bar', ax=ax7, color='teal')
ax7.set_title('Top Products by Units Sold', fontsize=12, fontweight='bold')
ax7.set_xlabel('Product')
ax7.set_ylabel('Units Sold')
ax7.tick_params(axis='x', rotation=45)

# 8. Weekly Pattern
ax8 = plt.subplot(3, 3, 8)
df['DayOfWeek'] = df['Date'].dt.day_name()
weekly_sales = df.groupby('DayOfWeek')['Total_Sales'].mean()
order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
weekly_sales = weekly_sales.reindex(order)
weekly_sales.plot(kind='bar', ax=ax8, color='orange')
ax8.set_title('Average Sales by Day', fontsize=12, fontweight='bold')
ax8.set_xlabel('Day')
ax8.set_ylabel('Avg Sales ($)')
ax8.tick_params(axis='x', rotation=45)

# 9. Product Performance Heatmap (FIXED)
ax9 = plt.subplot(3, 3, 9)
# Get top 5 products for heatmap
top5_products = top_products.head(5).index
heatmap_data = df[df['Product'].isin(top5_products)]
pivot_table = pd.crosstab(heatmap_data['Region'], heatmap_data['Product'], 
                          values=heatmap_data['Total_Sales'], aggfunc='sum').fillna(0)
sns.heatmap(pivot_table, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax9)  # FIXED: ax=ax9 instead of ax=9
ax9.set_title('Top 5 Products by Region', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('sales_dashboard.png', dpi=300, bbox_inches='tight')
print("✅ Dashboard saved as 'sales_dashboard.png'")
plt.show()  # Added to ensure chart displays

# Generate Insights
print("\n" + "=" * 60)
print("💡 KEY BUSINESS INSIGHTS")
print("=" * 60)

best_product = top_products.index[0]
best_region = regional_sales.index[0]
best_category = category_sales.index[0]
peak_month = monthly_sales.idxmax()
best_day = weekly_sales.idxmax()

print(f"\n✅ Top Performer: {best_product} (${top_products.iloc[0]:,.2f})")
print(f"✅ Best Region: {best_region} ({regional_sales.iloc[0]/regional_sales.sum()*100:.1f}% of sales)")
print(f"✅ Leading Category: {best_category}")
print(f"✅ Peak Month: {peak_month}")
print(f"✅ Best Day: {best_day}")

print("\n📋 RECOMMENDATIONS:")
print("1. 🎯 Increase inventory of top products 2 weeks before peak months")
print(f"2. 📍 Double marketing budget in {best_region} region")
print(f"3. 📅 Launch weekend promotions on {best_day}s")
print("4. 🔄 Bundle slow-moving products with top sellers")
print("5. ⭐ Create loyalty program for repeat customers")

# Save summary to Excel
print("\n💾 Saving summary report...")
summary_data = {
    'Metric': ['Total Revenue', 'Total Orders', 'Avg Order Value', 
               'Top Product', 'Top Product Revenue',
               'Best Region', 'Best Region Sales',
               'Top Category', 'Peak Month', 'Best Day'],
    'Value': [
        f"${df['Total_Sales'].sum():,.2f}",
        f"{len(df):,}",
        f"${df['Total_Sales'].mean():,.2f}",
        best_product,
        f"${top_products.iloc[0]:,.2f}",
        best_region,
        f"${regional_sales.iloc[0]:,.2f}",
        best_category,
        str(peak_month),
        best_day
    ]
}
summary_df = pd.DataFrame(summary_data)
summary_df.to_excel('sales_summary.xlsx', index=False)
print("✅ Summary saved as 'sales_summary.xlsx'")

print("\n" + "=" * 60)
print("✅ ANALYSIS COMPLETE!")
print("=" * 60)
print("\nFiles created:")
print("   📊 sales_dashboard.png - Visual charts")
print("   📄 sales_summary.xlsx - Key metrics")
print("   📁 sales_data.xlsx - Raw data")
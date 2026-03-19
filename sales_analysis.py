# Import pandas library
import pandas as pd

# -------------------------------
# STEP 1: Load the dataset
# -------------------------------
try:
    df = pd.read_csv('sales_data.csv')
    print("✅ Data loaded successfully!\n")
except FileNotFoundError:
    print("❌ File not found. Make sure 'sales_data.csv' is in the same folder.")
    exit()

# -------------------------------
# STEP 2: Explore the dataset
# -------------------------------
print("🔍 Dataset Overview:")
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)

# -------------------------------
# STEP 3: Data Cleaning
# -------------------------------

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Handle missing values
# Fill numeric columns with 0
df.fillna(0, inplace=True)

# -------------------------------
# STEP 4: Data Analysis
# -------------------------------

# Ensure correct column names 
# Example expected columns: Product, Quantity, Price

# Create Total Sales column 
if 'Total_Sales' not in df.columns:
    df['Total_Sales'] = df['Quantity'] * df['Price']

# 1. Total Revenue
total_revenue = df['Total_Sales'].sum()

# 2. Best-selling product (by quantity)
best_product = df.groupby('Product')['Quantity'].sum().idxmax()

# 3. Highest revenue product
top_revenue_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# 4. Average order value
avg_order_value = df['Total_Sales'].mean()

# -------------------------------
# STEP 5: Display Results
# -------------------------------
print("\n📊 SALES ANALYSIS REPORT")
print("-" * 40)
print(f"💰 Total Revenue: ₹{total_revenue:,.2f}")
print(f"🏆 Best-Selling Product (Quantity): {best_product}")
print(f"🔥 Top Revenue Product: {top_revenue_product}")
print(f"📈 Average Order Value: ₹{avg_order_value:,.2f}")

# -------------------------------
# STEP 6: Save cleaned data
# -------------------------------
df.to_csv('cleaned_sales_data.csv', index=False)

print("\n✅ Cleaned data saved as 'cleaned_sales_data.csv'") 
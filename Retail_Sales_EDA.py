
# Retail Sales Data EDA

# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")
plt.style.use("seaborn-poster")

# Step 2: Load Dataset
df = pd.read_csv("Retail_Sales_Data.csv")
print(df.head())
print(df.info())
print(df.describe())

# Step 3: Missing Values
print(df.isnull().sum())

# Step 4: Duplicates
print(df.duplicated().sum())
df = df.drop_duplicates()

# Step 5: Date Conversion
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Step 6: Feature Engineering
df['Order Month'] = df['Order Date'].dt.to_period("M")
df['Order Year'] = df['Order Date'].dt.year

# Step 7: Sales Overview
print(df['Sales'].sum())
print(df['Profit'].sum())

# Step 8: Monthly Sales Trend
sales_trend = df.groupby('Order Month')['Sales'].sum()
plt.figure(figsize=(12, 6))
sales_trend.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 9: Profit by Category
plt.figure(figsize=(10, 5))
sns.barplot(x='Category', y='Profit', data=df, estimator=sum, ci=None, palette="Set2")
plt.title("Profit by Product Category")
plt.show()

# Step 10: Top 10 Products by Sales
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)
plt.figure(figsize=(12, 6))
top_products.plot(kind='barh', color='skyblue')
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# Step 11: Regional Performance
region_perf = df.groupby('Region')['Profit'].sum()
plt.figure(figsize=(8, 5))
region_perf.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title("Profit Contribution by Region")
plt.ylabel('')
plt.tight_layout()
plt.show()

# Step 12: Correlation Matrix
plt.figure(figsize=(10, 6))
sns.heatmap(df[['Sales', 'Quantity', 'Discount', 'Profit']].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Between Numeric Features")
plt.show()

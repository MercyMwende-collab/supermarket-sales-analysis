import pandas as pd
df = pd.read_csv('supermarket_sales.csv')

print(df.shape)#check the shape of the dataset
df.info()#check information about the dataset
print(df.describe())#check summary statistics of the dataset
print(df.head(5))#check first 5 rows of the dataset
df['Date'] = pd.to_datetime(df['Date'])#convert Date column to datetime format

print(df.isnull().sum())#check null values in each column
print(((df['cogs'] + df['Tax 5%']) - df['Sales']).abs().max())#check the maximum absolute difference between cogs, Tax 5%, and Sales
print(df.duplicated().sum())#check for duplicate rows in the dataset

print(df[['cogs','Tax 5%','Sales']].head())#check first 5 rows of cogs, Tax 5% and Sales columns

sales_by_branch = df.groupby('Branch')['Sales'].sum()#group by Branch and sum the Sales column
print(sales_by_branch)#print the total sales by branch

sales_by_product = df.groupby('Product line')['Sales'].sum().sort_values(ascending=False)
print(sales_by_product)#group by Product line and sum the Sales column, then sort in descending order

sales_by_payment = df.groupby('Payment')['Sales'].sum().sort_values(ascending=False)
print(sales_by_payment)#group by Payment and sum the Sales column, then sort in descending order    

df['Month'] = df['Date'].dt.month#extract month from Date column and create a new column Month
sales_by_month = df.groupby('Month')['Sales'].sum()#group by Month and sum the Sales column
print(sales_by_month)#print the total sales by month    

print(df['Time'].head())#check first 5 rows of Time column

df['Hour'] = pd.to_datetime(df['Time'], format='%I:%M:%S %p').dt.hour
sales_by_hour = df.groupby('Hour')['Sales'].sum().sort_values(ascending=False)
print(sales_by_hour)

pivot = df.pivot_table(values='Sales', index='Branch', columns='Product line', aggfunc='sum')
print(pivot)
print(df['Payment'].value_counts())

import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs('images', exist_ok=True)  # creates an images folder if missing
sns.set_theme(style='whitegrid')

# Chart 1: Sales by branch
sales_by_branch.plot(kind='bar', color='steelblue')
plt.title('Total Sales by Branch')
plt.xlabel('Branch')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('images/sales_by_branch.png')
plt.show()

# Chart 2: Sales by product line
sales_by_product.plot(kind='barh', color='seagreen')
plt.title('Total Sales by Product Line')
plt.xlabel('Total Sales')
plt.ylabel('Product Line')
plt.tight_layout()
plt.savefig('images/sales_by_product_line.png')
plt.show()

# Chart 3: Total Sales by Branch and Product Line
plt.figure(figsize=(12, 5))
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='YlGnBu', linewidths=0.5)
plt.title('Total Sales by Branch and Product Line')
plt.xlabel('Product Line')
plt.ylabel('Branch')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('images/heatmap_branch_product.png')
plt.show()

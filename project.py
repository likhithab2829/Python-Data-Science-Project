# Import Libraries
import pandas as pd
import numpy as np

# Create Dataset
data = {
    'OrderID': [101,102,103,104,105],
    'Product': ['Laptop','Chair','Phone','Table','Headphones'],
    'Category': ['Electronics','Furniture','Electronics','Furniture','Electronics'],
    'Quantity': [2,5,3,2,4],
    'Price': [50000,2000,30000,7000,1500],
    'Region': ['South','North','East','West','South']
}

# Create DataFrame
df = pd.DataFrame(data)

# Add Sales Column using NumPy
df['Sales'] = np.array(df['Quantity'] * df['Price'])

# Display Dataset
print("Dataset:")
print(df)

# Basic Information
print("\nDataset Information:")
print(df.info())

# Statistical Analysis
print("\nStatistics:")
print(df.describe())

# Total Sales
total_sales = np.sum(df['Sales'])
print("\nTotal Sales:", total_sales)

# Average Sales
avg_sales = np.mean(df['Sales'])
print("Average Sales:", avg_sales)

# Maximum Sales
max_sales = np.max(df['Sales'])
print("Maximum Sales:", max_sales)

# Filter Electronics Products
electronics = df[df['Category'] == 'Electronics']
print("\nElectronics Products:")
print(electronics)

# Group By Region
region_sales = df.groupby('Region')['Sales'].sum()
print("\nRegion-wise Sales:")
print(region_sales)

# Sort by Sales
sorted_sales = df.sort_values(by='Sales', ascending=False)
print("\nSorted Sales:")
print(sorted_sales)

# Add Profit Column
df['Profit'] = df['Sales'] * 0.15

print("\nFinal Dataset:")
print(df)
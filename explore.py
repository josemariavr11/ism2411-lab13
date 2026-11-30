# ISM2411 Lab 13 - Retail Sales Explorer

# Reflection Questions

# 1. A boolean filter selects rows that meet a specific
# condition and excludes rows that do not meet it.

# 2. df["revenue"] returns a Series, while df[["revenue"]]
# returns a DataFrame. This matters when we need to work
# with a specific data structure.

# 3. Pandas allows us to automate data analysis and repeat
# the same process without manually performing each step.

import pandas as pd

# Exercise 1 - Load the data
df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2 - Filter by region
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# Exercise 3 - Top 5 by revenue
print(df.sort_values('revenue', ascending=False).head(5))

# Exercise 4 - Two-condition filter
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

# Exercise 5 - Create a new column
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# Exercise 6 - Unique values
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7 - Select columns
selected = df[['region', 'product', 'revenue']]

print(selected.shape)

# Exercise 8 - Save the DataFrame
df.to_csv('data/explored.csv', index=False)

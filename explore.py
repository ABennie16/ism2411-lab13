#1. A boolean filter checks each row for a true/false condition and only keeps the rows that pass, like grabbing just the South rows.
#2. df["revenue"] gives you a single column of values (a Series), and df[["revenue"]] gives you a mini table (a DataFrame). It matters when something expects a table, like a machine learning model.
#3. With pandas I can rerun the same script on new data in seconds, instead of redoing everything by hand in Excel.


print("--- Exercise 1 ---")

import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.shape)
print(df.head())
print(df.columns.tolist())
print(df.dtypes)

print("--- Exercise 2 ---")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

print("--- Exercise 3 ---")

top_5 = df.sort_values('revenue', ascending=False).head(5)

print(top_5)

print("--- Exercise 4 ---")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south)

print("--- Exercise 5 ---")

df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())

print("--- Exercise 6 ---")

print(df['region'].unique())

print("--- Exercise 7 ---")

df_subset = df[['region', 'product', 'revenue']]

print(df_subset.shape)

print("--- Exercise 8 ---")

df.to_csv('data/explored.csv', index=False)
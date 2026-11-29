# self assessment
# 1. A boolean filter checks every row in a dataset against a true-or-false condition and returns only when it is true. It's basically a yes or no question that you ask every row in your spreadsheet. Yes means it stays and no means its gone
# 2. df["revenue"] gives you a single, 1D list of numbers (a Series), while df[["revenue"]] gives you a 2D mini-table with a column header. It matters when a function requires a table as input or when you just want to run quick math or filters on a single column.
# 3. Pandas turns the your whole workflow into a reusable scrip that runs quickly without annoying manual work that excel requires. it also can work with large amounts of data without freezing or slowing down your computer.

# exercise 1
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# exercise 2
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# exercise 3
print(df.sort_values('revenue', ascending=False).head(5))

# exercise 4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# exercise 5
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# exercise 6
print(df['region'].unique())
print(df['region'].value_counts())

# exercise 7
subset = df[['region', 'product', 'quantity']]
print(subset.shape)

# exercise 8
df.to_csv('data/explored.csv', index=False)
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


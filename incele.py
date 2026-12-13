import pandas as pd

df = pd.read_csv("data/LinkedIn_RDB_three-selected-columns.csv")

print(df.shape)
print(df.columns)
print(df.head())
print(df.isnull().sum())

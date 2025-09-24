import pandas as pd

df=pd.read_json('../data_processing/source/SalesTransactions.json',encoding='utf-8',dtype='unicode')
print(df)
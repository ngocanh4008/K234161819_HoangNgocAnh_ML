import pandas as pd

def minmax_df(df, minValue, maxValue):
    order_total = df.groupby('OrderID').apply(
        lambda x: (x['UnitPrice'] * x['Quantity'] * (1 - x['Discount'])).sum()
    )

    valid_orders = order_total[(order_total >= minValue) & (order_total <= maxValue)]
    unique = df[df['OrderID'].isin(valid_orders.index)]
    return unique

df = pd.read_csv('../data_processing/source/SalesTransactions.csv')
minValue = float(input('Enter the minimum price: '))
maxValue = float(input('Enter the maximum price: '))
result = minmax_df(df, minValue, maxValue)
print(f"Danh sách các hóa đơn trong phạm vi từ {minValue} đến {maxValue} là:\n", result)

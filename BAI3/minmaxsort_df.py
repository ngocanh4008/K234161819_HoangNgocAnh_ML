import pandas as pd

def filter_orders(df, minValue, maxValue, sortType=True):
    order_total = df.groupby('OrderID').apply(
        lambda x: (x['UnitPrice'] * x['Quantity'] * (1 - x['Discount'])).sum()
    )
    order_total = order_total.reset_index(name='TotalValue')
    filtered = order_total[(order_total['TotalValue'] >= minValue) &
                           (order_total['TotalValue'] <= maxValue)]
    filtered = filtered.sort_values(by='TotalValue', ascending=sortType).reset_index(drop=True)

    return filtered

df = pd.read_csv('../data_processing/source/SalesTransactions.csv')
minValue = float(input("Enter the minimum price: "))
maxValue = float(input("Enter the maximum price: "))
sortType = input("Sort ascending? (y/n): ").lower() == 'y'

result = filter_orders(df, minValue, maxValue, sortType)
print("Danh sách hóa đơn thỏa điều kiện:\n", result)

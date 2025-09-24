import sqlite3
import pandas as pd

def get_customers_with_invoices(db_path, N):
    try:
        conn = sqlite3.connect(db_path)
        query = """
        SELECT c.CustomerId, c.FirstName, c.LastName, COUNT(i.InvoiceId) AS InvoiceCount
        FROM Customer c
        JOIN Invoice i ON c.CustomerId = i.CustomerId
        GROUP BY c.CustomerId, c.FirstName, c.LastName
        HAVING COUNT(i.InvoiceId) >= ?
        ORDER BY InvoiceCount DESC;
        """
        df = pd.read_sql_query(query, conn, params=(N,))
        conn.close()
        return df
    except Exception as e:
        print("Error occurred -", e)
        return pd.DataFrame()

db_path = r"../databases/Chinook_Sqlite.sqlite"
N = int(input("Nhập số lượng Invoice tối thiểu: "))
result = get_customers_with_invoices(db_path, N)

print("Danh sách khách hàng có số Invoice >= ", N)
print(result)
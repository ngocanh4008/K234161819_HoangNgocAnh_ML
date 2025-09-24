import sqlite3
import pandas as pd

# Khởi tạo trước để tránh lỗi NameError
sqliteConnection = None

try:
    # Kết nối đến DB và tạo cursor
    sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
    cursor = sqliteConnection.cursor()
    print("DB Init")

    # Truy vấn dữ liệu
    query = "SELECT * FROM InvoiceLine LIMIT 5;"
    cursor.execute(query)

    # Lấy dữ liệu + tên cột
    data = cursor.fetchall()
    col_names = [description[0] for description in cursor.description]

    # Đưa vào DataFrame
    df = pd.DataFrame(data, columns=col_names)
    print(df)

    # Đóng cursor
    cursor.close()

except sqlite3.Error as error:
    print("Error occurred - ", error)

finally:
    if sqliteConnection:   # chỉ đóng nếu biến đã được gán
        sqliteConnection.close()
        print("SQLite Connection closed")

import mysql.connector

print("Connecting...")
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="expense_manager",
    connection_timeout=5
)
print("Connected ✅")
connection.close()

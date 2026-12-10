import snowflake.connector as sc

# Configure the Connection
conn = sc.connect(
    user="YOUR_USERNAME",
    password="YOUR_PASSWORD",
    account="YOUR_ACCOUNT_ID",
    warehouse="YOUR_WAREHOUSE",
    database="YOUR_DATABASE",
    schema="YOUR_SCHEMA",
)

# Open a Cursor
cursor = conn.cursor()

# Execute a Query
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER,
        amount INTEGER,
        country STRING
    )
    """
)

#Insert a record 
try:
    cursor.execute(
        """
        INSERT INTO orders(order_id, amount, country)
        VALUES(%s, %s, %s)
        """,
        (3, 100, "IN")     
    )
    print("Insert successful")
except Exception as e:
    print(f"Insert failed: {e}")

#Select Data from table 
cursor.execute(
    "SELECT order_id, amount, country FROM orders"
)
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close Cursor
cursor.close()
conn.close()
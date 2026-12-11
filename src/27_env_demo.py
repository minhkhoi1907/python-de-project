import os
import snowflake.connector as sc
from dotenv import load_dotenv

# Nạp biến từ file .env
load_dotenv()

# Configure the Connection
conn = sc.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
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
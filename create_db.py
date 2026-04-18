import psycopg2

conn = psycopg2.connect("host=localhost port=5432 user=postgres password=tiger")
conn.autocommit = True
cursor = conn.cursor()
cursor.execute("CREATE DATABASE devtrack;")
cursor.close()
conn.close()
print("Database created successfully")
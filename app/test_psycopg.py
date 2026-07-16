import psycopg

print("Connecting...")

conn = psycopg.connect(
    host="localhost",
    dbname="faceauth",
    user="postgres",
    password="password",
    connect_timeout=5,
)

print("Connected!")

cur = conn.cursor()

print("Executing...")

cur.execute("SELECT 1")

print(cur.fetchone())

conn.close()

print("Done")
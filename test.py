from configu.database import get_connection

print("Program Started")

try:
    conn = get_connection()

    print("Connection Created")

    if conn.is_connected():
        print("Database Connected Successfully")

    conn.close()

except Exception as e:
    print("Error:", e)

print("Program End")
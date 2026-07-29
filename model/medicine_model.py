from configu.database import get_connection

class MedicineModel:

    def add_medicine(self, name, company, category, batch, price, quantity, expiry):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO medicines
        (medicine_name, company, category, batch_no, price, quantity, expiry_date)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """

        values = (name, company, category, batch, price, quantity, expiry)

        cursor.execute(query, values)

        conn.commit()

        conn.close()

        print("Medicine Added Successfully")
    def get_all_medicines(self):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("SELECT * FROM medicines")

        data = cursor.fetchall()

        conn.close()

        return data

    
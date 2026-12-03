
import sqlite3

def connect():
    return sqlite3.connect("medicine.db")

def create_table():
    con = connect()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            dosage TEXT,
            reminder_time TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    con.commit()
    con.close()

def add_medicine(name, dosage, reminder_time):
    con = connect()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO medicines (name, dosage, reminder_time) VALUES (?, ?, ?)",
        (name, dosage, reminder_time)
    )

    con.commit()
    con.close()

def get_medicines():
    con = connect()
    cur = con.cursor()

    cur.execute("SELECT * FROM medicines")
    data = cur.fetchall()

    con.close()
    return data

def mark_taken(medicine_id):
    con = connect()
    cur = con.cursor()

    cur.execute(
        "UPDATE medicines SET status='Taken' WHERE id=?",
        (medicine_id,)
    )

    con.commit()
    con.close()
  

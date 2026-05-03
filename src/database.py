import sqlite3

def init_db():
    conn = sqlite3.connect('invoices.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS invoices 
                      (invoice_no TEXT, total REAL, date TEXT, file_name TEXT)''')
    conn.commit()
    conn.close()

def save_to_db(data):
    conn = sqlite3.connect('invoices.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO invoices VALUES (?, ?, ?, ?)", 
                   (data['invoice_no'], data['total_amount'], data['date'], data.get('filename', 'unknown')))
    conn.commit()
    conn.close()
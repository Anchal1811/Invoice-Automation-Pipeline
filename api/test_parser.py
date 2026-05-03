from fastapi import FastAPI
import sqlite3
import os

app = FastAPI()
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "invoices.db")

@app.get("/")
def home():
    return {"message": "Invoice Processing API is Online"}

@app.get("/invoices")
def get_invoices():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM invoices")
    data = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return {"status": "success", "count": len(data), "data": data}
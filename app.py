from flask import Flask, render_template, request
import sqlite3
import pandas as pd
import download_db

app = Flask(__name__)

DB_FILE = "nifty_csv_only.db"

def get_symbols():
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql("SELECT DISTINCT tradingsymbol FROM stock_data", conn)
    conn.close()
    return df["tradingsymbol"].tolist()

def get_stock_data(symbol):
    conn = sqlite3.connect(DB_FILE)
    query = """
    SELECT date, open, high, low, close
    FROM stock_data
    WHERE tradingsymbol = ?
    ORDER BY date
    """
    df = pd.read_sql(query, conn, params=(symbol,))
    conn.close()
    return df

@app.route("/", methods=["GET", "POST"])
def index():
    symbols = get_symbols()
    selected = None
    table_data = None

    if request.method == "POST":
        selected = request.form.get("symbol")
        df = get_stock_data(selected)
        table_data = df.to_dict(orient="records")
        columns = df.columns.tolist()
        return render_template("index.html", symbols=symbols, table_data=table_data, columns=columns, selected=selected)

    return render_template("index.html", symbols=symbols, table_data=None, columns=[], selected=selected)

if __name__ == "__main__":
    app.run(debug=True)
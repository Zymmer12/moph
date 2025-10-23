import streamlit as st
import requests
import sqlite3
from datetime import datetime

st.title("💱 แปลงค่าเงิน")

# ✅ อ่าน key จาก secrets
api_key = st.secrets["api"]["key"]

amount = st.number_input("จำนวนเงิน", min_value=0.0, value=100.0)
col1, col2 = st.columns(2)
with col1:
    from_currency = st.selectbox("จากสกุล", ["THB", "USD", "CNY", "KRW", "JPY", "EUR"], index=1)
with col2:
    to_currency = st.selectbox("ไปยังสกุล", ["THB", "USD", "CNY", "KRW", "JPY", "EUR"], index=0)

if st.button("แปลงค่าเงิน"):
    try:
        url = f"https://api.freecurrencyapi.com/v1/latest?apikey={api_key}&base_currency={from_currency}"
        res = requests.get(url, timeout=5)
        data = res.json()
        rate = data["data"][to_currency]
        result = amount * rate
        st.success(f"{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}")

        # --- บันทึกประวัติลง SQLite ---
        conn = sqlite3.connect("currency.db")
        cur = conn.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            datetime TEXT,
            from_currency TEXT,
            to_currency TEXT,
            amount REAL,
            result REAL
        )""")
        cur.execute("INSERT INTO history (datetime, from_currency, to_currency, amount, result) VALUES (?, ?, ?, ?, ?)",
                    (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), from_currency, to_currency, amount, result))
        conn.commit()
        conn.close()

    except Exception as e:
        st.error(f"เกิดข้อผิดพลาด: {e}")

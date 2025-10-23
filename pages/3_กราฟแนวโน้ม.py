import streamlit as st
import requests
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

st.title("📈 กราฟแนวโน้มค่าเงินย้อนหลัง")

# ดึง API Key จาก secrets.toml
api_key = st.secrets["api"]["key"]

# เลือกสกุลเงิน และจำนวนวันย้อนหลัง
currency = st.selectbox("เลือกสกุลเงินเทียบ USD", ["THB", "CNY", "KRW", "JPY", "EUR"])
days = st.slider("จำนวนวันย้อนหลัง", 5, 30, 14)

# กำหนดช่วงวันที่
end_date = datetime.now()
start_date = end_date - timedelta(days=days)

try:
    url = (
        f"https://api.freecurrencyapi.com/v1/historical"
        f"?apikey={api_key}&currencies={currency}&base_currency=USD"
        f"&date_from={start_date.strftime('%Y-%m-%d')}&date_to={end_date.strftime('%Y-%m-%d')}"
    )
    response = requests.get(url, timeout=5)
    data = response.json()

    if "data" in data and data["data"]:
        # สร้าง DataFrame จากข้อมูล
        df = pd.DataFrame([
            {"date": datetime.strptime(d, "%Y-%m-%d"), "rate": v[currency]}
            for d, v in data["data"].items()
        ]).sort_values("date")

        # สร้าง figure แยกจาก pyplot
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(df["date"], df["rate"], marker="o", linestyle="-", color="teal")
        ax.set_title(f"แนวโน้มค่าเงิน {currency}/USD")
        ax.set_xlabel("วันที่")
        ax.set_ylabel("อัตราแลกเปลี่ยน")
        ax.grid(True)
        fig.autofmt_xdate(rotation=45)  # หมุนวันที่ให้อ่านง่าย

        st.pyplot(fig)

    else:
        st.warning("ไม่พบข้อมูลกราฟย้อนหลังสำหรับสกุลเงินนี้")

except Exception as e:
    st.error(f"เกิดข้อผิดพลาด: {e}")

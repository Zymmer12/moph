import streamlit as st
import sqlite3
import pandas as pd

st.title("📊 ประวัติการแปลงค่าเงิน")

conn = sqlite3.connect('db.sqlite')

df = pd.read_sql_query("SELECT * FROM history ORDER BY id DESC", conn)

if len(df) == 0:
    st.warning("ยังไม่มีประวัติการแปลงค่าเงิน")
else:
    df_display = df[['from_currency', 'to_currency', 'amount', 'result', 'rate', 'created_at']]
    df_display.columns = ['จาก', 'ไปยัง', 'จำนวน', 'ผลลัพธ์', 'อัตราแลกเปลี่ยน', 'วันที่']
    st.dataframe(df_display, use_container_width=True)

    # ปุ่มลบทั้งหมด
    if st.button("🗑 ล้างประวัติทั้งหมด"):
        conn.execute("DELETE FROM history")
        conn.commit()
        st.success("ลบประวัติเรียบร้อยแล้ว! กรุณารีเฟรชหน้า")

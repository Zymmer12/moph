import streamlit as st
import pandas as pd
import requests
import json

# 🔹 รายชื่อจังหวัด + รหัสจังหวัด
province_list = {
    "กรุงเทพมหานคร": "10",
    "สมุทรปราการ": "11",
    "ภูเก็ต": "83",
    "ชลบุรี": "20",
    "เชียงใหม่": "50",
    # เพิ่มจังหวัดอื่น ๆ ตามต้องการ
}

@st.cache_data
def load_data(year="2565", province="83"):
    url = "https://opendata.moph.go.th/api/report_data"
    payload = {
        "tableName": "s_cigarette3year11",
        "year": year,
        "province": province,
        "type": "json"
    }
    resp = requests.post(url, json=payload, headers={"Content-Type": "application/json"})
    if resp.status_code in [200, 201]:
        try:
            data = resp.json()
            if isinstance(data, str):
                data = json.loads(data)
            df = pd.DataFrame(data)

            # 🔹 เปลี่ยนชื่อคอลัมน์ให้เข้าใจง่าย
            rename_cols = {
                "result1_1": "ปอดอุดกั้นเรื้อรัง (ชาย)",
                "result1_2": "ปอดอุดกั้นเรื้อรัง (หญิง)",
                "result2_1": "มะเร็งปอด (ชาย)",
                "result2_2": "มะเร็งปอด (หญิง)",
                "result3_1": "เบาหวาน (ชาย)",
                "result3_2": "เบาหวาน (หญิง)",
                "result4_1": "หลอดเลือดสมอง (ชาย)",
                "result4_2": "หลอดเลือดสมอง (หญิง)",
                "result5_1": "มะเร็งอื่นๆ (ชาย)",
                "result5_2": "มะเร็งอื่นๆ (หญิง)",
                "result6_1": "ความดันโลหิตสูง (ชาย)",
                "result6_2": "ความดันโลหิตสูง (หญิง)"
            }
            df.rename(columns=rename_cols, inplace=True)
            return df

        except Exception as e:
            st.error(f"แปลง JSON ไม่สำเร็จ: {e}")
            st.text(resp.text)
            return pd.DataFrame()
    else:
        st.error(f"โหลดข้อมูลไม่สำเร็จ: {resp.status_code}")
        st.text(resp.text)
        return pd.DataFrame()

st.title("🚬 ข้อมูลการสูบบุหรี่ (เลือกจังหวัดได้)")

# 🔽 เลือกปี
year = st.selectbox("เลือกปี", ["2565", "2566", "2567", "2568"], index=0)

# 🔽 เลือกจังหวัด
province_name = st.selectbox("เลือกจังหวัด", list(province_list.keys()))
province_code = province_list[province_name]

df = load_data(year, province_code)

if not df.empty:
    st.subheader(f"📋 ตารางข้อมูล ปี {year} จังหวัด {province_name}")
    st.dataframe(df)
else:
    st.warning("ไม่มีข้อมูลสำหรับปี/จังหวัดที่เลือก")

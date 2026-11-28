import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(layout="wide")

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model_attrition.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

st.sidebar.markdown("#### Halaman Prediksi 💡")
st.title("Prediksi Risiko Employee Attrition")
st.write("Masukkan data profil karyawan di bawah ini untuk memprediksi potensi pengunduran diri (*resign*).")

st.subheader("Input Data Karyawan")
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Usia Karyawan (Tahun)", min_value=18, max_value=65, value=30, step=1)
    job_level = st.selectbox("Jenjang Jabatan (Job Level)", ["Junior", "Mid", "Senior", "Lead", "Manager"])

with col2:
    salary = st.number_input("Gaji Bulanan / Salary (USD)", min_value=1000, max_value=50000, value=7500, step=100)
    years_at_company = st.number_input("Lama Bekerja di Perusahaan (Tahun)", min_value=0, max_value=40, value=5, step=1)

level_mapping = {
    "Junior": 0,
    "Mid": 1,
    "Senior": 2,
    "Lead": 3,
    "Manager": 4
}

if st.button("Prediksi Status Attrition", type="primary"):
    data_baru = pd.DataFrame([{
        "age": age,
        "job_level_encoded": level_mapping[job_level],
        "salary": salary,
        "years_at_company": years_at_company
    }])
    
    prediksi = model.predict(data_baru)[0]
    probabilitas = model.predict_proba(data_baru)[0]
    
    st.subheader("Hasil Prediksi")
    if prediksi == 1:
        st.warning(f"⚠️ **Berisiko Resign (Attrition: Yes)** — Probabilitas: {probabilitas[1]*100:.1f}%")
    else:
        st.success(f"✅ **Cenderung Bertahan (Attrition: No)** — Probabilitas: {probabilitas[0]*100:.1f}%")
        
    with st.expander("Lihat data yang dikirim ke model"):
        st.dataframe(data_baru, use_container_width=True)
        
    st.caption("Hasil merupakan estimasi model machine learning berdasarkan pola pada data latih.")

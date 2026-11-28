import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title="Prediksi Attrition", page_icon="💡", layout="wide")

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model_attrition.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

st.sidebar.markdown("### 💡 Simulasi Prediksi")
st.sidebar.write("Atur parameter profil karyawan untuk melihat hasil prediksi model Random Forest.")

st.title("💡 Prediksi Risiko Employee Attrition")
st.write("Masukkan profil karyawan di bawah ini untuk memprediksi potensi pengunduran diri (*resign*).")

col_input, col_hasil = st.columns([1.2, 1], gap="large")

with col_input:
    with st.container(border=True):
        st.subheader("📝 Input Profil Karyawan")
        age = st.slider("Usia Karyawan (Tahun)", min_value=18, max_value=65, value=30, step=1)
        job_level = st.selectbox("Jenjang Jabatan (Job Level)", ["Junior", "Mid", "Senior", "Lead", "Manager"])
        salary = st.number_input("Gaji Bulanan / Salary (USD)", min_value=1000, max_value=50000, value=7500, step=250)
        years_at_company = st.slider("Lama Bekerja di Perusahaan (Tahun)", min_value=0, max_value=40, value=5, step=1)
        
        tombol_prediksi = st.button("🚀 Jalankan Prediksi", type="primary", use_container_width=True)

level_mapping = {
    "Junior": 0,
    "Mid": 1,
    "Senior": 2,
    "Lead": 3,
    "Manager": 4
}

with col_hasil:
    with st.container(border=True):
        st.subheader("📊 Hasil Analisis Prediksi")
        
        if tombol_prediksi:
            data_baru = pd.DataFrame([{
                "age": age,
                "job_level_encoded": level_mapping[job_level],
                "salary": salary,
                "years_at_company": years_at_company
            }])
            
            prediksi = model.predict(data_baru)[0]
            probabilitas = model.predict_proba(data_baru)[0]
            prob_resign = float(probabilitas[1])
            prob_bertahan = float(probabilitas[0])
            
            if prediksi == 1:
                st.error("⚠️ **BERISIKO RESIGN (Attrition: Yes)**")
                st.metric("Probabilitas Resign", f"{prob_resign*100:.1f}%", delta="Perlu Perhatian HR", delta_color="inverse")
                st.progress(prob_resign, text=f"Tingkat Risiko Resign: {prob_resign*100:.1f}%")
            else:
                st.success("✅ **CENDERUNG BERTAHAN (Attrition: No)**")
                st.metric("Probabilitas Bertahan", f"{prob_bertahan*100:.1f}%", delta="Aman / Stabil")
                st.progress(prob_bertahan, text=f"Tingkat Retensi (Bertahan): {prob_bertahan*100:.1f}%")
                
            with st.expander("🔍 Lihat Detail Data Input Model"):
                st.dataframe(
                    data_baru,
                    use_container_width=True,
                    column_config={
                        "salary": st.column_config.NumberColumn("Salary (USD)", format="$%d")
                    }
                )
        else:
            st.info("Silakan atur profil karyawan di panel sebelah kiri, lalu klik tombol **🚀 Jalankan Prediksi**.")

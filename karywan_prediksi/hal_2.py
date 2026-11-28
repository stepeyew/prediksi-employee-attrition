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

# 1. Inisialisasi st.session_state agar nilai input & hasil tidak hilang saat pindah halaman
if "input_age" not in st.session_state:
    st.session_state.input_age = 30
if "input_job_level" not in st.session_state:
    st.session_state.input_job_level = "Junior"
if "input_salary" not in st.session_state:
    st.session_state.input_salary = 7500
if "input_years" not in st.session_state:
    st.session_state.input_years = 5
if "hasil_prediksi" not in st.session_state:
    st.session_state.hasil_prediksi = None

st.sidebar.markdown("### 💡 Simulasi Prediksi")
st.sidebar.write("Data input dan hasil prediksi Anda akan tetap tersimpan meskipun Anda berpindah ke halaman lain.")

st.title("💡 Prediksi Risiko Employee Attrition")
st.write("Masukkan profil karyawan di bawah ini untuk memprediksi potensi pengunduran diri (*resign*).")

col_input, col_hasil = st.columns([1.2, 1], gap="large")

level_options = ["Junior", "Mid", "Senior", "Lead", "Manager"]
level_mapping = {
    "Junior": 0,
    "Mid": 1,
    "Senior": 2,
    "Lead": 3,
    "Manager": 4
}

with col_input:
    with st.container(border=True):
        st.subheader("📝 Input Profil Karyawan")
        
        # Mengambil nilai awal dari session_state
        age = st.slider(
            "Usia Karyawan (Tahun)",
            min_value=18, max_value=65,
            value=st.session_state.input_age,
            step=1
        )
        job_level = st.selectbox(
            "Jenjang Jabatan (Job Level)",
            options=level_options,
            index=level_options.index(st.session_state.input_job_level)
        )
        salary = st.number_input(
            "Gaji Bulanan / Salary (USD)",
            min_value=1000, max_value=50000,
            value=st.session_state.input_salary,
            step=250
        )
        years_at_company = st.slider(
            "Lama Bekerja di Perusahaan (Tahun)",
            min_value=0, max_value=40,
            value=st.session_state.input_years,
            step=1
        )
        
        # Langsung simpan perubahan input ke session_state meskipun tombol belum ditekan
        st.session_state.input_age = age
        st.session_state.input_job_level = job_level
        st.session_state.input_salary = salary
        st.session_state.input_years = years_at_company
        
        col_btn1, col_btn2 = st.columns([2, 1])
        with col_btn1:
            tombol_prediksi = st.button("🚀 Jalankan Prediksi", type="primary", use_container_width=True)
        with col_btn2:
            tombol_reset = st.button("🔄 Reset", use_container_width=True)

# Jika tombol Reset ditekan, kembalikan ke nilai default
if tombol_reset:
    st.session_state.input_age = 30
    st.session_state.input_job_level = "Junior"
    st.session_state.input_salary = 7500
    st.session_state.input_years = 5
    st.session_state.hasil_prediksi = None
    st.rerun()

# Jika tombol Prediksi ditekan, hitung dan simpan hasilnya ke session_state
if tombol_prediksi:
    data_baru = pd.DataFrame([{
        "age": age,
        "job_level_encoded": level_mapping[job_level],
        "salary": salary,
        "years_at_company": years_at_company
    }])
    
    prediksi = int(model.predict(data_baru)[0])
    probabilitas = model.predict_proba(data_baru)[0]
    
    st.session_state.hasil_prediksi = {
        "prediksi": prediksi,
        "prob_bertahan": float(probabilitas[0]),
        "prob_resign": float(probabilitas[1]),
        "data_baru": data_baru
    }

# Menampilkan hasil dari session_state (tetap muncul walau habis pindah halaman)
with col_hasil:
    with st.container(border=True):
        st.subheader("📊 Hasil Analisis Prediksi")
        
        if st.session_state.hasil_prediksi is not None:
            res = st.session_state.hasil_prediksi
            
            if res["prediksi"] == 1:
                st.error("⚠️ **BERISIKO RESIGN (Attrition: Yes)**")
                st.metric("Probabilitas Resign", f"{res['prob_resign']*100:.1f}%", delta="Perlu Perhatian HR", delta_color="inverse")
                st.progress(res["prob_resign"], text=f"Tingkat Risiko Resign: {res['prob_resign']*100:.1f}%")
            else:
                st.success("✅ **CENDERUNG BERTAHAN (Attrition: No)**")
                st.metric("Probabilitas Bertahan", f"{res['prob_bertahan']*100:.1f}%", delta="Aman / Stabil")
                st.progress(res["prob_bertahan"], text=f"Tingkat Retensi (Bertahan): {res['prob_bertahan']*100:.1f}%")
                
            with st.expander("🔍 Lihat Detail Data Input Model"):
                st.dataframe(
                    res["data_baru"],
                    use_container_width=True,
                    column_config={
                        "salary": st.column_config.NumberColumn("Salary (USD)", format="$%d")
                    }
                )
        else:
            st.info("Silakan atur profil karyawan di panel sebelah kiri, lalu klik tombol **🚀 Jalankan Prediksi**.")

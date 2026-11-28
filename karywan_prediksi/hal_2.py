import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(page_title="Prediksi Attrition", page_icon="💡", layout="wide")

st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
    }
</style>
""", unsafe_allow_html=True)

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model_attrition.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# Inisialisasi Session State agar input & hasil tidak hilang saat pindah halaman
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
st.sidebar.info("Data input dan hasil prediksi Anda tersimpan otomatis selama sesi berlangsung.")

st.title("💡 Prediksi Risiko Employee Attrition")
st.write("Atur parameter profil karyawan untuk melihat probabilitas risiko *resign* secara visual.")

col_input, col_hasil = st.columns([1.1, 1.1], gap="large")

level_options = ["Junior", "Mid", "Senior", "Lead", "Manager"]
level_mapping = {"Junior": 0, "Mid": 1, "Senior": 2, "Lead": 3, "Manager": 4}

with col_input:
    with st.container(border=True):
        st.subheader("📝 Profil Karyawan")
        
        age = st.slider("Usia Karyawan (Tahun)", 18, 65, value=st.session_state.input_age, step=1)
        job_level = st.selectbox("Jenjang Jabatan (Job Level)", level_options, index=level_options.index(st.session_state.input_job_level))
        salary = st.number_input("Gaji Bulanan / Salary (USD)", 1000, 50000, value=st.session_state.input_salary, step=250)
        years_at_company = st.slider("Lama Bekerja di Perusahaan (Tahun)", 0, 40, value=st.session_state.input_years, step=1)
        
        st.session_state.input_age = age
        st.session_state.input_job_level = job_level
        st.session_state.input_salary = salary
        st.session_state.input_years = years_at_company
        
        st.markdown("<br>", unsafe_allow_html=True)
        btn1, btn2 = st.columns([2, 1])
        with btn1:
            tombol_prediksi = st.button("🚀 Analisis Risiko Sekarang", type="primary", use_container_width=True)
        with btn2:
            tombol_reset = st.button("🔄 Reset", use_container_width=True)

if tombol_reset:
    st.session_state.input_age = 30
    st.session_state.input_job_level = "Junior"
    st.session_state.input_salary = 7500
    st.session_state.input_years = 5
    st.session_state.hasil_prediksi = None
    st.rerun()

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

with col_hasil:
    with st.container(border=True):
        st.subheader("📊 Hasil & Indikator Risiko")
        
        if st.session_state.hasil_prediksi is not None:
            res = st.session_state.hasil_prediksi
            risiko_persen = res["prob_resign"] * 100
            
            # Gauge Chart Estetik (Speedometer)
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=risiko_persen,
                number={'suffix': "%", 'font': {'size': 36, 'color': '#1E293B'}},
                title={'text': "Probabilitas Risiko Resign", 'font': {'size': 15, 'color': '#64748B'}},
                gauge={
                    'axis': {'range': list((0, 100)), 'tickwidth': 1, 'tickcolor': "#CBD5E1"},
                    'bar': {'color': "#EF4444" if res["prediksi"] == 1 else "#10B981"},
                    'bgcolor': "white",
                    'borderwidth': 2,
                    'bordercolor': "#E2E8F0",
                    'steps': [
                        {'range': list((0, 50)), 'color': '#ECFDF5'},
                        {'range': list((50, 75)), 'color': '#FEF2F2'},
                        {'range': list((75, 100)), 'color': '#FEE2E2'}
                    ],
                    'threshold': {
                        'line': {'color': "#0F172A", 'width': 3},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            fig_gauge.update_layout(height=230, margin=dict(t=40, b=10, l=25, r=25))
            st.plotly_chart(fig_gauge, use_container_width=True)
            
            if res["prediksi"] == 1:
                st.error("⚠️ **Status: BERISIKO RESIGN (Attrition: Yes)**")
                st.caption("💡 **Rekomendasi HR:** Lakukan sesi *1-on-1* evaluasi kepuasan kerja, tinjau peluang promosi jenjang karier, atau sesuaikan paket kompensasi.")
            else:
                st.success("✅ **Status: CENDERUNG BERTAHAN (Attrition: No)**")
                st.caption("💡 **Rekomendasi HR:** Pertahankan *engagement* karyawan melalui program pengembangan kompetensi dan apresiasi kinerja berkala.")
                
            with st.expander("🔍 Lihat Detail Data Input Model"):
                st.dataframe(
                    res["data_baru"],
                    use_container_width=True,
                    column_config={"salary": st.column_config.NumberColumn("Salary (USD)", format="$%d")}
                )
        else:
            st.info("👈 Atur profil karyawan di sebelah kiri lalu klik **🚀 Analisis Risiko Sekarang** untuk melihat *Gauge Meter* prediksi.")

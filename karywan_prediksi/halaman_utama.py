import streamlit as st

st.set_page_config(page_title="HR Analytics & Attrition Prediction", page_icon="💼", layout="wide")

st.sidebar.markdown("### 💼 HR Analytics App")
st.sidebar.caption("UAS Data Mining — Stevany Putri")

# Hero Section Modern
st.markdown(
    """
    <div style="background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%); padding: 2rem; border-radius: 14px; color: white; margin-bottom: 1.5rem;">
        <h1 style="margin: 0; font-size: 2.1rem;">💼 Sistem Prediksi Employee Attrition</h1>
        <p style="margin-top: 0.5rem; font-size: 1.05rem; opacity: 0.92;">
            Dashboard analisis data SDM interaktif dan prediksi risiko pengunduran diri karyawan berbasis <b>Random Forest Classifier</b>.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Kartu Fitur Utama
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### 📊 Eksplorasi Data (EDA)")
        st.write("Visualisasi interaktif distribusi gaji, usia, masa kerja, dan tingkat *attrition* pada 1.000 data karyawan.")

with col2:
    with st.container(border=True):
        st.markdown("### 🤖 Model Ensemble")
        st.write("Menggunakan **Random Forest Classifier** (100 *Decision Trees*) yang telah diuji dan dibandingkan dengan *Decision Tree* tunggal.")

with col3:
    with st.container(border=True):
        st.markdown("### ⚡ Prediksi Real-Time")
        st.write("Simulasikan profil karyawan secara langsung untuk melihat status risiko *resign* beserta tingkat probabilitasnya.")

st.info("👈 Gunakan menu navigasi di **Sidebar sebelah kiri** untuk membuka halaman **EDA** atau **Prediksi Attrition**.")

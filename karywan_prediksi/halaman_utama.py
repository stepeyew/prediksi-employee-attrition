import streamlit as st

st.set_page_config(page_title="HR Analytics | Prediksi Attrition", page_icon="✨", layout="wide")

# Custom CSS untuk mempercantik tampilan keseluruhan
st.markdown("""
<style>
    /* Menyembunyikan elemen bawaan yang mengganggu saat presentasi */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Styling kartu container */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(79, 70, 229, 0.08);
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("### ✨ HR Analytics Pro")
st.sidebar.caption("UAS Data Mining • Stevany Putri")

# Hero Banner Estetik
st.markdown("""
<div style="
    background: linear-gradient(120deg, #312E81 0%, #4F46E5 55%, #0EA5E9 100%);
    padding: 2.4rem 2.2rem;
    border-radius: 20px;
    color: white;
    box-shadow: 0 10px 25px rgba(79, 70, 229, 0.2);
    margin-bottom: 1.8rem;
">
    <span style="background: rgba(255,255,255,0.18); padding: 4px 12px; border-radius: 20px; font-size: 0.82rem; font-weight: 600; letter-spacing: 0.5px;">
        MACHINE LEARNING • RANDOM FOREST CLASSIFIER
    </span>
    <h1 style="margin: 0.7rem 0 0.4rem 0; font-size: 2.2rem; font-weight: 700; color: white;">
        💼 Employee Attrition Intelligence
    </h1>
    <p style="margin: 0; font-size: 1.05rem; opacity: 0.92; max-width: 750px; line-height: 1.5;">
        Platform analitik interaktif untuk melakukan eksplorasi data (Exploratory Data Analysis) dan memprediksi potensi pengunduran diri (<i>(resign)</i>) karyawan menggunakan model Random Forest Classifier.
    </p>
</div>
""", unsafe_allow_html=True)

# 3 Kartu Fitur Utama
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    with st.container(border=True):
        st.markdown("#### 📊 Interactive EDA")
        st.write("Eksplorasi 1.000 data karyawan lengkap dengan filter jenjang jabatan, grafik interaktif, dan statistik deskriptif.")

with col2:
    with st.container(border=True):
        st.markdown("#### 🧠 Ensemble Modeling")
        st.write("Algoritma **Random Forest** (100 pohon keputusan) yang telah teruji lebih stabil dibanding *Decision Tree* tunggal.")

with col3:
    with st.container(border=True):
        st.markdown("#### 🎯 Smart HR Prediction")
        st.write("Simulasi profil karyawan dengan indikator *Gauge Meter* dan rekomendasi langkah retensi otomatis bagi tim HR.")

st.markdown("<br>", unsafe_allow_html=True)

# Ringkasan Performa Model di Beranda
with st.container(border=True):
    st.markdown("#### 📌 Ringkasan Performa Model Terpilih (Data Uji: 200 Karyawan)")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Algoritma Terpilih", "Random Forest")
    m2.metric("Accuracy", "52.0%")
    m3.metric("Precision", "53.0%")
    m4.metric("Recall", "67.3%")

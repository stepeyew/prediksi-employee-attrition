import streamlit as st

st.set_page_config(page_title="Prediksi Employee Attrition", layout="wide")

st.title("💼 Aplikasi Prediksi Employee Attrition")
st.write("Aplikasi analisis data SDM dan prediksi risiko pengunduran diri (*resign*) karyawan menggunakan algoritma Random Forest.")
st.sidebar.markdown("#### Halaman Utama 🏠")

st.info(
    "**Tentang Aplikasi:**\n"
    "- **Halaman EDA:** Menampilkan eksplorasi data karyawan, distribusi gaji, lama bekerja, serta proporsi karyawan yang *resign* vs bertahan.\n"
    "- **Halaman Prediksi Attrition:** Memprediksi apakah seorang karyawan berisiko mengundurkan diri berdasarkan usia, jabatan, gaji, dan masa kerja."
)

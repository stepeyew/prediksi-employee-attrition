import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

st.set_page_config(layout="wide")

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "dataset/11_employee_attrition.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

st.sidebar.markdown("#### Halaman EDA 🔍")
st.title("Exploratory Data Analysis (EDA)")
st.write("Eksplorasi data profil karyawan dan tingkat pengunduran diri (*attrition*)")

# Summary Card
kolom_angka = ["age", "salary", "years_at_company"]
jumlah_data = len(df)
jumlah_kolom = len(df.columns)
jumlah_missing = int(df.isna().sum().sum())

c1, c2, c3 = st.columns(3)
c1.metric("Jumlah Data Karyawan", jumlah_data)
c2.metric("Jumlah Atribut", jumlah_kolom)
c3.metric("Missing Values", jumlah_missing)

st.subheader("Sampel Data Karyawan")
st.dataframe(
    df.head(),
    use_container_width=True,
    column_config={
        "salary": st.column_config.NumberColumn("Salary (USD)", format="$%d")
    }
)

st.subheader("Statistik Deskriptif (Atribut Numerik)")
st.dataframe(df[kolom_angka].describe().T, use_container_width=True)

# Visualisasi 1: Proporsi Target Attrition
st.subheader("1. Perbandingan Jumlah Karyawan Bertahan vs Resign")
fig1, ax1 = plt.subplots(figsize=(5, 3))
sns.countplot(data=df, x="attrition", palette="Set2", ax=ax1)
ax1.set_title("Distribusi Status Attrition")
ax1.set_xlabel("Status Attrition (No = Bertahan, Yes = Resign)")
ax1.set_ylabel("Jumlah Karyawan")
st.pyplot(fig1, use_container_width=False)
plt.close(fig1)

# Visualisasi 2: Attrition berdasarkan Job Level
st.subheader("2. Status Attrition Berdasarkan Jenjang Jabatan (Job Level)")
fig2, ax2 = plt.subplots(figsize=(6, 3.2))
sns.countplot(
    data=df, x="job_level", hue="attrition",
    order=["Junior", "Mid", "Senior", "Lead", "Manager"],
    palette="Blues", ax=ax2
)
ax2.set_title("Perbandingan Attrition per Job Level")
ax2.set_xlabel("Jenjang Jabatan")
ax2.set_ylabel("Jumlah Karyawan")

# Pindahkan legenda ke luar area grafik (sebelah kanan atas)
ax2.legend(title="Attrition", bbox_to_anchor=(1.02, 1), loc="upper left")

st.pyplot(fig2, use_container_width=False)
plt.close(fig2)

# Visualisasi 3: Korelasi Antarvariabel Numerik
st.subheader("3. Korelasi Antarvariabel Numerik")
corr = df[kolom_angka].corr()
fig3, ax3 = plt.subplots(figsize=(4.5, 3))
sns.heatmap(corr, annot=True, cmap="Blues", vmin=-1, vmax=1, ax=ax3)
ax3.set_title("Matriks Korelasi")
st.pyplot(fig3, use_container_width=False)
plt.close(fig3)


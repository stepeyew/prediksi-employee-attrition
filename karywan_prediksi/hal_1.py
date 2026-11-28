import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="EDA - Employee Attrition", page_icon="🔍", layout="wide")

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "dataset/11_employee_attrition.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

st.sidebar.markdown("### 🔍 Filter Eksplorasi")
level_options = ["Junior", "Mid", "Senior", "Lead", "Manager"]
selected_levels = st.sidebar.multiselect(
    "Pilih Jenjang Jabatan (Job Level):",
    options=level_options,
    default=level_options
)

# Filter dataframe sesuai pilihan user
df_filtered = df[df["job_level"].isin(selected_levels)]

st.title("📊 Exploratory Data Analysis (EDA)")
st.write("Eksplorasi interaktif profil karyawan dan faktor pengunduran diri (*attrition*).")

# Summary Metrics dalam Container
kolom_angka = ["age", "salary", "years_at_company"]
c1, c2, c3, c4 = st.columns(4)
with c1:
    with st.container(border=True):
        st.metric("Total Karyawan", f"{len(df_filtered):,}")
with c2:
    with st.container(border=True):
        resign_rate = (df_filtered["attrition"] == "Yes").mean() * 100 if len(df_filtered) > 0 else 0
        st.metric("Tingkat Resign", f"{resign_rate:.1f}%")
with c3:
    with st.container(border=True):
        avg_salary = df_filtered["salary"].mean() if len(df_filtered) > 0 else 0
        st.metric("Rata-rata Gaji", f"${avg_salary:,.0f}")
with c4:
    with st.container(border=True):
        st.metric("Missing Values", int(df_filtered.isna().sum().sum()))

# Tab Interaktif untuk Tabel & Visualisasi
tab1, tab2 = st.tabs(["📈 Visualisasi Interaktif", "📋 Data & Statistik Deskriptif"])

with tab1:
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        with st.container(border=True):
            st.subheader("1. Proporsi Bertahan vs Resign")
            fig1 = px.pie(
                df_filtered,
                names="attrition",
                hole=0.45,
                color="attrition",
                color_discrete_map={"No": "#10B981", "Yes": "#EF4444"},
                labels={"attrition": "Status Attrition"}
            )
            fig1.update_traces(textinfo="percent+label", pull=[0, 0.05])
            fig1.update_layout(height=340, margin=dict(t=20, b=20, l=20, r=20))
            st.plotly_chart(fig1, use_container_width=True)

    with col_g2:
        with st.container(border=True):
            st.subheader("2. Attrition per Jenjang Jabatan")
            df_grouped = df_filtered.groupby(["job_level", "attrition"]).size().reset_index(name="Jumlah")
            fig2 = px.bar(
                df_grouped,
                x="job_level",
                y="Jumlah",
                color="attrition",
                barmode="group",
                category_orders={"job_level": level_options},
                color_discrete_map={"No": "#3B82F6", "Yes": "#F97316"},
                labels={"job_level": "Jenjang Jabatan", "attrition": "Status"}
            )
            fig2.update_layout(height=340, margin=dict(t=20, b=20, l=20, r=20))
            st.plotly_chart(fig2, use_container_width=True)

    col_g3, col_g4 = st.columns(2)

    with col_g3:
        with st.container(border=True):
            st.subheader("3. Distribusi Gaji vs Status Attrition")
            fig3 = px.box(
                df_filtered,
                x="attrition",
                y="salary",
                color="attrition",
                color_discrete_map={"No": "#10B981", "Yes": "#EF4444"},
                labels={"attrition": "Status Attrition", "salary": "Gaji Bulanan (USD)"}
            )
            fig3.update_layout(height=340, margin=dict(t=20, b=20, l=20, r=20), showlegend=False)
            st.plotly_chart(fig3, use_container_width=True)

    with col_g4:
        with st.container(border=True):
            st.subheader("4. Matriks Korelasi Antarvariabel")
            corr = df_filtered[kolom_angka].corr().round(3)
            fig4 = px.imshow(
                corr,
                text_auto=True,
                color_continuous_scale="Blues",
                zmin=-1, zmax=1
            )
            fig4.update_layout(height=340, margin=dict(t=20, b=20, l=20, r=20))
            st.plotly_chart(fig4, use_container_width=True)

with tab2:
    st.subheader("Sampel Data Karyawan")
    st.dataframe(
        df_filtered.head(10),
        use_container_width=True,
        column_config={
            "salary": st.column_config.NumberColumn("Salary (USD)", format="$%d")
        }
    )
    st.subheader("Statistik Deskriptif")
    st.dataframe(df_filtered[kolom_angka].describe().T, use_container_width=True)

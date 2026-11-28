# 💼 Aplikasi Prediksi Employee Attrition

Aplikasi web interaktif berbasis **Streamlit** untuk melakukan eksplorasi data (*Exploratory Data Analysis*) dan memprediksi potensi pengunduran diri (*resign*) karyawan menggunakan model *Machine Learning* (**Random Forest Classifier**).

Proyek ini dibuat untuk memenuhi tugas **Ujian Akhir Semester (UAS) Mata Kuliah Data Mining**.

---

## 👤 Identitas Mahasiswa
* **Nama:** Stevany Putri
* **NIM:** 60900124052
* **Kelas:** C
* **Program Studi:** Sistem Informasi

---

## 📌 Ringkasan Proyek
* **Algoritma yang Dibandingkan:** *Decision Tree Classifier* (*Baseline*) vs *Random Forest Classifier* (*Ensemble*).
* **Model Terpilih:** **Random Forest Classifier** (`model_attrition.pkl`) karena lebih stabil dan mampu menekan angka prediksi positif palsu (*False Positive*) dibandingkan *Decision Tree* tunggal.
* **Fitur Prediksi:** Usia (`age`), Jenjang Jabatan (`job_level`), Gaji (`salary`), dan Masa Kerja (`years_at_company`).

---

## 📂 Struktur File Repositori
* `streamlit_app.py` — File utama pengatur navigasi halaman aplikasi.
* `halaman_utama.py` — Halaman beranda dan informasi umum aplikasi.
* `hal_1.py` — Halaman *Exploratory Data Analysis* (EDA) dan visualisasi data.
* `hal_2.py` — Halaman prediksi interaktif risiko *attrition* karyawan.
* `training_model.ipynb` — Notebook Google Colab berisi proses *preprocessing*, perbandingan 2 model, evaluasi metrik, dan serialisasi model.
* `model_attrition.pkl` — File model *Random Forest* yang telah dilatih.
* `dataset/employee_attrition_dataset.csv` — Dataset karyawan (1.000 baris).
* `requirements.txt` — Daftar *library* Python yang dibutuhkan untuk *deployment*.

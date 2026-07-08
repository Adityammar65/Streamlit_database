import streamlit as st
import pandas as pd

# 1. Konfigurasi halaman Streamlit
st.set_page_config(
    page_title="Dashboard Database",
    page_icon="📊",
    layout="wide"
)

# 2. Inisialisasi koneksi SQL menggunakan konfigurasi dari secrets.toml
# Pastikan nama "my_db" sama dengan yang tertulis di file .streamlit/secrets.toml
conn = st.connection("my_db", type="sql")

# 3. Fungsi untuk mengambil data dengan fitur caching agar aplikasi cepat
# ttl=600 artinya data akan disimpan di memori selama 10 menit (600 detik)
@st.cache_data(ttl=600)


def load_data():
    query_sql = "SELECT * FROM mahasiswa LIMIT 100;"
    df = conn.query(query_sql)
    return df

# 4. Memuat data ke dalam aplikasi
try:
    data = load_data()
    
    # Menampilkan Judul Aplikasi
    st.title("📊 Dashboard Pemantauan Data")
    st.write("Data ini diambil langsung dari database secara *real-time*.")
    
    # 5. Membuat Layout Kolom untuk Ringkasan Singkat (Metrik)
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Baris Data", value=len(data))
    with col2:
        st.metric(label="Jumlah Kolom", value=len(data.columns))
        
    st.divider()

    # 6. Menampilkan Data Utama dalam Bentuk Tabel Interaktif
    st.subheader("Tabel Data Utama")
    st.dataframe(data, use_container_width=True)

    # 7. Fitur Tambahan: Pencarian Sederhana menggunakan Pandas
    st.subheader("🔍 Pencarian Data Cepat")
    if not data.empty:
        # Mengambil daftar kolom untuk pilihan pencarian
        pilihan_kolom = st.selectbox("Pilih kolom untuk dicari:", data.columns)
        kata_kunci = st.text_input(f"Masukkan kata kunci untuk kolom '{pilihan_kolom}':")
        
        if kata_kunci:
            # Memfilter data menggunakan Pandas berdasarkan input pengguna
            data_terfilter = data[data[pilihan_kolom].astype(str).str.contains(kata_kunci, case=False, na=False)]
            st.write(f"Menampilkan {len(data_terfilter)} hasil pencarian:")
            st.dataframe(data_terfilter, use_container_width=True)

except Exception as e:
    st.error("Gagal menghubungkan ke database atau mengambil data.")
    st.exception(e)

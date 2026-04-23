import streamlit as st
import pandas as pd
from datetime import datetime

# Konfigurasi Halaman
st.set_page_config(page_title="Sultan Finance Web", page_icon="💸", layout="wide")

# Inisialisasi Database Sederhana (Session State)
if 'transaksi' not in st.session_state:
    st.session_state['transaksi'] = []

# Sidebar Navigasi
st.sidebar.title("🎓 Sultan Finance")
st.sidebar.markdown("Sistem Informasi Keuangan Mahasiswa")
menu = st.sidebar.radio("Navigasi", ["Dashboard (Mode Survive)", "Catat Transaksi", "Kalkulator Split Bill", "E-Report (Laporan)"])

st.sidebar.info("Login as: Bagas Satria Fernanda (Admin)")

# ==========================================
# MENU 1: DASHBOARD & MODE SURVIVE
# ==========================================
if menu == "Dashboard (Mode Survive)":
    st.title("🛡️ Mode 'Survive' Anak Kos")
    st.markdown("Hitung jatah pengeluaran harianmu agar bisa bertahan sampai akhir bulan!")
    
    col1, col2 = st.columns(2)
    with col1:
        sisa_uang = st.number_input("Berapa sisa uang saku kamu saat ini? (Rp)", min_value=0, step=10000, value=500000)
    with col2:
        sisa_hari = st.number_input("Sisa hari sampai gajian/kiriman berikutnya?", min_value=1, step=1, value=15)
        
    if st.button("Kalkulasi Jatah Harian"):
        jatah_harian = sisa_uang / sisa_hari
        st.success(f"### 💡 Jatah maksimal pengeluaran harianmu: **Rp {jatah_harian:,.0f}**")
        if jatah_harian < 20000:
            st.warning("⚠️ Peringatan: Status Keuangan Kritis. Kurangi nongkrong/ngopi!")
        else:
            st.info("✅ Status Keuangan Aman. Tetap kontrol pengeluaran ya.")

# ==========================================
# MENU 2: CATAT TRANSAKSI (KATEGORI KAMPUS)
# ==========================================
elif menu == "Catat Transaksi":
    st.title("📝 Catat Pengeluaran Kampus")
    
    with st.form("form_transaksi"):
        tanggal = st.date_input("Tanggal", datetime.today())
        # Kategori khusus mahasiswa (Sesuai DP6)
        kategori = st.selectbox("Kategori", ["UKT/SPP", "Fotokopi/Print", "Ngopi Nugas", "Makan Sehari-hari", "Transportasi/Bensin", "Kuota Internet", "Lain-lain"])
        keterangan = st.text_input("Keterangan Detail (Contoh: Print laporan DP7)")
        nominal = st.number_input("Nominal Pengeluaran (Rp)", min_value=0, step=5000)
        
        submitted = st.form_submit_button("Simpan Transaksi")
        
        if submitted:
            st.session_state['transaksi'].append({
                "Tanggal": tanggal,
                "Kategori": kategori,
                "Keterangan": keterangan,
                "Nominal": nominal
            })
            st.success("✅ Transaksi berhasil dicatat!")

# ==========================================
# MENU 3: SPLIT BILL (PATUNGAN)
# ==========================================
elif menu == "Kalkulator Split Bill":
    st.title("🍕 Kalkulator Split Bill (Patungan)")
    st.markdown("Hitung patungan tugas kelompok atau nongkrong dengan adil.")
    
    total_tagihan = st.number_input("Total Tagihan / Struk (Rp)", min_value=0, step=1000)
    jumlah_orang = st.number_input("Jumlah Orang yang Ikut Patungan", min_value=1, step=1, value=2)
    
    if st.button("Hitung Patungan"):
        per_orang = total_tagihan / jumlah_orang
        st.success(f"### 💸 Masing-masing harus bayar: **Rp {per_orang:,.0f}**")
        st.info("Fitur lanjutan (Next Update): Integrasi kirim tagihan via WhatsApp ke teman.")

# ==========================================
# MENU 4: E-REPORT (LAPORAN)
# ==========================================
elif menu == "E-Report (Laporan)":
    st.title("📊 E-Report (Transparansi Wali)")
    st.markdown("Generate laporan bulanan untuk dikirim ke orang tua.")
    
    if len(st.session_state['transaksi']) > 0:
        df = pd.DataFrame(st.session_state['transaksi'])
        st.dataframe(df, use_container_width=True)
        
        total_pengeluaran = df['Nominal'].sum()
        st.error(f"**Total Pengeluaran Tercatat: Rp {total_pengeluaran:,.0f}**")
        
        # Fitur Export CSV/Excel
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Laporan (CSV/Excel)",
            data=csv,
            file_name='Laporan_Sultan_Finance.csv',
            mime='text/csv',
        )
    else:
        st.warning("Belum ada transaksi yang dicatat. Silakan catat di menu 'Catat Transaksi'.")
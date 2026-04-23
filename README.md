# 🎓 Sultan Finance Web
**Sistem Informasi Manajemen Keuangan Mahasiswa**

- **Nama:** Bagas Satria Fernanda
- **NIM:** 202310370311108
- **Kelas:** D

## 🔗 Tautan Akses
- **Web App (Live):** `https://sultan-finance-web-lm7uumrarv8dzhr4bjzjd8.streamlit.app/`
- **Source Code (GitHub):** `https://github.com/bagassf09-ship-it/sultan-finance-web`

---

## 🧪 Tabel Pengujian Aplikasi (Berdasarkan Desain DP6)

| ID Skenario | Fitur yang Diuji | Skenario Pengujian (Aspek Kualitas) | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Mode "Survive" | Menginput sisa uang Rp 500.000 dan sisa 10 hari. | Sistem berhasil menghitung dan menampilkan batas harian Rp 50.000 dengan visual yang tepat. | ✅ Berhasil |
| **TC-02** | Form Kategori Kampus | Memasukkan transaksi baru dengan kategori khusus "Ngopi Nugas". | Transaksi tersimpan ke dalam *database* sesi dan muncul di halaman laporan. | ✅ Berhasil |
| **TC-03** | Kalkulator *Split Bill* | Menginput tagihan makan Rp 150.000 dibagi untuk 3 orang. | Sistem akurat menampilkan tagihan per orang sebesar Rp 50.000. | ✅ Berhasil |
| **TC-04** | Keamanan Sesi Navigasi | Berpindah antar menu setelah memasukkan data. | Data transaksi tidak hilang saat pengguna berpindah menu (*state management* berfungsi). | ✅ Berhasil |
| **TC-05** | E-Report & Export | Menekan tombol "Download Laporan (CSV)". | Browser berhasil mengunduh file berekstensi `.csv` yang berisi rekapan utuh transaksi. | ✅ Berhasil |

---
*Dikembangkan untuk pemenuhan Tugas Daily Project 7.*

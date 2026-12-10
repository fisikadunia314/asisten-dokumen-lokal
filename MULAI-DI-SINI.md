# Ruang Dokumen — versi lokal

Asisten dokumen untuk satu komputer. Tidak ada WhatsApp, login, Supabase, Vercel, sinkronisasi, atau pengaturan kepribadian. Dokumen, file asli, indeks, dan riwayat tersimpan di `data/asisten.sqlite3` di komputer ini. Program mendengarkan hanya di `127.0.0.1:5000`, bukan untuk dipublikasikan atau dibuka dari perangkat lain.

## Kebutuhan

- Windows dan Python 3.10–3.12 64-bit (Python 3.11 direkomendasikan), internet saat instalasi dan pengunduhan model.
- API key OpenRouter milik sendiri. Jangan kirim key ke pembuat aplikasi atau masukkan ke GitHub. Chat membutuhkan internet; model gratis bisa memiliki batas kuota, berubah, atau tidak tersedia. Model berbayar dapat menimbulkan biaya.
- Embedding dibuat di komputer menggunakan `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. Model dan dependensi pertama kali diunduh dari internet dan dapat memakan ruang/waktu; setelah tersedia embedding tidak perlu API berbayar. Model mungkin diunduh saat pertama unggah.
- Dokumen dan percakapan tersimpan lokal, **tetapi pertanyaan, beberapa pesan terakhir, dan potongan relevan dari dokumen yang dipilih dikirim ke OpenRouter dan penyedia model**. Jangan kirim dokumen rahasia tanpa izin. Riwayat dan file asli disimpan tanpa enkripsi; lindungi akun komputer.

## Instalasi Windows PowerShell

1. Ekstrak ZIP, buka folder `asisten-dokumen-lokal`, klik kanan area kosong > Open in Terminal atau buka PowerShell pada folder itu.
2. Jalankan:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Jika Python 3.11 tidak tersedia, lihat daftar dengan `py -0p`, pasang Python 3.11 atau gunakan versi yang sesuai. Tidak perlu mengaktifkan virtual environment atau mengubah execution policy PowerShell.

3. Di Notepad, isi `OPENROUTER_API_KEY` dengan key sendiri dan simpan. Jangan beri tanda kutip atau spasi tambahan. Model default `openrouter/free` bergantung pada ketersediaan OpenRouter; jika gagal, pilih model lain yang tersedia di akun dan ubah `OPENROUTER_MODEL` di `.env`. Restart aplikasi setelah mengubahnya.
4. Jalankan:

```powershell
.\.venv\Scripts\python.exe app.py
```

5. Buka **http://127.0.0.1:5000** di browser komputer yang sama. Untuk menghentikan, tekan Ctrl+C di terminal.

## Cara pakai

- Klik **Dokumen**, unggah PDF/DOCX/TXT/CSV, tunggu selesai, lalu centang satu atau beberapa dokumen sebagai sumber. Tanpa centang adalah chat umum.
- Buat percakapan, tanyakan isi dokumen atau pertanyaan umum. Riwayat tersimpan; pilihan dokumen berlaku untuk sesi browser saat ini dan tidak disimpan antar-refresh.
- Hapus atau pelajari ulang tiap dokumen, atau semua dokumen. Menghapus dokumen tidak menghapus kutipan dalam riwayat chat; hapus percakapan terkait juga bila perlu.
- Backup folder `data` setelah aplikasi berhenti. Jangan bagikan folder `data` atau `.env` kepada orang lain kecuali memang diizinkan.
- PDF gambar/scan tidak dapat dibaca tanpa OCR. TXT/CSV harus UTF-8. Embedding dan pencarian tidak menjamin semua fakta ditemukan; periksa hasil, terutama ringkasan panjang. Penggantian model embedding harus diikuti pelajari ulang semua dokumen.
- Waktu dalam jawaban mengikuti jam sistem komputer dan WIB (UTC+7), bukan kalender akademik; jadwal mingguan tidak menjamin tidak ada libur atau perubahan.

## Keamanan dan batasan

Tanpa login berarti orang lain yang memakai akun komputer ini dapat mengakses aplikasi dan datanya. Jangan buka server ke jaringan/internet. Hanya ada perlindungan dasar localhost, bukan audit keamanan. File dalam ZIP ini tidak termasuk API key, dokumen, atau database pengguna sebelumnya.

## Mengatasi masalah

- `py` tidak ditemukan: pasang Python dari python.org dan aktifkan launcher Windows.
- File terlalu besar: batas default 10 MB, dapat diubah dengan `MAX_UPLOAD_MB` di `.env` dan restart.
- Error OpenRouter: cek key, model, kuota, serta koneksi; jangan bagikan key. File tidak terbaca: pastikan bukan PDF scan atau terkunci.
- Jika port 5000 digunakan, tutup aplikasi lain yang menggunakan port itu; aplikasi ini sengaja membatasi akses ke host dan port lokal tersebut.

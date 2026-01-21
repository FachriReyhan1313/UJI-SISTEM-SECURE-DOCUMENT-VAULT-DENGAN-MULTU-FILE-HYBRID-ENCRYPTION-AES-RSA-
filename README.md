# Secure Document Vault dengan Multi-File Hybrid Encryption (AES–RSA)

Repository ini berisi implementasi dan pengujian sistem **Secure Document Vault** yang menerapkan skema **Hybrid Encryption** menggunakan kombinasi algoritma **AES (Advanced Encryption Standard)** dan **RSA (Public Key Cryptography)** untuk mengamankan penyimpanan dokumen digital dalam skala multi-file.

---

## Deskripsi Proyek

Secure Document Vault merupakan aplikasi backend berbasis **RESTful API** yang dirancang untuk melakukan penyimpanan, pengelolaan, serta proteksi dokumen digital secara aman. Sistem ini mengimplementasikan mekanisme **Hybrid Encryption**, di mana:

- AES digunakan untuk mengenkripsi isi file secara simetris karena efisien untuk data berukuran besar.
- RSA digunakan untuk mengenkripsi kunci AES sebagai mekanisme pertukaran kunci yang aman.

Pendekatan ini memungkinkan sistem melakukan enkripsi dan dekripsi dalam skenario **multi-file upload**, **batch processing**, serta **audit metadata**, tanpa mengorbankan performa maupun tingkat keamanan.  
Proyek ini dikembangkan sebagai studi implementatif dalam bidang **Keamanan Informasi dan Kriptografi Terapan** pada sistem penyimpanan berbasis server.

---

## Tujuan Pengembangan

- Mengimplementasikan skema AES–RSA Hybrid Encryption pada sistem REST API  
- Menyediakan mekanisme enkripsi dan dekripsi dokumen secara aman  
- Mendukung proses multi-file upload dan batch processing  
- Menyimpan serta mengelola metadata file untuk keperluan audit dan integritas  
- Menganalisis performa enkripsi pada berbagai skala jumlah file  

---

## Tools dan Framework

### Backend dan API
- Python 3.x  
- Flask (REST API Framework)  
- PyMongo (Database Driver untuk MongoDB)  

### Kriptografi
- AES (Mode CBC dan GCM)  
- RSA (Public–Private Key Cryptography)  
- Library Cryptography / PyCryptodome  

### Database dan Storage
- MongoDB (Penyimpanan metadata: hash, ukuran file, mode AES, timestamp)  
- Local File Storage (Penyimpanan file terenkripsi dalam format biner)  

### Testing
- Postman (Pengujian endpoint REST API)  
- Command Line Interface (Monitoring dan debugging server)  

---

## Alur Kerja Sistem

1. Client mengunggah satu atau beberapa file melalui REST API.  
2. Server menghasilkan kunci AES secara acak untuk setiap sesi.  
3. File dienkripsi menggunakan algoritma AES (CBC atau GCM).  
4. Kunci AES dienkripsi menggunakan RSA Public Key.  
5. File terenkripsi disimpan di storage server.  
6. Metadata file disimpan ke dalam MongoDB.  
7. Pada proses unduh, sistem mengirim ciphertext.  
8. Dekripsi dilakukan menggunakan RSA Private Key dan kunci AES hasil dekripsi.  

---

## Endpoint Utama

| Method | Endpoint | Deskripsi |
|--------|----------|-----------|
| POST | /keys/generate | Generate pasangan kunci RSA |
| POST | /encrypt-hybrid | Enkripsi data menggunakan AES + RSA |
| POST | /decrypt-hybrid | Dekripsi data |
| POST | /vault/upload | Upload multi-file (batch) |
| GET | /vault/list | Menampilkan metadata file |
| GET | /vault/download/{id} | Download file terenkripsi |
| POST | /vault/download-batch | Download banyak file |
| DELETE | /vault/delete/{id} | Menghapus file dari vault |

---

## Metode Pengujian

### Functional Testing
- Validasi seluruh endpoint REST API  
- Verifikasi format response dan status HTTP  
- Pengujian keberhasilan proses enkripsi dan dekripsi  

### Batch Testing
- Pengujian batch kecil (±3 file)  
- Pengujian batch menengah (±5 file)  
- Pengujian batch besar (≥10 file)  
Tujuan: mengukur overhead RSA dan performa AES pada skenario beban tinggi.  

### Security Testing
- Validasi bahwa ciphertext tidak dapat dibaca secara langsung  
- Verifikasi integritas data menggunakan hash SHA-256  
- Perbandingan keamanan dan performa AES-CBC vs AES-GCM  

---

## Hasil Pengujian

- Proses enkripsi dan dekripsi berjalan dengan benar.  
- Batch multi-file dapat diproses secara stabil.  
- Metadata file tersimpan konsisten di database.  
- Mode AES-GCM memberikan autentikasi dan integritas lebih baik dibanding CBC.  
- Proses RSA menjadi bottleneck utama pada batch besar, sesuai karakteristik hybrid encryption.  

---

## Struktur Folder

```
secure-document-vault/
│
├── app.py
├── crypto_utils.py
├── vault_storage/
│   └── encrypted/
├── dataset/
├── README.md
```

---

## Author

**Fachri Reyhan**  
Mahasiswa – Teknologi Informasi / Informatika  
Tahun: 2026  
Bidang Minat: Keamanan Informasi, Kriptografi, dan Backend Development  

---

## Lisensi

Project ini dibuat untuk keperluan akademik dan pembelajaran.  
Bebas digunakan sebagai referensi dengan mencantumkan sumber.

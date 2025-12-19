# UJI-SISTEM-SECURE-DOCUMENT-VAULT-DENGAN-MULTU-FILE-HYBRID-ENCRYPTION-AES-RSA-
Repo untuk uji sistem SECURE DOCUMENT VAULT DENGAN MULTU-FILE HYBRID ENCRYPTION (AES–RSA)


🔐 Secure Document Vault

Multi-File Hybrid Encryption menggunakan AES–RSA

📌 Deskripsi Proyek

Secure Document Vault adalah aplikasi backend berbasis REST API yang dirancang untuk menyimpan dan mengelola dokumen digital secara aman. Sistem ini mengimplementasikan Hybrid Encryption, yaitu kombinasi antara AES (Advanced Encryption Standard) untuk enkripsi data dan RSA untuk enkripsi kunci AES.

Pendekatan hybrid dipilih karena AES sangat efisien untuk data berukuran besar, sedangkan RSA memberikan mekanisme pertukaran kunci yang aman. Dengan demikian, sistem mampu menangani multi-file upload, batch encryption, serta audit metadata, tanpa mengorbankan performa maupun keamanan.

Proyek ini dikembangkan sebagai studi implementasi keamanan data pada sistem penyimpanan dokumen berbasis server.

🎯 Tujuan Pengembangan

Mengamankan dokumen digital menggunakan skema enkripsi modern

Mengimplementasikan AES–RSA Hybrid Encryption pada REST API

Mendukung multi-file upload dan download

Menyediakan metadata file untuk audit dan integritas data

Menguji performa enkripsi pada berbagai skenario batch

🧰 Tools & Framework yang Digunakan
🔹 Backend & API

Python 3.x
Digunakan sebagai bahasa utama untuk pengembangan backend.

Flask
Framework web ringan untuk membangun REST API.

PyMongo
Library Python untuk koneksi dan manipulasi database MongoDB.

🔹 Kriptografi

AES (CBC & GCM Mode)
Digunakan untuk enkripsi file secara simetris.

RSA (Public–Private Key)
Digunakan untuk mengenkripsi kunci AES.

Library cryptography / PyCryptodome
Menyediakan implementasi algoritma kriptografi yang aman.

🔹 Database & Storage

MongoDB
Digunakan untuk menyimpan metadata file seperti hash, ukuran, mode AES, dan timestamp.

Local File Storage
Digunakan untuk menyimpan file terenkripsi (.bin) di sisi server.

🔹 Testing & Debugging

Postman
Digunakan untuk melakukan pengujian endpoint REST API, termasuk:

Enkripsi & dekripsi

Batch upload

Batch download

Penghapusan file

Command Line / Terminal
Digunakan untuk menjalankan server dan memantau log aplikasi.

🔁 Alur Kerja Sistem

Client mengunggah file melalui REST API

Server menghasilkan kunci AES secara acak

File dienkripsi menggunakan AES (CBC atau GCM)

Kunci AES dienkripsi menggunakan RSA Public Key

File terenkripsi disimpan di storage server

Metadata file disimpan di MongoDB

Proses download mengembalikan ciphertext

Dekripsi dilakukan menggunakan RSA Private Key dan AES

🌐 Endpoint Utama
Method	Endpoint	Deskripsi
POST	/keys/generate	Generate RSA key pair
POST	/encrypt-hybrid	Enkripsi data (AES + RSA)
POST	/decrypt-hybrid	Dekripsi data
POST	/vault/upload	Upload multi-file (batch)
GET	/vault/list	Menampilkan metadata file
GET	/vault/download/{id}	Download file terenkripsi
POST	/vault/download-batch	Download banyak file
DELETE	/vault/delete/{id}	Hapus file dari vault
🧪 Metode Pengujian

Pengujian dilakukan menggunakan Postman dengan beberapa skenario berikut:

🔹 Functional Testing

Pengujian seluruh endpoint REST API

Validasi response status dan data JSON

Verifikasi enkripsi dan dekripsi data

🔹 Batch Testing

Batch kecil (3 file)

Batch sedang (5 file)

Batch besar (10+ file)

Pengujian ini bertujuan untuk mengamati throughput sistem dan overhead RSA.

🔹 Security Testing

Verifikasi ciphertext tidak dapat dibaca

Pengujian integritas data menggunakan hash SHA-256

Perbandingan mode AES (CBC vs GCM)

📊 Hasil Utama

Sistem berhasil mengenkripsi dan mendekripsi data dengan benar

Multi-file batch upload berjalan stabil

Metadata file tersimpan lengkap dan konsisten

AES-GCM memberikan keamanan dan integritas lebih baik dibanding CBC

RSA menjadi bottleneck utama pada batch besar (sesuai teori hybrid encryption)

📁 Struktur Folder
secure-document-vault/
│
├── app.py
├── crypto_utils.py
├── vault_storage/
│   └── encrypted/
├── dataset/
├── README.md

📝 Catatan

Proyek ini merupakan prototipe sistem secure file storage, ditujukan untuk pembelajaran dan analisis implementasi kriptografi modern pada aplikasi backend. Sistem dapat dikembangkan lebih lanjut dengan menambahkan autentikasi pengguna, manajemen kunci lanjutan, serta cloud storage integration.

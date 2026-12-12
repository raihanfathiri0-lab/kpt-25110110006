\## Potong

\- Satu potong = blok `100` rumah sesuai aturan Kasus 6.

\- Tugas yang dikirim ke worker melalui `\_kerja\_blok` berupa pasangan indeks `(awal, akhir)`, bukan menyalin larik data besar berulang kali.



\## Data bersama

\- Setiap worker memuat `data/data\_kasus6.npz` satu kali saat inisialisasi proses lewat `\_init\_worker` ke variabel lokal proses (`\_PROD`, `\_KONS`) yang bersifat \*read-only\*.

\- Tidak ada memori yang ditulis bersama antar-worker, sehingga aman dari \*race condition\* tanpa memerlukan \*lock\*.



\## Tahap gabung

\- Fungsi `jalankan\_paralel` menerima hasil dari `executor.map(\_kerja\_blok, daftar\_blok)` sesuai urutan blok.

\- Tahap gabung menjumlahkan `padam\_total` (40 ukuran), `terbuang\_5000\_total`, dan menggabungkan `daftar\_ukuran\_terkecil` untuk menghitung `jumlah\_ukuran\_terkecil`, `cs\_ukuran\_terkecil`, serta `cek`.


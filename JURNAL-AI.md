\## J01

\*\*Tanggal:\*\* 2026-12-12

\*\*Tujuan:\*\* Membuat generator data Kasus 6 sesuai aturan SEED = NIM dan rng(i).

\*\*Prompt:\*\* "Buatkan kode Python lengkap dan mudah dipahami untuk data/gen\_data.py pada Kasus 6 dengan SEED = 25110110006, beserta cara menjalankannya di CMD."

\*\*Ringkasan jawaban AI:\*\* Menggunakan `random.Random(SEED \* 1000003 + i)` per rumah untuk membangkitkan daya panel dan tabel 8760 jam dalam `int16` ke file `.npz`.

\*\*Dipakai/ditolak:\*\* Dipakai di `data/gen\_data.py`, commit `<isi hash commit gen\_data.py>`.

\*\*Bukti:\*\* Menjalankan `python data/gen\_data.py --n 200` menghasilkan `data/data\_kasus6.npz` tanpa error.

\*\*Yang dipelajari:\*\* Setiap rumah memiliki aliran acak independen sehingga data bisa dibuat ulang dengan hasil identik.



\## J02

\*\*Tanggal:\*\* 2026-12-13

\*\*Tujuan:\*\* Memilih mekanisme paralel yang tepat untuk Kasus 6 (proses vs thread).

\*\*Prompt:\*\* "Berikan perintah CMD atau kode singkat untuk mendapatkan profil cProfile dan rasio cpu/wall pada Kasus 6 untuk mengisi docs/01-baseline.md dan docs/02-bottleneck.md."

\*\*Ringkasan jawaban AI:\*\* Kasus 6 bersifat CPU-bound sehingga rasio cpu/wall mendekati 1.0 dan thread di Python akan tertahan GIL; disarankan memakai `ProcessPoolExecutor`.

\*\*Dipakai/ditolak:\*\* Dipakai sebagai dasar desain di `docs/02-bottleneck.md` dan `src/paralel.py`.

\*\*Bukti:\*\* `hasil/cpu\_wall.txt` mencatat `rasio\_cpu\_wall = <isi rasio>` dan `hasil/cprofile.txt` menunjukkan `simulasi\_satu\_rumah` mendominasi waktu eksekusi.

\*\*Yang dipelajari:\*\* Pengukuran `cpu/wall` dan `cProfile` membuktikan beban utama ada pada perhitungan CPU, bukan pembacaan file.



\## J03

\*\*Tanggal:\*\* 2026-12-13

\*\*Tujuan:\*\* Memastikan versi paralel memberi hasil yang sama persis dengan versi serial.

\*\*Prompt:\*\* "Buatkan kode src/paralel.py (dengan --worker) dan tests/test\_benar.py untuk Kasus 6, beserta perintah menjalankannya di CMD."

\*\*Ringkasan jawaban AI:\*\* Membagi kerja per blok 100 rumah ke `ProcessPoolExecutor` dengan `\_init\_worker` untuk memuat data sekali per worker, lalu membandingkan 4 nilai cek benar di `unittest`.

\*\*Dipakai/ditolak:\*\* Dipakai di `src/paralel.py` dan `tests/test\_benar.py`, commit `<isi hash commit paralel + test>`.

\*\*Bukti:\*\* `hasil/test\_benar.txt` menunjukkan 2 pengujian (`2 worker` dan `4 worker`) lulus dengan status akhir `OK`.

\*\*Yang dipelajari:\*\* Mengirim rentang indeks blok jauh lebih ringan dibanding mengirim salinan array besar antar-proses, dan urutan hasil `executor.map` menjaga checksum tetap identik.



\## J04

\*\*Tanggal:\*\* 2026-12-13

\*\*Tujuan:\*\* Mengukur skala speedup serial vs paralel secara otomatis dan valid.

\*\*Prompt:\*\* "Sudah OK! Sekarang buatkan ukur/ukur\_skala.py untuk Kasus 6."

\*\*Ringkasan jawaban AI:\*\* Script menjalankan serial dan paralel untuk `p = 1, 2, 4, ...` hingga jumlah core logis sebanyak 3 ulangan dan menulis langsung ke `hasil/ukur\_skala.csv`.

\*\*Dipakai/ditolak:\*\* Dipakai di `ukur/ukur\_skala.py`, commit `<isi hash commit ukur\_skala.py>`.

\*\*Bukti:\*\* `hasil/ukur\_skala.csv` mencatat median serial `<isi>s` dan `p = 4` sebesar `<isi>s` (speedup `<isi>x`) dengan nilai `cek` identik di semua baris.

\*\*Yang dipelajari:\*\* Penambahan worker tidak selalu linear karena adanya overhead spawn proses dan batas core fisik CPU.



\## J05

\*\*Tanggal:\*\* 2026-12-13

\*\*Tujuan:\*\* Mempercepat inti simulasi tanpa mengubah hasil akhir.

\*\*Prompt:\*\* "Berikan ide 1 optimasi sederhana pada src/paralel.py atau src/serial.py untuk Kasus 6 agar bisa dimasukkan ke bagian Optimasi di docs/04-laporan-speedup.md."

\*\*Ringkasan jawaban AI:\*\* Menghitung array `delta` (selisih produksi dan konsumsi termasuk efisiensi 90%) sekali saja per rumah di luar loop 40 ukuran baterai agar tidak dihitung berulang 40 kali.

\*\*Dipakai/ditolak:\*\* Dipakai di `src/serial.py`, commit `<isi hash commit optimasi>`.

\*\*Bukti:\*\* `hasil/test\_benar.txt` tetap `OK`, dan di `hasil/sesudah\_optimasi.txt` waktu serial turun dari `<isi sebelum>s` menjadi `<isi sesudah>s`.

\*\*Yang dipelajari:\*\* Menghilangkan perhitungan berulang di dalam loop terdalam (optimasi algoritmik) memberi percepatan besar sekaligus membuat versi paralel ikut lebih cepat.


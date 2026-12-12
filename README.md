Kasus 6: Baterai Panel Surya Rumah Desa Terpencil



1. Identitas
* \*\*Nama:\*\* Raihan Fathiri
* \*\*NIM:\*\* 25110110006
* \*\*Kelas:\*\* B1



2\. Kasus

* \*\*Nomor \& Judul:\*\* Kasus 6 — Baterai panel surya rumah desa terpencil (Agregasi data tabular ★)
* \*\*Data:\*\* N rumah, rumah ke-i dari rng(i), SEED = 25110110006: daya panel 300..1500 W, tabel 8760 jam berisi produksi panel (kurva harian x faktor cuaca harian pecahan acak 0.2..1.0) dan konsumsi (pola harian + 0..200 per jam), semua Wh bulat. Ukuran baterai yang diuji tetap: 40 ukuran, 500..20000 Wh dengan langkah 500.



3\. Cara Menjalankan

Pastikan Python 3.12+ dan `numpy` sudah terpasang (`python -m pip install numpy`).

* \- Bangkitkan data (`N = <isi N>`): `python data/gen\_data.py --n <isi N>`
* \- Jalankan versi serial: `python src/serial.py`
* \- Jalankan versi paralel (contoh 4 worker): `python src/paralel.py --worker 4`
* \- Jalankan tes kebenaran: `python -m unittest discover -s tests -v > hasil/test\_benar.txt 2>\&1`
* \- Jalankan pengukuran skala: `python ukur/ukur\_skala.py`



4\. Ringkasan Hasil

* \- \*\*Nilai Cek benar serial (`N = <isi N>`):\*\* `cek = <isi nilai cek>` (`terbuang\_5000 = <isi>`, `jumlah\_ukuran\_terkecil = <isi>`, `cs = <isi>`).
* \- \*\*Tes kebenaran (`hasil/test\_benar.txt`):\*\* `OK`.
* \- \*\*Speedup terbaik (`hasil/ukur\_skala.csv`):\*\* `<isi speedup terbaik>x` pada `p = <isi>` worker (median `<isi>` detik dibanding serial `<isi>` detik).
* \- \*\*Hasil PAS:\*\* \*Akan dilengkapi pada tahap PAS.\*



5\. Pernyataan AI

Proyek ini menggunakan bantuan AI untuk penyusunan kerangka kode, ide optimasi, dan pemahaman konsep paralelisme. Seluruh prompt, jawaban, dan bukti pengujian dicatat di `JURNAL-AI.md`, dan seluruh kode telah diuji langsung serta dipahami baris per baris.


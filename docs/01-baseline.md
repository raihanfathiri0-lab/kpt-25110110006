\## Data dan N

\- Generator: `data/gen\_data.py` dengan `SEED = 25110110006` menghasilkan `data/data\_kasus6.npz`.

\- Ukuran data pengukuran (`N`): `<isi N, misal 1500>` rumah (8760 jam per rumah, 40 ukuran baterai).

\- Ukuran data tes kebenaran (`tests/test\_benar.py`): `250` rumah.



\## Baseline

\- Spesifikasi mesin (dari `hasil/ukur\_skala.csv`): `<salin baris # mesin dari hasil/ukur\_skala.csv>`.

\- 5 waktu jalan serial (`hasil/baseline\_serial.txt`): `<t1>`, `<t2>`, `<t3>`, `<t4>`, `<t5>` detik.

\- Median waktu serial: `<isi median>` detik.

\- Bukti tes kebenaran (`hasil/test\_benar.txt`): `OK` (nilai `cek = <isi nilai cek>`).



\## Profil

\- Berdasarkan `hasil/cprofile.txt`, fungsi `simulasi\_satu\_rumah` di `src/serial.py` menghabiskan `<isi persen atau detik cumtime>` dari total waktu eksekusi (`<isi total detik>` detik).

\- Waktu baca berkas `data/data\_kasus6.npz` jauh lebih kecil dibanding inti komputasi.



\## Prediksi Amdahl

\- Dari `hasil/cprofile.txt`, porsi kerja yang bisa diparalelkan diperkirakan `f = <misal 0.99>` (sisanya `1 - f = <0.01>` untuk muat data dan penggabungan akhir).

\- Prediksi speedup Amdahl `S(p) = 1 / ((1 - f) + f / p)`:

&#x20; - `p = 1`: `1.00x`

&#x20; - `p = 2`: `<hitung 1 / (0.01 + 0.99/2)>x`

&#x20; - `p = 4`: `<hitung 1 / (0.01 + 0.99/4)>x`

&#x20; - `p = 8`: `<hitung 1 / (0.01 + 0.99/8)>x`


\## Tabel speedup

Data diambil dari `hasil/ukur\_skala.csv` (`N = <isi N>`, median serial = `<isi T\_serial>` detik):



| Worker (p) | Median (detik) | Speedup | Efisiensi (%) | Karp-Flatt |

| :--- | :--- | :--- | :--- | :--- |

| 1 | `<isi>` | `<isi>x` | `<isi>%` | - |

| 2 | `<isi>` | `<isi>x` | `<isi>%` | `<isi>` |

| 4 | `<isi>` | `<isi>x` | `<isi>%` | `<isi>` |

| 8 | `<isi>` | `<isi>x` | `<isi>%` | `<isi>` |



\## Prediksi lawan hasil

\- Pada `p = 2`: prediksi Amdahl `<isi>x` vs hasil ukur `<isi>x`.

\- Pada `p = 4`: prediksi Amdahl `<isi>x` vs hasil ukur `<isi>x`.

\- Pada `p = 8`: prediksi Amdahl `<isi>x` vs hasil ukur `<isi>x`.



\## Analisis

\- Selisih dari ideal pada `p = 1` terlihat antara serial (`<T\_serial>` s) dan `p = 1` (`<T\_p1>` s) di `hasil/ukur\_skala.csv` sebesar `<selisih>` detik akibat overhead \*spawn\* proses baru dan muat ulang `data/data\_kasus6.npz` di `src/paralel.py`.

\- Pada `p` tinggi (misalnya `p = 8`), efisiensi turun menjadi `<isi>%` dan nilai Karp-Flatt naik ke `<isi>` karena jumlah \*core\* fisik lebih sedikit daripada \*core\* logis (\*hyper-threading\*) serta perebutan bandwidth memori saat worker membaca data.



\## Optimasi

\- Keputusan: menghitung selisih energi bersih per jam (`delta`) satu kali per rumah di luar \*loop\* 40 ukuran baterai pada fungsi `simulasi\_satu\_rumah` di `src/serial.py`.


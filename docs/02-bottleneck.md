\## Rasio cpu/wall

\- Dari `hasil/cpu\_wall.txt`: `wall = <isi> s`, `cpu = <isi> s`, `rasio\_cpu\_wall = <isi>`.

\- Nilai rasio mendekati `1.0` menunjukkan program bersifat CPU-bound (didominasi perhitungan prosesor, bukan menunggu I/O disk).



\## Proses lawan thread

\- Karena Kasus 6 bersifat CPU-bound dengan perulangan Python murni, penggunaan `ThreadPoolExecutor` pada Python standar tertahan oleh GIL (\*Global Interpreter Lock\*) sehingga thread tidak bisa berjalan paralel di banyak core.

\- Penggunaan `ProcessPoolExecutor` membuat setiap worker memiliki proses dan interpreter Python sendiri sehingga bebas dari GIL.



\## Keputusan

\- Menggunakan `concurrent.futures.ProcessPoolExecutor` pada `src/paralel.py`.


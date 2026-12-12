import argparse
import time
import numpy as np

UKURAN_BATERAI = list(range(500, 20001, 500))  
INDEKS_5000 = UKURAN_BATERAI.index(5000)       
MOD_CS = (1 << 61) - 1                        


def simulasi_satu_rumah(prod_list, kons_list):
    """Simulasi 40 ukuran baterai selama 8760 jam untuk 1 rumah."""
    padam_per_ukuran = [0] * len(UKURAN_BATERAI)
    terbuang_5000 = 0
    ukuran_terkecil = 0

    for u_idx, kapasitas in enumerate(UKURAN_BATERAI):
        isi = kapasitas // 2  # Mulai setengah penuh
        padam = 0
        terbuang = 0

        for prod, kons in zip(prod_list, kons_list):
            if prod >= kons:
                lebih = prod - kons
                masuk = (lebih * 90) // 100  # Efisiensi 90% pembagian bulat
                isi_baru = isi + masuk
                if isi_baru > kapasitas:
                    terbuang += isi_baru - kapasitas
                    isi = kapasitas
                else:
                    isi = isi_baru
            else:
                kurang = kons - prod
                if isi >= kurang:
                    isi -= kurang
                else:
                    isi = 0
                    padam += 1

        padam_per_ukuran[u_idx] = padam
        if u_idx == INDEKS_5000:
            terbuang_5000 = terbuang
        if ukuran_terkecil == 0 and padam < 50:
            ukuran_terkecil = kapasitas

    return padam_per_ukuran, terbuang_5000, ukuran_terkecil


def hitung_blok(produksi_blok, konsumsi_blok):
    """Menghitung satu potong blok (maksimal 100 rumah)."""
    padam_total = [0] * len(UKURAN_BATERAI)
    terbuang_5000_total = 0
    daftar_ukuran_terkecil = []

    for i in range(len(produksi_blok)):
        # Ubah ke list Python int agar loop cepat dan bebas overflow
        prod_list = produksi_blok[i].tolist()
        kons_list = konsumsi_blok[i].tolist()
        padam_u, terbuang_5k, uk_kecil = simulasi_satu_rumah(prod_list, kons_list)

        for u_idx in range(len(UKURAN_BATERAI)):
            padam_total[u_idx] += padam_u[u_idx]
        terbuang_5000_total += terbuang_5k
        daftar_ukuran_terkecil.append(uk_kecil)

    return padam_total, terbuang_5000_total, daftar_ukuran_terkecil


def jalankan_serial(path_data: str):
    """Membaca data dan menjalankan simulasi serial per blok 100 rumah."""
    mulai = time.perf_counter()

    data = np.load(path_data)
    produksi = data["produksi"]
    konsumsi = data["konsumsi"]
    n_rumah = len(produksi)

    padam_semua = [0] * len(UKURAN_BATERAI)
    terbuang_5000_semua = 0
    ukuran_terkecil_semua = []

    ukuran_blok = 100
    for awal in range(0, n_rumah, ukuran_blok):
        akhir = min(awal + ukuran_blok, n_rumah)
        p_blok, t_blok, uk_blok = hitung_blok(produksi[awal:akhir], konsumsi[awal:akhir])

        for u_idx in range(len(UKURAN_BATERAI)):
            padam_semua[u_idx] += p_blok[u_idx]
        terbuang_5000_semua += t_blok
        ukuran_terkecil_semua.extend(uk_blok)

    jumlah_uk_terkecil = sum(ukuran_terkecil_semua)
    cs_uk = sum((k + 1) * val for k, val in enumerate(ukuran_terkecil_semua)) % MOD_CS
    cek = (sum(padam_semua) + terbuang_5000_semua + jumlah_uk_terkecil + cs_uk) % MOD_CS

    durasi = time.perf_counter() - mulai
    return {
        "n_rumah": n_rumah,
        "durasi": durasi,
        "padam_per_ukuran": padam_semua,
        "terbuang_5000": terbuang_5000_semua,
        "jumlah_ukuran_terkecil": jumlah_uk_terkecil,
        "cs_ukuran_terkecil": cs_uk,
        "cek": cek,
    }


def main():
    parser = argparse.ArgumentParser(description="Versi serial Kasus 6")
    parser.add_argument("--data", type=str, default="data/data_kasus6.npz", help="Path file data")
    args = parser.parse_args()

    hasil = jalankan_serial(args.data)
    print(f"N rumah                : {hasil['n_rumah']}")
    print(f"Waktu serial           : {hasil['durasi']:.2f} detik")
    print(f"Total padam (500 Wh)   : {hasil['padam_per_ukuran'][0]}")
    print(f"Total padam (20000 Wh) : {hasil['padam_per_ukuran'][-1]}")
    print(f"Terbuang (5000 Wh)     : {hasil['terbuang_5000']}")
    print(f"Jumlah ukuran terkecil : {hasil['jumlah_ukuran_terkecil']}")
    print(f"cs ukuran terkecil     : {hasil['cs_ukuran_terkecil']}")
    print(f"Nilai cek              : {hasil['cek']}")


if __name__ == "__main__":
    main()
import argparse
import os
import random
import numpy as np

SEED = 25110110006  # NIM sebagai seed wajib

# Kurva produksi matahari 24 jam (rasio 0.0 di malam hari sampai 1.0 di tengah hari)
KURVA_HARIAN = [
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
    0.05, 0.20, 0.45, 0.70, 0.88, 0.98,
    1.00, 0.95, 0.82, 0.62, 0.38, 0.15,
    0.02, 0.0, 0.0, 0.0, 0.0, 0.0,
]

# Pola konsumsi dasar rumah 24 jam (Wh), puncak di pagi dan malam hari
POLA_HARIAN = [
    80, 70, 70, 70, 80, 120,
    180, 200, 160, 140, 140, 150,
    160, 150, 140, 150, 180, 240,
    300, 320, 300, 250, 180, 110,
]


def bangkitkan_satu_rumah(i: int):
    # Aliran acak khusus rumah ke-i sesuai aturan notasi rng(i)
    rng = random.Random(SEED * 1000003 + i)
    daya_panel = rng.randint(300, 1500)

    produksi = np.zeros(8760, dtype=np.int16)
    konsumsi = np.zeros(8760, dtype=np.int16)

    idx = 0
    for _hari in range(365):
        faktor_cuaca = rng.uniform(0.2, 1.0)
        for jam in range(24):
            prod = int(daya_panel * KURVA_HARIAN[jam] * faktor_cuaca)
            kons = POLA_HARIAN[jam] + rng.randint(0, 200)
            produksi[idx] = prod
            konsumsi[idx] = kons
            idx += 1

    return produksi, konsumsi


def main():
    parser = argparse.ArgumentParser(description="Generator data Kasus 6")
    parser.add_argument("--n", type=int, default=500, help="Jumlah rumah (N)")
    parser.add_argument("--out", type=str, default="data/data_kasus6.npz", help="Path file output")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)

    semua_produksi = np.zeros((args.n, 8760), dtype=np.int16)
    semua_konsumsi = np.zeros((args.n, 8760), dtype=np.int16)

    for i in range(args.n):
        semua_produksi[i], semua_konsumsi[i] = bangkitkan_satu_rumah(i)

    np.savez(args.out, produksi=semua_produksi, konsumsi=semua_konsumsi)
    print(f"Berhasil membuat {args.out} untuk N={args.n} rumah (SEED={SEED}).")


if __name__ == "__main__":
    main()
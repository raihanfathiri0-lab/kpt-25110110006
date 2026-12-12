import csv
import ctypes
import os
import platform
import statistics
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.serial import jalankan_serial
from src.paralel import jalankan_paralel


def info_mesin():
    """Mengambil spesifikasi CPU, core logis, RAM, OS, dan versi Python."""
    core_logis = os.cpu_count() or 1
    os_nama = f"{platform.system()} {platform.release()}"
    py_ver = platform.python_version()

    cpu_nama = platform.processor() or "CPU"
    ram_gb = "?"

    if platform.system() == "Windows":
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            )
            cpu_nama = winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
        except Exception:
            pass

        try:
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            stat = MEMORYSTATUSEX()
            stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat))
            ram_gb = round(stat.ullTotalPhys / (1024 ** 3))
        except Exception:
            pass

    spesifikasi = f"{cpu_nama}, {core_logis} core logis, RAM {ram_gb} GB, {os_nama}, Python {py_ver}"
    return spesifikasi, core_logis


def daftar_worker(core_logis: int):
    """Membuat daftar p: 1, 2, 4, 8, ... selama < core_logis, ditambah core_logis."""
    hasil = []
    p = 1
    while p < core_logis:
        hasil.append(p)
        p *= 2
    if core_logis not in hasil:
        hasil.append(core_logis)
    return hasil


def main():
    path_data = "data/data_kasus6.npz"
    path_csv = "hasil/ukur_skala.csv"
    ulangan = 3

    if not os.path.exists(path_data):
        print(f"File {path_data} belum ada. Jalankan gen_data.py dulu.")
        return

    os.makedirs("hasil", exist_ok=True)
    spesifikasi, core_logis = info_mesin()
    list_p = daftar_worker(core_logis)

    print(f"Mesin   : {spesifikasi}")
    print(f"Worker  : serial, {list_p} (masing-masing {ulangan} ulangan)")
    print("Mengukur... harap tutup aplikasi berat dan colokkan charger.\n")

    baris_csv = []
    waktu_per_label = {"serial": []}
    for p in list_p:
        waktu_per_label[str(p)] = []

    n_rumah = 0

    for u in range(1, ulangan + 1):
        res = jalankan_serial(path_data)
        n_rumah = res["n_rumah"]
        detik = round(res["durasi"], 2)
        baris_csv.append(["serial", u, f"{detik:.2f}", res["cek"]])
        waktu_per_label["serial"].append(detik)
        print(f"[serial] ulangan {u}/{ulangan} -> {detik:.2f} detik (cek={res['cek']})")

    for p in list_p:
        for u in range(1, ulangan + 1):
            res = jalankan_paralel(path_data, workers=p)
            detik = round(res["durasi"], 2)
            baris_csv.append([p, u, f"{detik:.2f}", res["cek"]])
            waktu_per_label[str(p)].append(detik)
            print(f"[p={p}]    ulangan {u}/{ulangan} -> {detik:.2f} detik (cek={res['cek']})")

    with open(path_csv, "w", newline="", encoding="utf-8") as f:
        f.write(f"# mesin: {spesifikasi}\n")
        f.write("# perintah: python ukur/ukur_skala.py\n")
        f.write(f"# N: {n_rumah}\n")
        writer = csv.writer(f)
        writer.writerow(["worker", "ulangan", "detik", "cek"])
        writer.writerows(baris_csv)

    print(f"\nHasil tersimpan di {path_csv}")

    t_serial = statistics.median(waktu_per_label["serial"])
    print("\n=== RINGKASAN MEDIAN, SPEEDUP, EFISIENSI, KARP-FLATT ===")
    print(f"Median serial: {t_serial:.2f} detik")
    for p in list_p:
        t_p = statistics.median(waktu_per_label[str(p)])
        speedup = t_serial / t_p
        efisiensi = (speedup / p) * 100
        if p >= 2:
            kf = ((1.0 / speedup) - (1.0 / p)) / (1.0 - (1.0 / p))
            kf_str = f"{kf:.4f}"
        else:
            kf_str = "-"
        print(
            f"p={p:<2} | median={t_p:>6.2f}s | speedup={speedup:.2f}x | "
            f"efisiensi={efisiensi:.1f}% | Karp-Flatt={kf_str}"
        )


if __name__ == "__main__":
    main()
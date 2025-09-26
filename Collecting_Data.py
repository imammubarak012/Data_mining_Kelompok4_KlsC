import pandas as pd

# === Tahap 1: Collecting Data ===
try:
    # Membaca dataset asli
    df = pd.read_csv("penjualan_barang.csv")

    # Simpan hasil tahap collecting
    df.to_csv("data_collecting.csv", index=False)

    print("✔ Tahap 1 (Collecting) selesai → data_collecting.csv berhasil dibuat")
except Exception as e:
    print("❌ Error di tahap Collecting:", e)

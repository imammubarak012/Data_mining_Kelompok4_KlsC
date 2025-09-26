import pandas as pd

# === Tahap 2: Integrasi Data ===
try:
    df = pd.read_csv("data_collecting.csv")

    # Hapus baris duplikat
    df_integration = df.drop_duplicates()

    # Normalisasi nama kolom
    df_integration.columns = [col.strip().lower().replace(" ", "_") for col in df_integration.columns]

    # Simpan hasil integrasi
    df_integration.to_csv("data_integration.csv", index=False)

    print("✔ Tahap 2 (Integrasi) selesai → data_integration.csv berhasil dibuat")
except Exception as e:
    print("❌ Error di tahap Integrasi:", e)

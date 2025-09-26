import pandas as pd

# === Tahap 3: Analisis Data ===
try:
    df_integration = pd.read_csv("data_integration.csv")

    # Statistik deskriptif (tanpa datetime_is_numeric biar kompatibel semua versi pandas)
    desc_stats = df_integration.describe(include="all")

    # Jumlah missing values
    missing = df_integration.isnull().sum()

    # Buat ringkasan analisis
    analysis = pd.DataFrame({
        "missing_values": missing,
        "data_type": df_integration.dtypes.astype(str)
    })

    # Gabungkan dengan statistik deskriptif
    analysis = analysis.join(desc_stats.transpose(), how="left")

    # Simpan hasil analisis
    analysis.to_csv("data_analysis.csv")

    print("✔ Tahap 3 (Analisis) selesai → data_analysis.csv berhasil dibuat")
except Exception as e:
    print("❌ Error di tahap Analisis:", e)

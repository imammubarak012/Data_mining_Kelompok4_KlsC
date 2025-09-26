import pandas as pd

# === Tahap 4: Validasi Data ===
try:
    df_integration = pd.read_csv("data_integration.csv")

    # Hapus baris yang semua kolomnya kosong
    df_validation = df_integration.dropna(how="all")

    # Isi missing values: numerik → median, kategorikal → mode
    for col in df_validation.columns:
        if df_validation[col].dtype in ["int64", "float64"]:
            median_val = df_validation[col].median()
            df_validation[col] = df_validation[col].fillna(median_val)
        else:
            if not df_validation[col].mode().empty:
                mode_val = df_validation[col].mode()[0]
                df_validation[col] = df_validation[col].fillna(mode_val)

    # Simpan hasil validasi
    df_validation.to_csv("data_validation.csv", index=False)

    print("✔ Tahap 4 (Validasi) selesai → data_validation.csv berhasil dibuat")
except Exception as e:
    print("❌ Error di tahap Validasi:", e)

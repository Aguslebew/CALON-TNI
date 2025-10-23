import pandas as pd
import numpy as np

# Data Calon TNI
data = {
    'nama': ['Andi', 'Budi', 'Citra', 'Dewi', 'Eka', 'Fajar', 'Gina', 'Hadi', 'Indah', 'Jilan'],
    'alamat': [
        'Jl. Merdeka No. 10',
        'Jl. Sudirman No. 5',
        'Jl. Thamrin No. 20',
        'Jl. Gatot Subroto No. 15',
        'Jl. Rasuna Said No. 8',
        'Jl. Kuningan No. 12',
        'Jl. Cikini No. 3',
        'Jl. Palmerah No. 7',
        'Jl. Senayan No. 9',
        'Jl. Kuningan No. 2'
    ],
    'tinggi': [175, 178, 180, 180, 183, 185, 170, 168, 178, 160]
}

df = pd.DataFrame(data)

print("=== Data Calon TNI ===")
print(df)

# Statistik dasar
print("\n=== Statistik Dasar Tinggi Badan ===")
print(df['tinggi'].describe())

rata2 = df['tinggi'].mean()
maks = df['tinggi'].max()
minim = df['tinggi'].min()
median = df['tinggi'].median()

print(f"\nRata-rata tinggi : {rata2:.2f} cm")
print(f"Tertinggi        : {maks} cm")
print(f"Terendah         : {minim} cm")
print(f"Median           : {median:.1f} cm")

# Calon di atas rata-rata tinggi
print("\n=== Calon di atas rata-rata tinggi ===")
print(df[df['tinggi'] > rata2])

# Urutkan dari tinggi ke terendah
print("\n=== Urutan dari Tertinggi ke Terendah ===")
print(df.sort_values(by='tinggi', ascending=False).reset_index(drop=True))

# Tambah kategori tinggi badan
def kategori_tinggi(x):
    if x >= 181:
        return 'Tinggi'
    elif x >= 171:
        return 'Sedang'
    else:
        return 'Pendek'

df['kategori'] = df['tinggi'].apply(kategori_tinggi)

print("\n=== Data dengan Kategori ===")
print(df)

# Jumlah calon per kategori
print("\n=== Jumlah Calon per Kategori ===")
print(df['kategori'].value_counts())

# Statistik lanjutan
std_dev = df['tinggi'].std()
varian = df['tinggi'].var()

print("\n=== Statistik Lanjutan ===")
print(f"Standar Deviasi : {std_dev:.2f}")
print(f"Variansi        : {varian:.2f}")

# Calon dengan tinggi badan tertinggi
tertinggi = df[df['tinggi'] == df['tinggi'].max()].iloc[0]
print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
print(f"Nama    : {tertinggi['nama']}")
print(f"Alamat  : {tertinggi['alamat']}")
print(f"Tinggi  : {tertinggi['tinggi']} cm")
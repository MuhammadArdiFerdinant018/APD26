import pandas as pd
import matplotlib.pyplot as plt

# Membaca file CSV
data = pd.read_csv("iris.csv")

# Grafik 1: Scatter plot panjang dan lebar petal
for nama, grup in data.groupby("spesies"):
    plt.scatter(grup["panjang_petal"], grup["lebar_petal"], label=nama)
plt.title("Hubungan Panjang dan Lebar Petal")
plt.xlabel("Panjang Petal (cm)")
plt.ylabel("Lebar Petal (cm)")
plt.legend(title="Spesies")
plt.savefig("grafik1.png", dpi=200, bbox_inches="tight")
plt.show()

# Grafik 2: Bar chart rata-rata ukuran tiap spesies
rata = data.groupby("spesies").mean()
rata.plot(kind="bar", figsize=(8, 5))
plt.title("Rata-rata Ukuran Bunga Iris per Spesies")
plt.xlabel("Spesies")
plt.ylabel("Ukuran (cm)")
plt.xticks(rotation=0)
plt.legend(title="Bagian Bunga", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.savefig("grafik2.png", dpi=200, bbox_inches="tight")
plt.show()
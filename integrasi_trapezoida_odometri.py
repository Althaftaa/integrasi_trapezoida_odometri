import numpy as np
import matplotlib.pyplot as plt

t = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) 
v = np.array([0, 5, 12, 18, 20, 20, 20, 15, 8, 3, 0]) 

n = len(t) - 1
h = t[1] - t[0] 

jumlah_tengah = 0
for i in range(1, n):
    jumlah_tengah += v[i]

jarak_total = (h / 2) * (v[0] + 2 * jumlah_tengah + v[n])

print(f"Hasil Integrasi Numerik:")
print(f"Total Jarak Tempuh: {jarak_total:.2f} Meter")

plt.figure(figsize=(10, 6))
plt.plot(t, v, 'ro-', label='Data Sensor (Diskrit)')
plt.fill_between(t, v, color='skyblue', alpha=0.4, label='Estimasi Jarak (Luas Area)')
plt.title('Integrasi Numerik: Menghitung Jarak dari Kecepatan')
plt.xlabel('Waktu (detik)')
plt.ylabel('Kecepatan (m/s)')
plt.legend()
plt.grid(True)
plt.show()

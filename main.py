import numpy as np

n = int(input("Input Panjang Variabel Anda = "))


x = []
y = []


for i in range (n):
    xi = float(input("Masukkan Variabel Bebas(X) = ").replace(',', '.'))
    yi = float(input("Masukkan Variabel Terikat(y) = ").replace(',', '.'))

    x.append(xi)
    y.append(yi)


X = np.array(x)
Y = np.array(y)

sum_x = np.sum(X)
sum_y = np.sum(Y)
sum_xy = np.sum(X * Y)
sum_x2 = np.sum(X *X)

b = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - (sum_x * sum_x))
a = (sum_y / n) - (b * sum_x / n)


print(f"\nPersamaan Regresi Y = {a:.2f} + {b:.2f}")

x_prediksi = float(input("Masuukan Nilai X yang Ingin di Prediksi = ").replace(',', '.'))
y_prediksi = a + b * x_prediksi

print(f"Prediksi Nilai Y Untuk X = {x_prediksi} adalah {y_prediksi:.2f}")



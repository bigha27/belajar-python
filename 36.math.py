# import math = digunakan untuk memanggil modul math

# modul math menyediakan fungsionalitas untuk operasi matematika

import math
# floor() digunakan untuk membulatkan ke bawah
print(math.ceil(3.9))

# ceil() digunakan untuk membulatkan keatas
print(math.ceil(3.1))

# sqrt() digunakan untuk menghitung akar kuadrat
print(math.sqrt(100))

# isnan() digunakan untuk memastikan suatu nilai bukan angka
print(math.isnan(3))
print(math.isnan(2.4))

# pow() digunakan untuk menghitung pangkat
print(math.pow(2, 3))

# factorial() digunakan untuk menghitung faktorial
print(math.factorial(6))

# round() digunakan untuk membulatkan angka
print(round(3.567, 2))

# hypot() digunakan untuk menghitung panjang sisi miring segitiga siku-siku

r = 7
luas = math.pi * r ** 2
print(round(luas, 2))
print(math.hypot(3, 4))
# rumus hypot akar, x ** 2 + y ** 2

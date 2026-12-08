import random

# random.seed(22) # mengatur angka acaka yang kita inginkan
# random.randint(1, 5) digunakan untuk menghasilkan angka acak dari a sampai b
print(random.randint(1, 5))

# random.choice() digunakan untuk memilih salah satu dari list

buah = ["apel", "semangka", "alpukat", "pepaya"]
print(random.choice(buah))


random.shuffle(buah) # digunakan untuk mengacak list
buah2 = ["apel", "semangka", "alpukat", "pepaya"]
print(buah2)
random.shuffle(buah2) 
print(buah2)

# random.sample() digunakan untuk mengambil beberapa data berbeda dari list
buah3 = ["apel", "semangka", "alpukat", "pepaya"]
print(random.sample(buah3, 3)) # mengambil 3 data berbeda dari list

# random.choice() digunakan untuk mengambil 1 data dari list
buah4 = ["apel", "semangka", "alpukat", "pepaya"]
print(random.choice(buah4)) # mengambil 1 data dari list
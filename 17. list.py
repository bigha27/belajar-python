# list adalah tipe data yang digunakan untuk penulisan yang banyak lebih mudah dan lebih cepat atau bisa disebut sebagai tipe data yang dapat menampuny banyak data
# bnetuknya [data1, data2, data3, data4]

# contoh tanpa list 
data1 = "nabigha" 
data2 = "Asyam"
data3 = "Darwisy"

print(data1, data2, data3)


#dengan list
data = ["nabigha", "Asyam", "Darwisy", 16, 27, 28]
print(data)
print(type(data))  # type() digunakan untuk mengecek tipe data



# mengakses data dengan menggunakan list
# untuk mengakses data pada list kita bisa menggunakan index
# index dimulai dari 0,1,2,3,4,5,6  
buah = ["apel", "jeruk", "mangga", "anggur", "pisang"]
print(buah[0]) 
print(buah[1])  
print(buah[3])   
print(buah[4])  

# kalau -1 itu artinya index terakhir
buah_2 = ["apel", "jeruk", "mangga", "anggur", "pisang"]
print(buah_2[-1])
print(buah_2[-2])
print(buah_2[-3])
print(buah_2[-5])

# ubah [index] = "data" digunakan untuk emngubah data yang ada dialam list
hewan = ["kucing", "anjing", "kelinci", "ular", "ayam"]
hewan[1] = "buaya"  # mengubah data index ke 1 menjadi buaya

print(hewan)

# method append() digunakan untuk menambahkan data ke dalam list
hewan_2 = ["kucing", "anjing", "kelinci", "ular", "ayam"]
hewan_2.append("buaya")  # menambahkan data buaya ke dalam list
print(hewan_2)


# insert = meyisipkan data ke dalam list dengan index tertentu
# insert(index, data)

hewan_3 = ["kucing", "anjing", "kelinci", "ular", "ayam"]
hewan_3.insert(1, "buaya")  # menambahkan data buaya di index ke 2
print(hewan_3)

# menggabung 1 list ke list yang lain
# extend() digunakan untuk menambahkan data dari 1 list ke list yang lain
hewan_4 = ["kucing", "anjing", "kelinci", "ular", "ayam"]
hewan_5 = ["buaya", "sapi", "kambing", "kuda", "bebek"]
hewan_4.extend(hewan_5)  # menambahkan data dari list hewan_5 ke list hewan_4
print(hewan_4)

# hapus data dari list
# remove() digunakan untuk menghapus data dari list
try:
    hewan_6 = ["kucing", "anjing", "kelinci", "ular", "ayam"]
    hewan_6.remove("anjing")  # menghapus data kelinci dari list
    hewan_6.remove("sapi") # bakalan error kalau data yang dihapus tidak ada di dalam list
except:
    print("data yang dihapus tidak ada di dalam list")

print(hewan_6)

# menghapus data dengan pop() dengan del
# pop() digunakan untuk menghapus data dari list dengan index tertentu
# del digunakan untuk menghapus data dari list dengan index tertentu

#pop(index)
hewan_7 = ["kucing", "anjing", "kelinci", "ular", "ayam"]
yang_dihapus =hewan_7.pop(1)  # menghapus data index ke 1 dari list
print(f"Data yang dihapus: {yang_dihapus}")
print(hewan_7)

# del 
del hewan_7[2]  # menghapus data index ke 2 dari list

print(hewan_7)

# for loop pada list
# for b in list digunakan untuk melakukan perulangan pada list sebnyak data yang ada di dalam list
# b akan mewakili data yang ada di dalam list

hewan_8 = ["kucing", "anjing", "kelinci", "ular", "ayam"]

for b in hewan_8:
    print(b)

# len(list) digunakan untuk menghitung jumlah data yang ada di dalam list
hewan_9 = ["kucing", "anjing", "kelinci", "ular", "ayam"]
print(len(hewan_9))  # menghitung jumlah data yang ada di dalam list

for i in range(len(hewan_9)):
    print(f"data ke - {i} adalah {hewan_9[i]}")  # mengakses data pada list dengan index

angka = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
genap = []
ganjil = []
for n in angka:
    if n % 2 == 0:
        genap.append(n)
    else:
        ganjil.append(n)

print(f"bilangan genap: {genap}")
print(f"bilangan ganjil: {ganjil}")

# function function dalam list
# len() = digunakan unruk menghitung jumlah data yang ada di dalam list
# max() = digunakan untuk mencari data terbesar yang ada di dalam list
# min() = digunakan untuk mencari data terkecil yang ada di dalam list
# sum() = digunakan untuk menjumlahkan data yang ada di dalam list

nilai_ujian = [80, 90, 70, 60, 50, 100]
print(len(nilai_ujian))  # menghitung jumlah data yang ada di dalam list
print(max(nilai_ujian))  # mencari data terbesar yang ada di dalam list
print(min(nilai_ujian))  # mencari data terkecil yang ada di dalam list
print(sum(nilai_ujian))  # menjumlahkan data yang ada di dalam list

nama_mahasiswa = ["a", "b", "c", "d", "e"]
print(max(nama_mahasiswa))  # mencari data terbesar yang ada di dalam list
print(min(nama_mahasiswa))  # mencari data terkecil yang ada di dalam list

# sort() = digunakan untuk mengurutkan data dari yang terkceil ke yang terbesar
# reverse() = digunakan untuk mengurutkan data dari yang belakang ke yang depan

angka_2 = [10, 20 , 30, 40, 50, 60, 70, 80, 90, 100]
angka_2.sort()  # mengurutkan data dari yang terkecil ke yang terbesar
print(angka_2)

angka_2 = [10, 20 , 30, 40, 50, 60, 70, 80, 90, 100]
angka_2.sort(reverse=True)
print(angka_2)

angka_2 = [10, 20 , 30, 40, 50, 60, 70, 80, 90, 100, 123, 1110]
angka_2.reverse()  # mengurutkan data dari yang belakang ke yang depan
print(angka_2)


# tipe data bolean itu tipe data yang hanya memiliki 2 nilai yaitu True dan False
# huruf awalnya harus huruf besar
print(True)
print(False)
print(type(True))
print(type(False))


# function in di list = digunakan untuk mengecek apakah data ada di dalam list atau tidak
buah_3 = ["apel", "jeruk", "mangga", "anggur", "pisang"]
print("anggur" in buah_3)  # mengecek apakah data anggur ada di dalam list atau tidak
print("sirsak" in buah_3)  # mengecek apakah data sirsak ada di dalam list atau tidak

# function count digunakan untuk menghitung jumlah data yang ada di dalam list
buah_4 = ["apel", "jeruk", "mangga", "anggur", "pisang", "apel", "jeruk", "mangga", "anggur", "pisang"]
print(buah_4.count("apel"))  # menghitung jumlah data apel yang ada di dalam list
print(buah_4.count("jeruk"))  # menghitung jumlah data jeruk yang ada di dalam list
print(buah_4.count("sirsak"))  # 0 jika tidak ada data sirsak yang ada di dalam list

# function index digunakan untuk mengambil index dari data dalam list
buah_5 = ["jeruk", "apel", "mangga", "sirsak", "pisang"]
print(buah_5.index("apel"))
#print(buah_5.index(semangka)) # bakalan error karena tidak ditemukan buah semangka dalam list


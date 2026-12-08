import os
# libariry os adalah library yang digunakan untuk berinteraksi dengan sistem operasi

print(os.getcwd()) # digunakan untuk menampilkan direktori kerja saat ini


nama_file = input("masukkan nama file: ") # meminta nama file yang akan dibuat
if os.path.splitext(nama_file)[1] == ".py": # digunakan untuk memeriksa apakah nama file memiliki ekstensi atau tidak
    print("file berhasil dibuat") # jika nama file memiliki ekstensi .py maka akan menampilkan pesan file berhasil dibuat
else:
    print("file gagal dibuat") # jika nama file tidak memiliki ekstensi .py maka akan menampilkan pesan file gagal dibuat

file = os.path.splitext("hack.py")[0]  # digunakan untuk memisahkan nama file dan ekstensi
print(file) # digunakan untuk menampilkan nama file tanpa ekstensi

# basename() digunakan untuk menampilkan nama file dari path
path = "D:/Belajar Python/36.math.py"
print(os.path.basename(path)) # digunakan untuk menampilkan nama file dari path

# getsize() digunakan untuk menampilkan ukuran file dalam byte
print(os.path.getsize("./36.math.py")) # digunakan untuk menampilkan ukuran file dalam byte


os.makedirs("tes", exist_ok=True) # digunakan untuk membuat folder baru

# listdir() digunakan untuk menampilkan daftar file dan folder dalam direktori
print(os.listdir("./projek/")) # digunakan untuk menampilkan daftar file dan folder dalam direktori



# rename() digunakan untuk mengganti nama file atau folder
# remove() digunakan untuk menghapus file atau folder

with open("./laporan/laporan.txt", "w") as f: # digunakan untuk membuat file baru
    f.write("ini adalah file a.txt") # digunakan untuk menulis ke dalam file

print(os.listdir("./laporan/")) # digunakan untuk menampilkan daftar file dan folder dalam direktori
os.rename("./laporan/laporan.txt", "./laporan/laporan_baru.txt") # digunakan untuk mengganti nama file atau folder

print(os.listdir("./laporan/")) # digunakan untuk menampilkan daftar file dan folder dalam direktori

os.remove("./laporan/laporan_baru.txt") # digunakan untuk menghapus file atau folder
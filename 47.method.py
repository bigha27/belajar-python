# method adalah funtion yang ada di dalam class
# semua function yang ada di dalam class itu disebut method
# parameter self() itu seperti petunjuk ke object itu sendiri, artinya kalau bisa mengakses semua atribute yang melekat dengan self/object itu sendiri

class Sekolah:
    def __init__(self, nama, alamat, jumlah_siswa):
        self.nama = nama
        self.alamat = alamat
        self.jumlah_siswa = jumlah_siswa

    def ucapan_selamat_datang(self, mau_ke_siapa, kelas=1):
        print(f"Selamat datang {mau_ke_siapa} {kelas} di sekolah {self.nama} yang beralamat di {self.alamat} dengan jumlah siswa {self.jumlah_siswa}")

smk2 = Sekolah("SMK Negeri 2", "Jl. Lhong Raya", 1000)
smk2.ucapan_selamat_datang("nabigha", 2)

# method juga bisa merubah atribute
class Rekening:
    def __init__(self, saldo):
        self.saldo = saldo
    def setor(self, n):
        self.saldo += n
    def tarik(self, n):
        if n > self.saldo:
            print("Saldo anda kurang")
        else:
            self.saldo -= n

rekening1 = Rekening(1000000)
rekening1.setor(500000)
rekening1.tarik(900000)
print(rekening1.saldo)

# isintance adalah method yang digunakan untuk mengecek apakah sebuah object itu merupakan instance dari class tertentu atau bukan
class Siswa:
    def __init__(self, nama, alamat, jumlah_siswa):
        self.nama = nama
        self.alamat = alamat
        self.jumlah_siswa = jumlah_siswa

    def sapa(self):
        print(f"Halo, {self.nama}")

siswa1 = Siswa("Nabigha", "Jl. Merdeka", 100)
siswa2 = Siswa("asyam", "Jl. Diponegoro", 150)
sekolah = Sekolah("SMK Negeri 2", "Jl. Lhong Raya", 1000)
print(isinstance(siswa1, Siswa))
print(isinstance(siswa2, Sekolah))

# instance dalam list
data_siswa = [siswa1, siswa2]
for i in data_siswa:
    i.sapa()

# atribute error adalah error yang terjadi ketika kita mencoba mengakses atribute yang tidak ada di dalam class
# print(siswa1.tidak)

# type error adalah error yang terjadi ketika kita mencoba mengakses method yang tidak ada di dalam class
# siswa3 = Siswa()

class keranjang:
    def __init__(self):
        self.isi = []
    def tambah(self, item):
        self.isi.append(item)
k = keranjang()
k.tambah("Indomie")
k.tambah("Mie Sedaap")
print(k.isi)

# constructor adalah method yang akan dijalankan ketika object dibuat, constructor biasanya digunakan untuk menginisialisasi atribute dari object tersebut
class Rekening:
    def __init__(self, pemilik):
        self.pemilik = pemilik
        self.saldo = 0
r = Rekening("Nabigha")
print(r.saldo)
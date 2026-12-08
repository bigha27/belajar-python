from datetime import *
# libary datetime digunakan untuk memanipulasi tanggal dan waktu


d = datetime(2026, 12, 1, 17, 33) # digunakan untuk membuat tanggal dan waktu
print(d)
print(d.year) # digunakan untuk menampilkan tahun
print(d.month) # digunakan untuk menampilkan bulan
print(d.day) # digunakan untuk menampilkan hari
print(d.hour) # digunakan untuk menampilkan jam
print(d.minute) # digunakan untuk menampilkan menit
print(d.second) # digunakan untuk menampilkan detik
print(d.microsecond) # digunakan untuk menampilkan mikrodetik

waktu_sekarang = datetime.now() # digunakan untuk menampilkan waktu sekarang
print(waktu_sekarang)


d = datetime(2026, 12, 1, 17, 33)
print(d.strftime("%A %d %B %Y %H:%M:%S"))

print(((d + timedelta(days=7))).month) # digunakan untuk menambahkan waktu
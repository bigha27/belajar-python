# if else adalah percabangan di bahasa pemrograman
# if akan dieksekusi jika kondisinya memenuhi
# else akan dieksekusi jika kondisi if tidak memenuhinya

# untuk pengecekan kita bisa pakai
# == untuk sama dengan
# != untuk tidak sama dengan
# > untuk lebih besar 
# < untuk lebih kecil
# >= untuk lebih besar sama dengan
# <= untuk lebih kecil sama dengan

nilai = 70
if nilai >= 80:
    print("lulus")
else:
    print("tidak lulus")


# elif

nilai = input("berapa nilai anda ?: ")
nilai = int(nilai) # untuk mengubah tipe data string ke integer

if nilai >= 80:
    print("lulus dengan predikat A")
elif nilai >= 70:
    print("lulus dengan predikat B")
elif nilai >= 60:
    print("lulus dengan predikat C")
else:
    print("lulus dengan predikat D")


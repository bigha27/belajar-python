# exception as e itu menyimpan teks detail error nya

try:
    angka = int(input("masukkan angka:"))
    print(10/angka)
except ValueError as e:
    print(e)
    print(f"detail error : {e}")
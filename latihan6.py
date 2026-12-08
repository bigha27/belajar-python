# mudah
try:
    angka = int(input("masukkan angka:"))
except ValueError:
    print("variabel yang anda masukkan bukan lah angka")

# sedang
try:
    a = int(input("masukkan angka pembagi nya:"))
    b = int(input("masukkan angka yang akan di bagikan:"))

    print(f"hasil: {a/b}")
except ValueError:
    print("variabel yang anda masukkan bukan angka!")
except ZeroDivisionError:
    print("tidak boleh dibagi dengan 0")

# tantangan


while True:
    nama_file = input("Nama file? ")

    try:
        file = open(nama_file, "r")
        isi = file.read()
        print(isi)
        file.close()
        break

    except FileNotFoundError:
        print("File tidak ada")
    


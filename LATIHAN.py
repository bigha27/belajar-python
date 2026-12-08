# baca file dengan aman

try:
    f = open("angka.txt", "r")
    total = 0
    for baris in f:
        total = total + int(baris)
    f.close()
    print("total:", total)
except FileNotFoundError:
    print("file tidak ada")

except ValueError:
    print("ada baris bukan angka")
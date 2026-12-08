# instance atribute adalah atribut yang dimiliki oleh setiap instance/object dari sebuah class
# def __init__() itu adalah kontstruktor, yang dimana akan dijalankan otomatis ketika object dibuat dari class tersebut
# self() itu seperti petunjuk ke object itu sendiri
# self.nama itu adalah instance atribute/object atribute

class Siswa:
    # costructor __init_() yang akan dijalankan otomatis ketika object dibuat dari
    def __init__(self, nama, umur, kelas):
        # atribute object/instance atribute
        self.nama = nama # instance atribute
        self.umur = umur # instance atribute
        self.kelas = kelas # instance atribute

nabigha = Siswa("Nabigha", 16, "XI TEI-1")
print(nabigha.nama) 
print(nabigha.umur) 
print(nabigha.kelas) 

# mengubah atribute
nabigha.nama = "Nabigha Asyam Darwisy"
print(nabigha.nama)

# menambah atribute
nabigha.hobi = ["main game", "baca manga", "nonton anime"]
print(nabigha.hobi)

# tiap object itu memiliki instance atribute sendiri
nabigha = Siswa("Nabigha", 16, "XI TEI-1")
Asyam = Siswa("Asyam", 17, "XI TEI-1")

print(nabigha.umur)
print(Asyam.umur)


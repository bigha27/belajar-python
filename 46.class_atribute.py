# class atribute berbeda dengan instance atribute
# class atribute adalah atribut yang dimiliki oleh class itu sendiri, artinya semua object yang dibuat dari class tersebut akan memiliki atribut yang sama
# class atribute bisa diakses oleh semua object dari class tersebut
# intance atribute hanya dimiliki oleh object itu sendiri

class Mobil:
    # class atribute (bisa diakses oleh semua object)
    made_in = "Indonesia"

    def __init__(self, merk, tipe, warna):
        # instance atribute (hanya dimiliki oleh object itu sendiri)
        self.merk = merk
        self.tipe = tipe
        self.warna = warna

avanza = Mobil("Toyota", "medium", "Hitam")
pajero = Mobil("Mitsubishi", "high", "Putih")

print(avanza.made_in) # mengakses class atribute
print(pajero.made_in) # mengakses class atribute

Mobil.made_in = "Jepang" # mengubah class atribute
print(avanza.made_in) # mengakses instance atribute
print(pajero.made_in) # mengakses instance atribute

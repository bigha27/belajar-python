class Produk:
    def __init__(self, harga):
        self.harga = harga
    def diskon(self, persen):
        return self.harga * (100 - persen) / 100

items = [Produk(100000), Produk(200000)]
total = 0
for p in items:
    total += p.diskon(50)
print(total)
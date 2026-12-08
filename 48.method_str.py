# method __str__ adalah method khusus digunakan untuk memanggil obejct ketika kita melakukan print ke obejct tersebut

class Siswa:
    def __init__(self, nama):
        self.nama = nama

    def __str__(self):
        return f"ini adalah object siswa  dengan nama {self.nama}"

siswa = Siswa("nabigha")
print(siswa)
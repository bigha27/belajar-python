# parameter adalah nilai yang dimasukkan kedalam function
# jika function memiliki parameter, itu ketika pemanggilan wajib diisi / 

def masak_mie(nama_mie, rebus_atau_goreng, jumlah_porsi):
    print(f"buka kemasan mie {nama_mie}")
    print(f"akan dimasak secara {rebus_atau_goreng}")
    print(f"akan dimasak sebanyak {jumlah_porsi} porsi")
    print(f"masak sebentar")
    print(f"mie {nama_mie} selesai dimasak")

    # pemanggilan nya wajib ada parameternya
masak_mie("indomie", "rebus", 3)

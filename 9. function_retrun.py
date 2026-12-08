# return di function adalah mengembealikan nilai ke pemanggilan function
# jika tidak return itu akan mennghasilkan none
# retun itu seperti kembalian

def luas_persegi(sisi):
    hasil = sisi * sisi
    print("berhasil dihitung")
    return hasil

luas = luas_persegi(10)
print(luas)
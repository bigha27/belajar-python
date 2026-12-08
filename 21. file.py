# file bisa dibuka dengan bantuan function open()
# function open memiliki 2 parameter
# parameter pertama itu adalah nama file
# parameter kedua itu adalah mode
# mode itu adalah cara membuka file

f = open("data/bank.txt", "r") # r = read
print(f)
print(type(f))
print(f.read())
f.close()


# with open = akan menutup file secara otomatis

with open("data/bank.txt", "r") as file:
    isi = file.read()

print(isi)

# print(file.read()) # error karena file nya sudah ditutup

# with open("data/bank1.txt", "r") as file:
#     isi = file.read()

# print(isi)  # bakalan error karena file nya itu tidak ada


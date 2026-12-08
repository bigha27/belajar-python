# method pada object file
# read() = digunakan untuk membaca seluruh isi file
# readline() = digunakan untuk membaca satu baris 
# readlines() = digunakan untuk memabaca seluruh isi dalam file kemudian isi nya di di kembalikan dalam bentuk list

with open("data/bank.txt", "r") as f:
   print(f.read())
   print(f.readline(5))
   isi =f.readlines()

print(isi)
print(type(isi))
print(isi[1])
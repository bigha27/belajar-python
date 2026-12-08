# while loop = adalah perulangan berdasrarkan kondisi
# while loop akan dieskeskusi selama kondisinya memnenuhi
# while loop akan berhenti ketika kondisi tidak terpenuhi

hitung = 0

while hitung < 10:
    print(hitung)
    hitung = hitung + 1

# infinite loop = adalah perulangan yang tidak akan berhenti

# n = 1
# while n < 10:
#     print(n)


# contoh implementasi password
password = "nabigha"
kata = ""

while kata != password:
    kata = input("masukkan password: ")
print("Password benar!")
print("login berhasil!")
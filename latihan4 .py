# rahasia = 10
# while True:
#     try:
#         tebakan = int(input("masukkan tebakan: "))
#     except ValueError:
#         print("inputan yang anda masukkan bukan angka")
#         continue


#     if tebakan == rahasia:
#         print("tebakan anda benar")
#         break
#     else:
#         print("tebakan anda salah")


kata = "codingan"
vokal = 0 
for i in kata:
    if i in "aiueo":
        vokal = vokal + 1
print(vokal)
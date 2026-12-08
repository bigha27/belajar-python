nilai = [70, 80, 85, 90, 100]
while len(nilai) < 8:
    try:
        n = int(input("nilai: "))
        nilai.append(n)
    except ValueError:
        print("nomor yang anda masukkan bukan angka! silahkan masukkan angka!")
print(nilai)
print(sum(nilai) / len(nilai))
print(max(nilai))
print(min(nilai))

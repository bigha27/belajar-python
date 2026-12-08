# loop
# for loop digunkana untuk melakukan perulangan dengan jumlah yang jelas
# for kata yang digunakan untuk memuali loop

# range (stop)
for i in range(10):
    print(i)
    

# range (start, stop)
for i in range(1, 11):
    print(i)

# range (start, stop, step)
for i in range(1, 11, 2):
    print(i)

# for loop

for i in range(1, 11):
    print(f"3 x {i} = {3 * i}")

# contoh implementasi for loop
total = 0
for i in range(1, 11):
    total = total + i  

print(f"Totalnya adalah {total}")


# contoh for-string
for i in "Python":
    print(i)

# for-string untuk hitung karakter
kata = "banana"
count = 0
for i in kata:
    if i == "a":
        count = count + 1
print(f"Jumlah huruf a ada {count}")
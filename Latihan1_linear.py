#Nama = Rifka Aulia Putri
#NIM = 552010125015
#Praktikum 5

def linear_search(data, target):
    count = 0
    for i in range(len(data)):
        count += 1
        if data[i] == target:
            return i, count   # diperbaiki (bukan 1)
    return -1, count


print("=== PROGRAM LINEAR SEARCH ===")

while True:
    data = [4, 8, 15, 16, 23, 42]
    print("\nData:", data)

    # VALIDASI INPUT
    try:
        target = int(input("Masukkan angka yang dicari: "))
    except:
        print("Input harus angka!")
        continue

    posisi, langkah = linear_search(data, target)

    # OUTPUT LEBIH JELAS
    if posisi != -1:
        print(f"Angka {target} ditemukan di index {posisi}")
    else:
        print(f"Angka {target} tidak ditemukan")

    print("Jumlah langkah:", langkah)

    # ULANG PROGRAM
    ulang = input("Cari lagi? (ya/no): ")
    if ulang.lower() != 'y':
        print("Program selesai")
        break
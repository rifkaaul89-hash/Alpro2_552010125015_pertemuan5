#Nama = Rifka Aulia Putri
#NIM = 552010125015
#Praktikum 5

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def linear_search(data, target):
    count = 0
    for i in range(len(data)):
        count += 1
        if data[i] == target:
            return i, count
    return -1, count


def binary_search(data, target):
    low = 0
    high = len(data) - 1
    count = 0

    while low <= high:
        count += 1
        mid = (low + high) // 2

        if data[mid] == target:
            return mid, count
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, count


data = list(range(1, 101))

print("=== UJI DATA 1–100 ===")
print("Masukkan angka: 1, 50, 100, atau angka lain (tidak ada)\n")

while True:
    try:
        target = int(input("Masukkan angka yang dicari: "))
    except:
        print("Input harus angka!")
        continue

    pos_l, langkah_l = linear_search(data, target)
    pos_b, langkah_b = binary_search(data, target)

    print("\nHasil:")

    # Linear
    if pos_l != -1:
        print(f"Linear  : ditemukan di index {pos_l}, langkah = {langkah_l}")
    else:
        print(f"Linear  : tidak ditemukan, langkah = {langkah_l}")

    # Binary
    if pos_b != -1:
        print(f"Binary  : ditemukan di index {pos_b}, langkah = {langkah_b}")
    else:
        print(f"Binary  : tidak ditemukan, langkah = {langkah_b}")

    ulang = input("\nUji lagi? (y/n): ")
    if ulang.lower() != 'y':
        break
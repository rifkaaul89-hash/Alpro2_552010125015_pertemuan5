#Nama = Rifka Aulia Putri
#NIM = 552010125015
#Praktikum 5

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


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


count_run = 0  # menghitung berapa kali program dijalankan

while True:
    count_run += 1

    # CLEAR OTOMATIS SETIAP 3 KALI
    if count_run % 3 == 0:
        clear_screen()

    print("\n=== PROGRAM BINARY SEARCH ===")
    data = [4, 8, 15, 16, 23, 42]
    print("Data:", data)

    try:
        target = int(input("Masukkan angka yang dicari: "))
    except:
        print("Input harus angka!")
        continue

    posisi, langkah = binary_search(data, target)

    if posisi != -1:
        print(f"Angka {target} ditemukan di index {posisi}")
    else:
        print(f"Angka {target} tidak ditemukan")

    print("Jumlah langkah:", langkah)

    ulang = input("\nCari lagi? (y/n): ")
    if ulang.lower() != 'y':
        break
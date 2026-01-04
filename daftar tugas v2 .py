import os

todo_list = []

while True:
    # Bagian ini membuat tampilan seperti layar kalkulator
    print("\n" + "┌──────────────────────────────┐")
    print("│         TODO LIST v1         │")
    print("├──────────────────────────────┤")
    
    # Menampilkan jumlah tugas saat ini di 'layar'
    count = len(todo_list)
    print(f"│  Tasks: {count}                    │")
    print("├──────────────────────────────┤")
    print("│  [ 1 ] TAMBAH   [ 2 ] LIHAT  │")
    print("│  [ 3 ] HAPUS    [ 4 ] KELUAR │")
    print("└──────────────────────────────┘")

    pilihan = input("  PILIH TOMBOL: ")

    if pilihan == "1":
        tugas = input("\n── Input Tugas: ")
        if tugas.strip():
            todo_list.append(tugas)
            print("── STATUS: Berhasil!")
        else:
            print("── STATUS: Gagal (Kosong)")

    elif pilihan == "2":
        print("\n┌──────── DAFTAR TUGAS ────────┐")
        if not todo_list:
            print("│        (Masih Kosong)        │")
        else:
            for i, tugas in enumerate(todo_list, start=1):
                # Memastikan teks tetap rata dalam kotak
                print(f"│ {i}. {tugas[:22]:<24} │")
        print("└──────────────────────────────┘")
        input("  Tekan Enter...")

    elif pilihan == "3":
        if not todo_list:
            print("\n── STATUS: Tidak ada data")
        else:
            print("\n--- HAPUS TUGAS ---")
            for i, tugas in enumerate(todo_list, start=1):
                print(f"[{i}] {tugas}")
            
            try:
                nomor = int(input("\n── Tekan Nomor: "))
                if 1 <= nomor <= len(todo_list):
                    todo_list.pop(nomor - 1)
                    print("── STATUS: Terhapus")
                else:
                    print("── STATUS: Nomor Salah")
            except ValueError:
                print("── STATUS: Gunakan Angka")

    elif pilihan == "4":
        print("\n  Tidak ada perintah.. sampai jumpa!")
        break
    
    else:
        print("\n  ERROR: Tombol Salah")
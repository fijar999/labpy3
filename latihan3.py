# membuat program simulasi mesin ATM

saldo = 1000000 

while True:
    print(f"\nSaldo saat ini: Rp {saldo}")
    print("1. Tarik Uang")
    print("2. Keluar")

    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        jumlah = int(input("Masukkan jumlah penarikan: "))

        if jumlah <= saldo:
            saldo -= jumlah
            print("Penarikan berhasil!")
        else:
            print("Saldo tidak mencukupi!")

        if saldo == 0:
            print("\nSaldo Anda telah habis.")
            print("Terima kasih telah menggunakan ATM!")
            break
        lanjut = input("apakah anda ingin melanjutkan transaksi? (ya/tidak): ").lower()
        if lanjut == "ya":
            continue
        elif lanjut == "tidak":
            print("transaksi selesai")

    elif pilihan == "2":
        print("\nTerima kasih telah menggunakan ATM!")
        break

    else:
        print("Pilihan tidak valid! Silakan pilih 1 atau 2.")

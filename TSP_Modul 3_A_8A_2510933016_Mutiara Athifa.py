film={
    1:("AVATAR",30000),
    2:("MOANA",40000),
    3:("HARRY POTTER",50000),
    4:("NARNIA",60000),
}

print("\n===PEMESANAN TIKET BIOSKOP ===")
print("=====================================")
print("Selamat Datang!Masukkan PIN terlebih dahulu")

salah=0
while salah <3:
        pin=int(input("Masukkan PIN:"))
        if pin==3016:
            print("PIN ANDA BENAR! SILAHKAN MULAI TRANSAKSI.")
            break
        salah +=1
        print(f"PIN ANDA SALAH!! SISA {3-salah} KESALAHAN.")
        
else:
        print("Kesalahan lebih dari 3, Program selesai.")
        exit()
while True:
        print("\n====DAFTAR FILM====")
        for nomor,(nama, harga) in film.items():
            print(f"{nomor}.FILM {nama}-HARGA Rp{harga:,}")
        while True:
            try:
                Pilihan=int(input("\nPilih film(1-4):"))
                if Pilihan in film:
                    break
                print("Pilihan film tidak tersedia!Coba lagi") 
            except ValueError:
                print("MASUKKAN BERUPA ANGKA!")
        try:
            jumlah=int(input("Pilih jumlah tiket:"))
            if jumlah<=0:
                  print("jumlah harus positif")
                  continue
        except ValueError:
                print("MASUKKAN BERUPA ANGKA")
                continue
        
        nama,harga=film[Pilihan]
        total=harga*jumlah
        print(f"\nFILM {nama}-{jumlah} tiket-Rp{total}")
        print("Transaksi selesai!")

        mengulang=input("\n Apakah ingin melakukan transaksi lagi?(ya/tidak):").strip().lower()
        if mengulang =="ya":
             continue
        elif mengulang=="Tidak":
            print("Terima kasih!, Program Selesai.")
            break
            
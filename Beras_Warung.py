# Author: Dylan Lomban
print ("==================== SISTEM BERAS WARUNG ====================")

print ("\nPilih Jenis Beras:")
print ("*1. Beras Premium Pulen (Rp.13.500/Kg)")
print ("*2. Beras Medium (Rp.12.000/Kg)")
print ("*3. Beras Pera (Rp.10.100/Kg)")

pilihan = input("\nMasukan pilihan Beras (1/2/3):")

if pilihan == "1":
    Beras = "Beras Premium Pulen"
    harga = 13000
elif pilihan == "2":
    Beras = "Beras Medium"
    harga = 12000
elif pilihan == "3":
    Beras = "Beras Pera"
    harga = 10100
else:
    print ("\nPilihan Tidak valid")
    import sys
    sys.exit()

input_nominal = input("\nMasukan Nominal uang untuk pembelian (Rp):")
nominal = float(input_nominal.replace(".", ""))

Kg = nominal // harga

print ("\n==================STRUK BELANJA==================")
print ("Jenis Beras: ", Beras)
print ("harga / Kg                    : Rp{:,}".format(harga).replace(",", "."))
print ("Nominal Bayar                 : Rp{:,}".format(nominal).replace(",", "."))
print ("Jumlah Kg Beras yang didapat  : {:,}Kg".format(Kg))

print("\nTerimakasih sudah berbelanja di toko beras kami......")


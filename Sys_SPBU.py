# Author: Dylan Lomban
print ("================ SISTEM SPBU =================")

print ("\nPilih jenis BBM")
print ("*1. Pertalite        (Rp. 10.000/Liter)")
print ("*2. Pertamax         (Rp. 16.250/Liter)")
print ("*3. Pertamax Turbo   (Rp. 19.300/Liter)")

pilihan = input("\nMasukan pilihan BBM (1/2/3):")

if pilihan == "1":
    BBM = "Pertalite"
    harga = 10000
elif pilihan == "2":
    BBM = "Pertamax"
    harga = 16250   
elif pilihan == "3":
    BBM = "Pertamax Turbo"
    harga = 19300
else:
    print("\nPilihan tidak valid")
    import sys
    sys.exit()

input_nominal = input("\nMasukan nominal pembelian (Rp):")
nominal = int(input_nominal.replace(".", ""))

liter = nominal / harga

print("\n================ STRUK PEMBELIAN =================")
print("Jenis BBM: ", BBM)
print("Harga / Liter      : Rp{:,}".format(harga).replace(",", "."))
print("Nominal Bayar      : Rp{:,}".format(nominal).replace(",", "."))
print("BBM Didapatkan     : {:>2f} Liter".format(liter))

print("\nTerimakasih sudah membeli BBM menggunakan layanan SPBU kami...")

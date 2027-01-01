# Author: Dylan Lomban
jumlah_siswa = int(input("berapa banyak siswa yang akan diberi nilai?"))

data_siswa = []

for i in range(jumlah_siswa):
    print(f"\n=== Data Siswa PAB XIV {i + 1} ===")
    nama = input("\nMasukan Nama Siswa : ")
    nilai = int(input("\nMasukan Nilai Siswa : "))

    if nilai >= 92:
        grade = "A"
    elif nilai >= 85:
        grade = "B"
    elif nilai >= 75:
        grade = "C"
    elif nilai >= 60:
        grade = "D"
    elif nilai >= 40:
        grade = "E"
    else:
        grade = "F"

    data_siswa.append({
        "nama": nama,
        "nilai": nilai,
        "grade": grade
    })

print("\n===== Daftar Data Siswa =====")

print("-" * 50)
print(f"{'No': <5} {'nama': <15} {'nilai': <10} {'grade': <5}")
print("-" * 50)

for no, siswa in enumerate(data_siswa, start = 1):
    print(
        f"{no:<5} "
        f"{siswa['nama']:<15} "
        f"{siswa['nilai']: <11.1f} "
        f"{siswa['grade']:<15}"
    )

print("-" * 50)

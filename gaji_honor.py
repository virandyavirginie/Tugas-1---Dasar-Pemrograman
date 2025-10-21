nama = input("Nama Karyawan :")
jabatan = int(input("Golongan jabatan karyawan [1/2/3] :"))
pendidikan = input("Golongan pendidikan karyawan [SMA/D1/D3/S1]: ")
jam_kerja = int(input("Jumlah jam kerja karyawan :"))
gaji = 300000

tunjangan_jabatan = 0
tunjangan_pendidikan = 0

if jabatan == 1:
    tunjangan_jabatan = 0.05 * gaji
elif jabatan == 2:
    tunjangan_jabatan = 0.1 * gaji
elif jabatan == 3:
    tunjangan_jabatan = 0.15 * gaji
else:
    print ("Golongan jabatan tidak ada ")
    
if pendidikan=="SMA":
    tunjangan_pendidikan = 0.025 * gaji
elif pendidikan =="D1":
    tunjangan_pendidikan = 0.05 * gaji
elif pendidikan=="D3":
    tunjangan_pendidikan = 0.2 * gaji
elif pendidikan=="S1":
    tunjangan_pendidikan = 0.3 * gaji
else:
    print ("Golongan pendidikan tidak ada ")

if jam_kerja > 8:
    lembur = jam_kerja - 8
    tunjangan_lembur = lembur * 3500
else: 
    tunjangan_lembur = 0

total_gaji = gaji + tunjangan_jabatan + tunjangan_pendidikan + tunjangan_lembur

print ("----------Total gaji yang diterima karyawan----------")
print ("Nama karyawan  : ", nama)
print ("Tunjangan jabatan  : ", tunjangan_jabatan)
print ("Tunjangan pendidikan  : ", tunjangan_pendidikan)
print ("Honor lembur  : ", tunjangan_lembur)
print ("Total gaji adalah   : ", total_gaji)

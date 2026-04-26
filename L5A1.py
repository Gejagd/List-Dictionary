mahasiswa = []

def tampilkan_data():
    if not mahasiswa:
        print("\nNo Data!")
    else:
        print("\n==== Daftar Mahasiswa ====")
        for i, m in enumerate(mahasiswa, start=1):
            print(f"{i}, {m['nama']} | {m['nim']} | {m['jurusan']} | {m['ipk']}")
            
def tambah_data():
    nama = input("Nama : ")
    nim = input("Nim : ")
    jurusan = input("Jurusan : ")
    
    try:
        ipk = float(input("IPK : "))
    except:
        print("\nIPK harus bilangan koma!")
        return
    
    mahasiswa.append({
        'nama': nama,
        'nim': nim,
        'jurusan': jurusan,
        'ipk': ipk
    })
    
    print("\nData Ditambahkan!")
    
def ubah_data():
    tampilkan_data()
    if not mahasiswa:
        return
    
    try:
        index = int(input("Pilih nomor: ")) - 1
        if 0 <= index < len(mahasiswa):
            m = mahasiswa[index]
            print("\nNo input jika batal")
            
            nama = input(f"Nama ({m['nama']}): ") or m['nama']
            nim = input(f"Nim ({m['nim']}): ") or m['nim']
            jurusan = input(f"Jurusan ({m['jurusan']}): ") or m['jurusan']
            
            ipk_input = input(f"IPK ({m['ipk']}): ")
            ipk = float(ipk_input) if ipk_input else m['ipk']
            
            mahasiswa[index] = {
                'nama': nama,
                'nim': nim,
                'jurusan': jurusan,
                'ipk': ipk
            }
            
            print("\nData di update!")
        else:
            print("\nIndex invalid!")
    except:
        print("\nInvalid Input!")
        
def hapus_data():
    tampilkan_data()
    if not mahasiswa:
        return
    
    try:
        index = int(input("Pilih nomor: ")) - 1
        if 0 <= index < len(mahasiswa):
            mahasiswa.pop(index)
            print("\nData dihapus!")
        else:
            print("\nInvalid Index!")
    except:
        print("\nInvalid Input!")
        
def cari_data():
    keyword = input("Masukkan Nama / Nim yang dicari: ").lower()
    ditemukan = False
    
    for m in mahasiswa:
        if keyword in m['nama'].lower() or keyword in m['nim']:
            print(f"{m['nama']} | {m['nim']} | {m['jurusan']} | {m['ipk']}")
            ditemukan = True
            
    if not ditemukan:
        print("\nData !Founded !")
        
def sorting_data():
    print("\nUrutkan Berdasarkan: ")
    print("1. Nama")
    print("2. IPK")
    pilihan = input("Pilih: ")
    
    if pilihan == "1":
        mahasiswa.sort(key=lambda x: x['nama'])
        print("\nDiurutkan berdasarkan Nama!")
    
    elif pilihan == "2":
        mahasiswa.sort(key=lambda x: x['ipk'])
        print("\nDiurutkan berdasarkan IPK!")
        
    else:
        print("\nInvalid Pilihan!")
        
while True:
    print("\n ==== Menu Data Mahasiswa ====")
    print("1. Lihat Data")
    print("2. Tambah Data")
    print("3. Ubah Data")
    print("4. Hapus Data")
    print("5. Cari Data")
    print("6. Sorting Data")
    print("7. Keluar")
    
    pilih = input("Pilih Nomor Menu : ")
    
    if pilih == "1":
        tampilkan_data()
    elif pilih == "2":
        tambah_data()
    elif pilih == "3":
        ubah_data()
    elif pilih == "4":
        hapus_data()
    elif pilih == "5":
        cari_data()
    elif pilih == "6":
        sorting_data()
    elif pilih == "7":
        print("\nKeluar...")
        break
    else:
        print("\nInvalid Menu Input!")
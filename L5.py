mahasiswa = []

while True:
    print("\n ==== Data Mahasiswa ====")
    print("1. Lihat Daftar Data Mahasiswa")
    print("2. Tambah Data Mahasiswa")
    print("3. Ubah Data Mahasiswa")
    print("4. Hapus Data Mahasiswa")
    print("5. Keluar")
    
    pilihan = input("Pilih Menu(1/2/3/4/5): ")
    
    if pilihan == "1":
        if len(mahasiswa) == 0:
            print("\nBelum Ada Data Mahasiswa!")
        else:
            for i, mhs in enumerate(mahasiswa, start = 1):
                print(f"{i}. {mhs['nama']} | {mhs['nim']} | {mhs['jurusan']} | {mhs['ipk']}")
    
    elif pilihan == "2":
        nama = input("nama : ")
        nim = input("nim : ")
        jurusan = input("jurusan : ")
        ipk = float(input("ipk : "))
        
        data = {
            "nama": nama,
            "nim": nim,
            "jurusan": jurusan,
            "ipk": ipk
        }
        
        mahasiswa.append(data)
        print("\nData Berhasil Ditambah!")
        
    elif pilihan == "3":
        if len(mahasiswa) == 0:
            print("\nData Kosong!")
        else:
            for i,mhs in enumerate(mahasiswa, start=1):
                print(f"{i}, {mhs['nama']}")
                
            index = int(input("Pilih Nomor Yang Ingin Diubah: ")) - 1
            
            if 0 <= index < len(mahasiswa):
                mahasiswa[index]['nama'] = input("Nama Baru : ")
                mahasiswa[index]['nim'] = input("Nim Baru : ")
                mahasiswa[index]['jurusan'] = input("Jurusan Baru : ")
                mahasiswa[index]['ipk'] = float(input("Perubahan IPK : "))
                print("\nData Updated!")
            else:
                print("\nIndex Invalid!")
                
    elif pilihan == "4":
        if len(mahasiswa) == 0:
            print("\nData Kosong!")
        else:
            for i, mhs in enumerate(mahasiswa, start=1):
                print(f"{i}, {mhs['nama']}")
            
            index = int(input("Pilih Nomor Yang Ingin Dihapus: ")) - 1
            
            if 0 <= index < len(mahasiswa):
                mahasiswa.pop(index)
                print("\nData Berhasil Dihapus!")
            else:
                print("\nIndex Invalid!")
                
    elif pilihan == "5":
        print("\nKeluar...")
        break
    
    else:
        print("\nPilihan Invalid!")
daftar_karyawan = []
history = []

class karyawan :
    def __init__(self,nama,jabatan,gaji) :
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji
    def info(self) :
        print(f'Nama Karyawan   : {self.nama}')
        print(f'Jabatan         : {self.jabatan}')
        print(f'gaji            : {self.gaji}\n')

def tambah_karyawan() :
    nama = input('masukkan nama : ')
    jabatan = input('masukkan jabatan : ')
    try :
        gaji = int(input('masukkan gaji : Rp.'))
        if gaji <=0 :
            print('gajinya serius segitu?\n')
            return
    except ValueError :
        print('input tidak valid!\n')
        return
    konfirmasi = input('apakah karyawan mau ditambah? (y/n) : ')
    match konfirmasi.lower() :
        case 'y' :
            karyawan1 = karyawan(nama,jabatan,gaji)
            daftar_karyawan.append(karyawan1)
            print('karyawan telah ditambah\n')
        case 'n' :
            print('karyawan tidak ditambahkan\n')
            return
        case _ :
            print('input tidak valid!\n')
            return

def lihat_karyawan() :
    if not daftar_karyawan :
        print('belum ada karyawan yang ditambahkan!\n')
        return
    else:
        for i, karyawan in enumerate(daftar_karyawan,1) :
            print(f'karyawan ke {i}')
            karyawan.info()

def cari_karyawan() :
    if not daftar_karyawan :
        print('belum ada karyawan yang ditambahkan!\n')
        return
    else:
        cari = input('masukkan nama karyawan! : ')
        for karyawan1 in daftar_karyawan :
            if cari == karyawan1.nama :
                karyawan1.info()
                break
        else :
            print('nama tidak ditemukan!\n')
            return
        
def hapus_data() :
    if not daftar_karyawan :
        print('belum ada karyawan yang ditambahkan!\n')
        return
    else:
        hapus = input('masukkan nama karyawan : ')
        for karyawan1 in daftar_karyawan :
            if hapus == karyawan1.nama :
                karyawan1.info()
                konfirmasi2 = input('apakah karyawan ini mau dihapus? (y/n) : ')
                match konfirmasi2.lower() :
                    case 'y' :
                        history.append(karyawan1)
                        daftar_karyawan.remove(karyawan1)
                        print('karyawan telah dihapus\n')
                        break
                    case 'n' :
                        print('karyawan tidak dihapus\n')
                        break
                    case _ :
                        print('input tidak valid!\n')
                        break
        else :
            print('nama karyawan tidak ditemukan!\n')
            return

def sejarah() :
    if not history :
        print('belum ada karyawan yang dihapus\n')
        return
    else :
        for i,karyawan1 in enumerate(history,1) :
            print(f'karyawan ke-{i}')
            karyawan1.info()
            
def keluar() :
    konfirmasi3 = input('apakah mau keluar? (y/n) : ')
    match konfirmasi3.lower() :
        case 'y' :
            print('baik, aplikasi akan ditutup!....')
            exit(0)
        case 'n' :
            print('')
            return
        case _ :
            print('input tidak valid!')
            return
    
def menu() :
    while True :
        print ('==========Sistem Manajemen Data Karyawan==========\n')
        print('1.tambah karyawan\n2.lihat seluruh karyawan\n3.cari karyawan berdasarkan nama\n4.hapus data karyawan\n5.history\n6.keluar\n')
        try:
            pilihan = int(input('masukkan pilihan menu 1-6 : '))
        except ValueError :
            print('input tidak valid!\n')
            continue
        match pilihan :
            case 1 :
                tambah_karyawan()
            case 2 :
                lihat_karyawan()
            case 3 :
                cari_karyawan()
            case 4 :
                hapus_data()
            case 5 :
                sejarah()
            case 6 :
                keluar()
            case _ :
                print('input tidak valid!\n')
                continue
menu()

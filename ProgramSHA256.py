import hashlib
# =========================================
# PROGRAM LOGIN & REGISTRASI SHA-256
# =========================================
data_user = {}

# Fungsi membuat hash SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Fungsi registrasi
def registrasi():
    print("\n========== REGISTRASI USER ==========")

    username = input("Masukkan Username : ")

    # Cek username
    if username in data_user:
        print("Username sudah terdaftar!")
        return

    password = input("Masukkan Password : ")

    # Hash password
    hash_pw = hash_password(password)

    # Simpan username dan hash password
    data_user[username] = hash_pw

    print("\nRegistrasi Berhasil!")
    print("Username            :", username)
    print("Hash Password SHA256:")
    print(hash_pw)

# Fungsi login
def login():
    print("\n============= LOGIN USER =============")

    username = input("Masukkan Username : ")
    password = input("Masukkan Password : ")

    # Cek username
    if username not in data_user:
        print("\nLogin Gagal!")
        print("Username tidak ditemukan.")
        return

    # Hash password input login
    hash_input = hash_password(password)

    # Verifikasi password
    if data_user[username] == hash_input:
        print("\nLogin Berhasil!")
        print(f"Selamat Datang, {username}")
    else:
        print("\nLogin Gagal!")
        print("Password Salah.")

# Program utama
while True:

    print("\n")
    print("======================================")
    print(" SISTEM LOGIN SHA-256")
    print("======================================")
    print("1. Registrasi User")
    print("2. Login User")
    print("3. Lihat Data User")
    print("4. Keluar")
    print("======================================")

    pilihan = input("Pilih Menu (1/2/3/4): ")

    # Menu Registrasi
    if pilihan == "1":
        registrasi()

    # Menu Login
    elif pilihan == "2":
        login()

    # Menampilkan data user
    elif pilihan == "3":
        print("\n========== DATA USER ==========")

        if len(data_user) == 0:
            print("Belum ada user terdaftar.")
        else:
            for username, hash_pw in data_user.items():
                print(f"Username : {username}")
                print(f"Hash     : {hash_pw}")
                print("----------------------------------")

    # Keluar program
    elif pilihan == "4":
        print("\nProgram Selesai.")
        print("Terima kasih.")
        break

    # Jika input salah
    else:
        print("\nPilihan tidak valid!")
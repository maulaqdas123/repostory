# latihan.py
class user_service:
    # Constructor: dijalankan otomatis saat objek dibuat
    def __init__(self, username, password):
        self.username = username
        self.password = password

        # Data pengguna dummy
        self.data = {
            "maula": {
                "username": "maula",
                "password": "12345",
                "role": "mahasiswa"
            },
            "aqdas": {
                "username": "aqdas",
                "password": "67890",
                "role": "dosen"
            }
        }

    # Method untuk mengecek apakah username & password cocok
    def check_password(self):
        for key in self.data:
            user = self.data[key]
            if user["username"] == self.username:
                if user["password"] == self.password:
                    return user  # jika cocok, kembalikan data user
                else:
                    return False  # jika password salah
        return False  # jika username tidak ditemukan

    # Method untuk proses login
    def login(self):
        data = self.check_password()
        if data:
            print("\nWelcome", data['username'])
            print("Logged in as:", data['role'])
        else:
            print("\nInvalid Login!\n")

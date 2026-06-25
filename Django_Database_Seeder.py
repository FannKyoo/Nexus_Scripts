"""
NEXUS ZEN PREMIUM SCRIPT
Title: Database Dummy Seeder
Description: Generates realistic fake data for backend testing and population.
"""
from faker import Faker
import json

# Gunakan locale Indonesia
fake = Faker('id_ID')

def generate_data_pengunjung(jumlah=5):
    data_list = []
    print(f"--- Men-generate {jumlah} data dummy pengunjung ---")
    
    for i in range(jumlah):
        pengguna = {
            "id": f"USR-{fake.random_int(min=1000, max=9999)}",
            "nama": fake.name(),
            "handphone": fake.phone_number(),
            "email": fake.email(),
            "alamat": fake.city()
        }
        data_list.append(pengguna)
        
        # Print ke terminal agar keren saat di-screenshot
        print(f"[{i+1}] {pengguna['nama']} | {pengguna['email']} | {pengguna['handphone']}")
        
    # Simpan ke file JSON
    with open('dummy_data.json', 'w') as f:
        json.dump(data_list, f, indent=4)
    print("\n[SUCCESS] Data berhasil diexport ke dummy_data.json")

if __name__ == "__main__":
    generate_data_pengunjung(10) # Generate 10 data
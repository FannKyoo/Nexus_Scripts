"""
NEXUS ZEN PREMIUM SCRIPT
Title: Bulk Image Compressor
Description: Batch compress images to reduce file size for web optimization.
"""
from PIL import Image
import os

def kompres_gambar(folder_asal="gambar_mentah", folder_hasil="gambar_kompres"):
    if not os.path.exists(folder_asal):
        os.makedirs(folder_asal)
        print(f"Taruh gambar kamu di folder '{folder_asal}' lalu jalankan ulang script.")
        return

    if not os.path.exists(folder_hasil):
        os.makedirs(folder_hasil)

    file_gambar = [f for f in os.listdir(folder_asal) if f.endswith(('.png', '.jpg', '.jpeg'))]
    
    if not file_gambar:
        print("Tidak ada gambar ditemukan untuk dikompres.")
        return

    for file in file_gambar:
        path_asal = os.path.join(folder_asal, file)
        path_hasil = os.path.join(folder_hasil, file)
        
        ukuran_awal = os.path.getsize(path_asal) / 1024 # Dalam KB
        
        # Buka dan kompres
        img = Image.open(path_asal)
        img.save(path_hasil, optimize=True, quality=60) # Quality 60%
        
        ukuran_akhir = os.path.getsize(path_hasil) / 1024
        
        print(f"[OK] {file} | {ukuran_awal:.1f} KB  ->  {ukuran_akhir:.1f} KB")

if __name__ == "__main__":
    print("Memulai kompresi massal...")
    kompres_gambar()
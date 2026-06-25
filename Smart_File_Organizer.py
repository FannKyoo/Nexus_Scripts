"""
NEXUS ZEN PREMIUM SCRIPT
Title: Smart File Organizer
Description: Automatically sorts files in a directory based on their extensions.
"""
import os
import shutil

# Tentukan folder yang mau dirapikan (Contoh: folder tempat script ini berada)
folder_target = "./"

# Kamus ekstensi file
kategori_file = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar", ".tar.gz"]
}

def rapikan_folder():
    for file in os.listdir(folder_target):
        if os.path.isfile(os.path.join(folder_target, file)):
            _, ekstensi = os.path.splitext(file)
            ekstensi = ekstensi.lower()
            
            for kategori, list_ekstensi in kategori_file.items():
                if ekstensi in list_ekstensi:
                    folder_kategori = os.path.join(folder_target, kategori)
                    
                    # Buat folder jika belum ada
                    if not os.path.exists(folder_kategori):
                        os.makedirs(folder_kategori)
                        
                    # Pindahkan file
                    shutil.move(os.path.join(folder_target, file), os.path.join(folder_kategori, file))
                    print(f"[SUCCESS] Memindahkan {file} ke folder {kategori}")

if __name__ == "__main__":
    print("Memulai pembersihan folder...")
    rapikan_folder()
    print("Selesai! Folder sudah rapi.")
"""
NEXUS ZEN PREMIUM SCRIPT
Title: Ultimate Audio Extractor
Description: Download and convert online videos to high-quality MP3.
"""
import yt_dlp

def download_audio(link_video):
    opsi_download = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': '%(title)s.%(ext)s', # Nama file sesuai judul video
    }

    try:
        print(f"\n[Mulai] Mengunduh audio dari: {link_video}")
        with yt_dlp.YoutubeDL(opsi_download) as ydl:
            ydl.download([link_video])
        print("\n[SUCCESS] Audio berhasil diunduh dan diconvert ke MP3!")
    except Exception as e:
        print(f"[ERROR] Gagal mengunduh: {e}")

if __name__ == "__main__":
    url = input("Masukkan Link Video: ")
    download_audio(url)
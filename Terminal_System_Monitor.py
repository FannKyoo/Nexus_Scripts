"""
NEXUS ZEN PREMIUM SCRIPT
Title: Terminal System Monitor
Description: Real-time hardware monitoring tool for CLI.
"""
import psutil
import platform
import time

def tampilkan_info():
    print("="*40)
    print("🔥 NEXUS SYSTEM MONITOR 🔥")
    print("="*40)
    print(f"OS Platform : {platform.system()} {platform.release()}")
    print(f"Processor   : {platform.processor()}")
    
    while True:
        # Mengambil data CPU dan RAM
        cpu_usage = psutil.cpu_percent(interval=1)
        ram_info = psutil.virtual_memory()
        mem_total = psutil.disk_usage('/')
        os_temp = psutil.sensors_temperatures()

        # Tampilan output
        print(f"\r[Monitoring] CPU: {cpu_usage}% | RAM Terpakai: {ram_info.percent}% | Disk: {mem_total.percent}% | Suhu CPU: {os_temp['coretemp'][0].current}°C", end="")
        time.sleep(1)

if __name__ == "__main__":
    try:
        tampilkan_info()
    except KeyboardInterrupt:
        print("\n\n[INFO] Monitoring dihentikan oleh user.")
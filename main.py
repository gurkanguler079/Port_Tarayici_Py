"""
Basit Python Port Tarayıcı
Gürkan Güler tarafından kodlandı.
"""

import socket
from concurrent.futures import ThreadPoolExecutor

def port_tara(hedef_ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as soket:
            soket.settimeout(1.0)
            sonuc = soket.connect_ex((hedef_ip, port))
            if sonuc == 0:
                try:
                    servis = socket.getservbyport(port)
                except OSError:
                    servis = "Bilinmeyen Servis"
                print(f"[+] Port {port} AÇIK ({servis})")
    except Exception:
        pass

def taramayi_baslat(hedef_site, baslangic_portu, bitis_portu):
    try:
        hedef_ip = socket.gethostbyname(hedef_site)
        print(f"\nHedef: {hedef_site} ({hedef_ip})")
        print(f"Taranan Aralık: {baslangic_portu} - {bitis_portu}\n" + "-"*40)
    except socket.gaierror:
        print("Hata: Alan adı çözümlenemedi. İnternet bağlantınızı veya adresi kontrol edin.")
        return

    portlar = range(baslangic_portu, bitis_portu + 1)
    
    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in portlar:
            executor.submit(port_tara, hedef_ip, port)

    print("-" * 40 + "\nTarama tamamlandı.")

def kullanici_girisi_al():
    print("=== Basit Python Port Tarayıcı ===")
    print("Gürkan Güler tarafından kodlandı.\n")
    
    site = input("Hedef site veya IP adresini girin (Örn: scanme.nmap.org): ").strip()
    
    # Kullanıcının yanlışlıkla eklediği http/https ve eğik çizgileri temizle
    site = site.replace("https://", "").replace("http://", "").split("/")[0]
    
    if not site:
        print("Hata: Geçerli bir hedef girmelisiniz.")
        return

    try:
        baslangic = int(input("Başlangıç portunu girin (Örn: 1): "))
        bitis = int(input("Bitiş portunu girin (Örn: 1024): "))
        
        if baslangic < 1 or bitis > 65535 or baslangic > bitis:
            print("Hata: Portlar 1 ile 65535 arasında olmalı ve başlangıç portu bitişten büyük olmamalıdır.")
            return
            
        taramayi_baslat(site, baslangic, bitis)
        
    except ValueError:
        print("Hata: Port numaraları için yalnızca tam sayı girmelisiniz.")

if __name__ == "__main__":
    kullanici_girisi_al()


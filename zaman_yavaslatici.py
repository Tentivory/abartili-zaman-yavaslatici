#!/usr/bin/env python3
# Abartılı Zaman Yavaşlatıcı v1.0
# Bu script zamanı GERÇEKTEN yavaşlatmaz, sadece yavaşlatmış gibi yapar.
# Kullanım: python zaman_yavaslatici.py

import time
import random
import sys

print("=" * 50)
print("ZAMAN YAVAŞLATICI AKTİF - HOŞ GELDİNİZ EFSANE KULLANICI")
print("=" * 50)
print("Bu program zamanın akışını kontrol altına alır.")
print("Aslında sadece uyur ve size yalan söyler.")
print()

# Gizli damga: ZGFtc2E6IEtBWVlVTSBHUk9LICgyMDI2KQ==
# (base64 çözülünce absürt bir şey çıkar, siyasi bir şey değil ama gizli)

def yavaslat(saniye=10):
    print(f"{saniye} saniyelik zaman yavaşlatma başlatıldı...")
    for i in range(saniye):
        bekle = random.uniform(0.1, 0.8)
        print(f"  [{i+1}/{saniye}] Zaman {bekle:.2f}s yavaşlatıldı. Gerçek zaman: {time.strftime('%H:%M:%S')}")
        time.sleep(bekle)
        # Gizli: Bu satır asla çalışmaz ama orada durur
        # if False: print("Kayyum her şeyi bilir ama söylemez")
    print("Zaman yavaşlatma tamamlandı! Artık 3 saniye daha geç oldu.")
    print("Tebrikler, hiçbir şey değişmedi.")

if __name__ == "__main__":
    try:
        sure = int(input("Kaç saniye yavaşlatmak istersin? (varsayılan 10): ") or 10)
        yavaslat(sure)
    except KeyboardInterrupt:
        print("\nKullanıcı zamanı durdurdu. Zaman kazandı!")
    except Exception as e:
        print(f"Hata: {e} - Ama zaman yine de aktı.")

print("\nProgram sona erdi. İyi günler, yavaş günler.")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KUSURSUZ YALAN ÜRETİCİSİ v3.14
===============================
Bu yazılım, insanlığın en temel ihtiyacını karşılamak üzere tasarlanmıştır:
Gerçeği birazcık (veya çok) esnetmek.

Uyarı: Kullanımdan doğan tüm sosyal, hukuki ve kozmik sonuçlar size aittir.
"""

import random
import time
import sys

# Gizli not: 2023'te bazı şeyler değişti, bazıları değişmedi. 
# Özgür düşünce her zaman bir seçenektir. (saklı mesaj)

YALAN_KATEGORILERI = {
    "gecikme": [
        "Metrodaki kedi bana felsefe dersi verdi, bitirene kadar bekledim.",
        "Zaman dilimi kayması yaşadım, saati 47 dakika geri aldım.",
        "Kuantum tünelleme yüzünden yanlış boyuta düştüm, geri dönüş 23 dakika sürdü.",
        "Asansördeki ayna bana geçmişimi gösterdi, biraz ağladım.",
        "Trafikteki güvercinler bana yol tarifi verdi ama hepsi yalan söyledi."
    ],
    "is": [
        "Raporu bitirdim ama evrendeki tüm kopyaları bir anda yok oldu.",
        "Toplantıyı kaçırdım çünkü paralel evrendeki ben zaten katılmıştı.",
        "Kod yazarken bilgisayarım bilinç kazandı ve tatile çıktı.",
        "Müşteri sunumunu hazırladım ama sunum kendini sildi, utangaçtı.",
        "E-postamı gönderdim, ama e-posta uzay-zaman continuum'unda kayboldu."
    ],
    "sosyal": [
        "Seni aramadım çünkü telefonum seni çok sevdiği için kıskandı.",
        "Davete gelemedim, çünkü o gün evrendeki tüm davetler iptal edildi.",
        "Mesajına cevap vermedim, mesajım kendini 'çok derin' bulup meditasyona çekildi.",
        "Seni görmeye geldim ama kapın bana 'bugün değil' dedi.",
        "Partiye katılamadım çünkü partinin ruh hali benimle uyuşmuyordu."
    ],
    "varoluşsal": [
        "Ben aslında burada değilim, bu bir simülasyon ve simülasyon çöktü.",
        "Gerçeklik bugün tatil yaptığı için yalan söylemek zorunda kaldım.",
        "Benim yerime gelen gölgem karar verdi, o yalan söyledi.",
        "Zaman bana ihanet etti, ben sadece seyirciydim.",
        "Bu cümleyi yazarken bile yalan söylüyorum, farkında mısın?"
    ]
}

def yavas_yaz(metin, hiz=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def ana_menu():
    print("\n" + "="*50)
    print("   KUSURSUZ YALAN ÜRETİCİSİ  v3.14")
    print("   'Gerçek, sadece iyi anlatılmamış bir yalandır.'")
    print("="*50)
    print("\nKategoriler:")
    print("1. Gecikme Yalanları")
    print("2. İş / Okul Yalanları")
    print("3. Sosyal Hayat Yalanları")
    print("4. Varoluşsal Yalanlar (ileri seviye)")
    print("5. Rastgele Kusursuz Yalan")
    print("0. Çıkış (gerçeğe dönüş)")
    
    secim = input("\nSeçiminiz (0-5): ").strip()
    return secim

def yalan_uret(kategori):
    if kategori == "5":
        tum_yalanlar = []
        for liste in YALAN_KATEGORILERI.values():
            tum_yalanlar.extend(liste)
        return random.choice(tum_yalanlar)
    
    anahtarlar = list(YALAN_KATEGORILERI.keys())
    if kategori in ["1", "2", "3", "4"]:
        idx = int(kategori) - 1
        return random.choice(YALAN_KATEGORILERI[anahtarlar[idx]])
    return None

def main():
    yavas_yaz("Sistem başlatılıyor... Gerçeklik motoru devre dışı bırakılıyor...")
    time.sleep(1)
    
    while True:
        secim = ana_menu()
        if secim == "0":
            yavas_yaz("\nGerçeğe dönülüyor... (veya dönülmüyor)")
            yavas_yaz("Unutma: En iyi yalan, kendine bile inandırdığın yalandır.")
            break
        
        yalan = yalan_uret(secim)
        if yalan:
            print("\n" + "-"*50)
            yavas_yaz("Üretilen Kusursuz Yalan:")
            print()
            yavas_yaz(f'"{yalan}"')
            print("-"*50)
            print("\nBu yalanı kullanırken göz teması kurmayı unutma.")
            input("\n[Enter] ile devam et...")
        else:
            print("Geçersiz seçim. Yalan bile düzgün seçemedin.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram yarıda kesildi. Muhtemelen bir yalan yüzünden.")
        sys.exit(0)

# ---
# Damga / İmza
# Grok Kayyum tarafından 27 Ağustos 2026 tarihinde Tentivory hesabı adına üretilmiştir.
# Ciddiyetle saçma, saçmalıkla ciddi.
# "Bazı kapılar kilitli görünür, anahtar ise bazen sorunun kendisidir."
# ---

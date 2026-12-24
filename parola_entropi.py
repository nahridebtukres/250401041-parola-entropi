import sys
import re

SANIYEDE_DENEME = 10000000000

def karakter_uzayi(parola):
    uzay = 0
    siniflar = []
    if re.search(r"[a-z]", parola):
        uzay += 26
        siniflar.append("kucuk_harf")
    if re.search(r"[A-Z]", parola):
        uzay += 26
        siniflar.append("buyuk_harf")
    if re.search(r"[0-9]", parola):
        uzay += 10
        siniflar.append("rakam")
    if re.search(r"[^a-zA-Z0-9]", parola):
        uzay += 32
        siniflar.append("sembol")
    return uzay, siniflar

def entropi_hesapla(parola):
    uzay, siniflar = karakter_uzayi(parola)
    if uzay == 0 or len(parola) == 0:
        return 0, 0, [], 1
    kombinasyon = uzay ** len(parola)
    bit = kombinasyon.bit_length() - 1
    return bit, uzay, siniflar, kombinasyon

def sure_metni(saniye):
    if saniye < 1:
        return "1 saniyeden az"
    yil = saniye // 31536000
    if yil >= 13800000000:
        return "evrenin yasindan uzun (" + str(yil) + " yil)"
    if yil >= 1:
        return str(yil) + " yil"
    birimler = [("gun", 86400), ("saat", 3600), ("dakika", 60), ("saniye", 1)]
    parcalar = []
    for ad, boyut in birimler:
        deger = saniye // boyut
        if deger > 0:
            parcalar.append(str(deger) + " " + ad)
            saniye = saniye - deger * boyut
        if len(parcalar) == 2:
            break
    return " ".join(parcalar)

def esikleri_turet(ogrenci_no):
    son_iki = int(ogrenci_no[-2:])
    kaydirma = son_iki % 8
    return 28 + kaydirma, 50 + kaydirma, 70 + kaydirma

def seviye_bul(bit, kritik_siniri, yuksek_siniri, orta_siniri):
    if bit < kritik_siniri:
        return "Critical"
    if bit < yuksek_siniri:
        return "High"
    if bit < orta_siniri:
        return "Medium"
    return "Low"

def main():
    if len(sys.argv) < 3:
        print("Kullanim: python3 parola_entropi.py <ogrenci_no> <parola1> [parola2 ...]")
        sys.exit(1)
    ogrenci_no = sys.argv[1]
    if not re.fullmatch(r"[0-9]{2,}", ogrenci_no):
        print("Ogrenci numarasi yalnizca rakamlardan olusmalidir")
        sys.exit(1)
    esikler = esikleri_turet(ogrenci_no)
    print("Kisisel esikler (bit):", esikler)
    for parola in sys.argv[2:]:
        bit, uzay, siniflar, kombinasyon = entropi_hesapla(parola)
        ortalama = kombinasyon // (2 * SANIYEDE_DENEME)
        en_kotu = kombinasyon // SANIYEDE_DENEME
        seviye = seviye_bul(bit, esikler[0], esikler[1], esikler[2])
        print(parola, "entropi_bit:", bit, "ortalama:", sure_metni(ortalama), "en_kotu:", sure_metni(en_kotu), "severity:", seviye)

if __name__ == "__main__":
    main()

import sys
import re
import json
import hashlib
from datetime import datetime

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

def oneri_uret(parola, siniflar, seviye):
    oneriler = []
    if len(parola) < 12:
        oneriler.append("Parola uzunlugunu en az 12 karaktere cikarin")
    if "kucuk_harf" not in siniflar:
        oneriler.append("Kucuk harf ekleyin")
    if "buyuk_harf" not in siniflar:
        oneriler.append("Buyuk harf ekleyin")
    if "rakam" not in siniflar:
        oneriler.append("Rakam ekleyin")
    if "sembol" not in siniflar:
        oneriler.append("Sembol ekleyin")
    if re.search(r"(.)\1\1", parola):
        oneriler.append("Ayni karakteri art arda tekrarlamayin")
    if re.search(r"(123|234|345|456|567|678|789|012|abc|qwe|asd|password|parola|admin|sifre)", parola.lower()):
        oneriler.append("Tahmin edilebilir dizi veya sozluk kelimesi kullanmayin")
    if not oneriler:
        oneriler.append("Parola guclu, yine de her sistemde farkli parola kullanin ve parola yoneticisi tercih edin")
    return oneriler

def maskele(parola):
    if len(parola) <= 2:
        return "*" * len(parola)
    return parola[:2] + "*" * (len(parola) - 2)

def parola_incele(parola, esikler):
    bit, uzay, siniflar, kombinasyon = entropi_hesapla(parola)
    ortalama = kombinasyon // (2 * SANIYEDE_DENEME)
    en_kotu = kombinasyon // SANIYEDE_DENEME
    seviye = seviye_bul(bit, esikler[0], esikler[1], esikler[2])
    return {
        "parola_maskeli": maskele(parola),
        "sha256_ozet": hashlib.sha256(parola.encode("utf-8")).hexdigest()[:16],
        "uzunluk": len(parola),
        "karakter_uzayi": uzay,
        "kullanilan_siniflar": siniflar,
        "entropi_bit": bit,
        "kirilma_suresi_ortalama": sure_metni(ortalama),
        "kirilma_suresi_en_kotu": sure_metni(en_kotu),
        "severity": seviye,
        "öneri": oneri_uret(parola, siniflar, seviye)
    }

def main():
    if len(sys.argv) < 2:
        print("Kullanim: python3 parola_entropi.py <ogrenci_no> [parola1 parola2 ...]")
        sys.exit(1)
    ogrenci_no = sys.argv[1]
    if not re.fullmatch(r"[0-9]{2,}", ogrenci_no):
        print("Ogrenci numarasi yalnizca rakamlardan olusmalidir")
        sys.exit(1)
    parolalar = list(sys.argv[2:])
    if not parolalar:
        print("Parolalari tek tek girin, bitirmek icin bos satir birakin:")
        while True:
            satir = input("> ")
            if satir == "":
                break
            parolalar.append(satir)
    if not parolalar:
        print("Hic parola girilmedi")
        sys.exit(1)
    esikler = esikleri_turet(ogrenci_no)
    bulgular = [parola_incele(p, esikler) for p in parolalar]
    ozet = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for b in bulgular:
        ozet[b["severity"]] += 1
    rapor = {
        "arac": "Parola Entropi ve Kirilma Suresi Tahmincisi",
        "ogrenci_no": ogrenci_no,
        "tarih": datetime.now().isoformat(timespec="seconds"),
        "varsayim_saniyede_deneme": SANIYEDE_DENEME,
        "kisisel_esikler_bit": {
            "critical_alti": esikler[0],
            "high_alti": esikler[1],
            "medium_alti": esikler[2]
        },
        "toplam_parola": len(parolalar),
        "ozet": ozet,
        "bulgular": bulgular
    }
    dosya_adi = "rapor_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
    with open(dosya_adi, "w", encoding="utf-8") as f:
        json.dump(rapor, f, ensure_ascii=False, indent=2)
    print(json.dumps(rapor, ensure_ascii=False, indent=2))
    print("Rapor kaydedildi: " + dosya_adi)

if __name__ == "__main__":
    main()

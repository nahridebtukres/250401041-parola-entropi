import sys
import re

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

def main():
    if len(sys.argv) < 2:
        print("Kullanim: python3 parola_entropi.py <parola1> [parola2 ...]")
        sys.exit(1)
    for parola in sys.argv[1:]:
        bit, uzay, siniflar, kombinasyon = entropi_hesapla(parola)
        print(parola, "uzay:", uzay, "siniflar:", siniflar, "entropi_bit:", bit)

if __name__ == "__main__":
    main()

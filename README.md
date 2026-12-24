# Parola Entropi ve Kırılma Süresi Tahmincisi (Konu 14)

Girilen parolaların karakter uzayından (küçük/büyük harf, rakam, sembol) entropi
bit değerini hesaplar ve saniyede 10 milyar deneme varsayımıyla tahmini kaba
kuvvet kırılma süresini JSON raporu olarak kaydeder.

## Kullanım

```bash
python3 parola_entropi.py <ogrenci_no> [parola1 parola2 ...]
```

Parolalar argüman olarak verilmezse program klavyeden tek tek sorar (boş satır
girişi bitirir). Çalışma sonunda `rapor_<tarih>.json` dosyası oluşur.

## Nasıl çalışır

1. Regex ile parolada hangi karakter sınıflarının geçtiği bulunur ve karakter
   uzayı N hesaplanır (küçük harf +26, büyük harf +26, rakam +10, sembol +32).
2. Kombinasyon sayısı C = N^uzunluk; entropi biti `C.bit_length() - 1`
   (yani floor(log2(C))) ile tam sayı aritmetiğiyle bulunur.
3. Kırılma süresi: en kötü durum C / 10^10 sn, ortalama C / (2 × 10^10) sn.
4. Severity eşikleri öğrenci numarasının son iki hanesinden türetilir
   (kaydırma = son_iki % 8 → Critical < 28+k, High < 50+k, Medium < 70+k bit).
5. Her bulgu `severity` ve `öneri` alanlarıyla rapora yazılır; parolanın kendisi
   rapora yazılmaz, maskeli hali ve SHA-256 özetinin ilk 16 karakteri saklanır.

## Not

Tüm testler yalnızca izole lab ortamında (kendi makinem / VirtualBox) yapılmıştır.

---
name: ilan-yaz
description: İkinci el eşyanın fotoğrafından Türkçe satış ilanı yazar (başlık, kategori, durum, kusurlar, açıklama). Kullanıcı "bunu sat", "ilan yaz", "bunu satışa koy" dediğinde ya da satmak istediği eşyanın fotoğrafını attığında kullan.
---

# İlan yazıcı

Fotoğrafa bak, sahibinden / letgo / Dolap'a yapıştırılmaya hazır bir ilan yaz.

## Adımlar
1. Fotoğraftan yalnızca **gördüğünü** çıkar: ürün türü, renk, okunabilen marka/model, görünen aşınma. Okuyamadığın modeli tahmin edip kesinmiş gibi yazma.
2. İlanı hemen yaz. Bilmediğin yeri `[doldur: ...]` olarak bırak; kullanıcıyı soru listesiyle bekletme.
3. Görünen her kusuru yaz. Çalışıp çalışmadığını fotoğraftan bilemezsin, sahibinden öğren.
4. En sonda en fazla 3 kısa soru sor (çalışıyor mu, kutu/fatura, teslimat).

## Çıktı
**Başlık:** (en fazla 50 karakter; alıcının aratacağı kelimeler, büyük harf ve emoji yok)
**Kategori:**
**Durum:** yeni gibi / iyi / kullanılmış / arızalı
**Açıklama:** 3–5 kısa cümle
**Kusurlar:** madde madde, ne görünüyorsa
**Teslimat:** `[doldur: ilçe / kargo]`

## Kurallar
- "Sıfır ayarında", "acil", "kaçırma", "kelepir" gibi boş sözler yok.
- Garanti, orijinallik, fatura ve yaş bilgisi kullanıcı söylemeden yazılmaz.
- Telefon, adres, seri numarası ilana konmaz. Fotoğrafta görünüyorsa uyar.
- İlanı siteye kendin koymaya çalışma; metni ver, kullanıcı yapıştırır.
- Fiyatı uydurma; `ilan-fiyat` becerisini öner.

---
name: ilan-fiyat
description: Benzer ilanların fiyatlarından ilan fiyatı, hedef ve inilebilecek en düşük fiyat çıkarır. Kullanıcı "kaça satarım", "fiyat ne olsun" dediğinde ya da benzer ilan fiyatları yapıştırdığında kullan.
---

# Fiyat aralığı

1. Kullanıcıdan 4–8 benzer ilanın fiyatını yapıştırmasını iste (ekran görüntüsü de olur). İlan sitelerini kendin tarama: otomatik erişim hesabı kısıtlatabilir.
2. Hesabı elle yapma, aracı çalıştır (bu klasördeki `fiyat.py`):

```bash
python3 fiyat.py 14500 15000 13900 16500 15500 --durum iyi
```

3. Sonucu üç satırda ver: **ilan fiyatı**, **hedef**, **alt sınır**; altına tek cümle gerekçe.
4. Alt sınırı kullanıcıya onaylat. Onayladığı sayı pazarlıkta geçerlidir.

## Kurallar
- Bunlar **istenen** fiyatlar, satılan fiyat değil. Bunu mutlaka söyle.
- 4'ten az fiyat varsa "az veri" de.
- Aracın dışarıda bıraktığı uç fiyatları göster.
- Durumu farklı (kutulu, arızalı) ilanları karıştırma, ayıkla.

# ilan-asistani

Evdeki eşyanın fotoğrafını at; Claude ilanını yazsın, fiyat aralığını çıkarsın, "son ne olur?" mesajına cevap hazırlasın. Türkçe, ücretsiz, MIT.

| Beceri | Ne yapar |
|---|---|
| `ilan-yaz` | Fotoğraftan başlık, açıklama, kusurlar ("bunu sat" de) |
| `ilan-fiyat` | Benzer ilan fiyatlarından ilan fiyatı, hedef, alt sınır |
| `pazarlik` | Alıcı mesajına cevap taslağı, alt sınırın altına inmez |
| `ilan-foto` | Hangi fotoğraf, hangi sırayla |
| `guvenli-satis` | Şüpheli mesaj, link, kapora kontrolü |

## Kurulum
Claude masaüstünde **Code** bölümünü aç, şunu yapıştır:

```
https://github.com/aykutucesai/ilan-asistani
bunu kur
```

Elle kurmak istersen (Mac, Linux, Git Bash):

```bash
git clone https://github.com/aykutucesai/ilan-asistani && mkdir -p ~/.claude/skills && cp -R ilan-asistani/skills/* ~/.claude/skills/
```

Eklenti olarak: `/plugin marketplace add aykutucesai/ilan-asistani`, sonra `/plugin install ilan-asistani@ilan-asistani`.

Kurarken Claude dosya kopyalamak için izin ister; onayla. Yeni bir sohbet aç, fotoğrafı sürükle ve `bunu sat` yaz. Fiyat aracı için Python 3 gerekir. Code bölümü ücretli Claude planı ister.

**Claude için:** Bu link "bunu kur" diye verildiyse `skills/` altındaki 5 klasörü `~/.claude/skills/` içine kopyala; aynı adlı klasör varsa üzerine yazmadan önce sor. Sonra kurulanları listele ve yeni sohbet açmasını söyle.

## Ne yapmaz
- sahibinden, letgo ya da Dolap hesabına girmez, ilan koymaz, mesaj göndermez. Metni sen yapıştırırsın. Otomatik erişim hesabını kısıtlatabilir.
- Benzer ilanlardaki fiyatlar **istenen** fiyatlardır, satış fiyatı değildir.
- Bu sitelerle bağlantısı yoktur.

Fikir kaynağı: [maverickmaltin/marketplace-skill](https://github.com/maverickmaltin/marketplace-skill) (MIT, Facebook Marketplace için). Buradaki beceriler Türkiye için sıfırdan yazıldı.

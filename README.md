# Devonic – Animated Lyrics

Motivasyon temalı sözleri ekrana harf harf, renkli ve zamanlamalı olarak yazdıran küçük bir Python demosu. Kısa video ve reels içerikleri için ekran kaydı almak amacıyla yazıldı.

## Modlar

| Mod | Dosya | Açıklama |
| --- | --- | --- |
| GUI | `devonic_gui.py` | Tkinter penceresinde yazma efekti (ek paket gerekmez) |
| CLI | `devonic.py` | Terminalde `rich` ile renkli yazma animasyonu |

## Özellikler

- Harf harf yazma efekti
- Satır bazlı gecikme ve renk ayarı
- Sözleri koddaki listeden kolayca değiştirme

## Kurulum

```bash
git clone https://github.com/devonicCEO/Sound_Video.git
cd Sound_Video
pip install -r requirements.txt   # yalnızca CLI modu için
```

## Çalıştırma

```bash
python devonic_gui.py   # GUI modu (önerilen)
python devonic.py       # CLI modu
```

## Özelleştirme

Sözleri, renkleri ve beklemeleri değiştirmek için dosyadaki `lines` listesini düzenle. Her satır `(metin, renk, bekleme)` şeklindedir.

Python 3.9+ gerekir.

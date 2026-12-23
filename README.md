# fsmwatermakers.com

FSM Watermakers'ın resmi sitesi. Saf statik HTML, harici bağımlılık yok.

**Copyright (c) 2026 Mehmet KURU Dev. Tüm hakları saklıdır.** Kod ve tema izinsiz kopyalanamaz ve kullanılamaz. Ayrıntı: [LICENSE](LICENSE)

- `build.py`: Tüm sayfaları, sitemap, robots.txt, llms.txt ve şema verilerini `public/` içine üretir (`python3 build.py`).
- `public/`: Yayınlanan site. Görseller `public/img/` içinde durur.

## Cloudflare Pages ayarı

- Framework: None
- Build command: boş (`public/` hazır gelir)
- Build output directory: `public`

## İçerik güncelleme

Ürün, bölge, SSS ve rehber metinleri `build.py` içindeki listelerde durur. Metni değiştirip `python3 build.py` çalıştırın. `/img` ve `/fonts` bir yıl önbellekte kalır; değişen dosyaya yeni ad verin.

## Yayın

Cloudflare Pages, `site-v1` branch'ine gelen her gönderimi otomatik yayınlar.

## Eski tasarımlar

Versiyon 1, 2 ve 3 birlikte `62a5923` numaralı gönderimde (commit) durur: `git checkout 62a5923`.

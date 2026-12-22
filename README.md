# fsmwatermakers.com

FSM Watermakers'ın resmi sitesi. Saf statik HTML, harici bağımlılık yok.

- `build.py`: Tüm sayfaları, sitemap, robots.txt, llms.txt ve şema verilerini `public/` içine üretir (`python3 build.py`).
- `versiyon2.py`: İkinci tasarım (koyu). `/versiyon2/` altında yayınlanır, arama motorlarına kapalıdır (noindex). `build.py` bunu da çalıştırır.
- `public/`: Yayınlanan site. Görseller `public/img/` içinde WebP olarak durur.

## Cloudflare Pages ayarı

- Framework: None
- Build command: `python3 build.py` (veya boş bırakın, `public/` zaten hazır)
- Build output directory: `public`

## İçerik güncelleme

Ürün, bölge, SSS ve rehber metinleri `build.py` en üstündeki listelerde durur; `versiyon2.py` kendi kopyasını taşır, iki dosyayı birlikte güncelleyin. Metni değiştirip `python3 build.py` çalıştırın.

## Yayın

Cloudflare Pages, `site-v1` branch'ine gelen her gönderimi otomatik yayınlar.

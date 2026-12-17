#!/usr/bin/env python3
"""Static site generator for fsmwatermakers.com.

Run `python3 build.py` to regenerate everything in public/ except public/img.
No dependencies beyond the Python standard library. Cloudflare Pages serves
public/ as-is (build command: none or `python3 build.py`, output: public).
"""

import json
import os
from datetime import date
from html import escape

SITE = "https://fsmwatermakers.com"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
TODAY = date.today().isoformat()

BIZ = {
    "name": "FSM Watermakers",
    "phone": "+905415014237",
    "phone_display": "+90 541 501 42 37",
    "whatsapp": "905415014237",
    "email": "info@fsmwatermakers.com",
    "street": "Natoyolu Cad. No: 236A",
    "district": "Ümraniye",
    "city": "İstanbul",
    "country": "TR",
}

CSS = """
:root{--navy:#0b2a5b;--blue:#1565c0;--sky:#e8f1fb;--sea:#0e7c86;--ink:#1b2430;--mute:#5b6675;--line:#dfe6ee;--bg:#fff;--r:14px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
img{max-width:100%;height:auto;display:block}a{color:var(--blue)}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px}.skip:focus{left:10px;top:10px;background:#fff;padding:8px;z-index:9}
header{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:5}
.hd{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}
.hd img{width:170px;height:auto}
nav ul{display:flex;flex-wrap:wrap;gap:4px 18px;list-style:none;margin:0;padding:0}
nav a{color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}nav a:hover{color:var(--blue)}
.btn{display:inline-block;background:var(--blue);color:#fff;font-weight:700;padding:12px 20px;border-radius:999px;text-decoration:none;border:0;cursor:pointer;font-size:16px}
.btn:hover{background:var(--navy)}.btn.alt{background:#fff;color:var(--navy);border:2px solid var(--navy)}
.btn.wa{background:#0b6b38}
.hero{background:linear-gradient(180deg,var(--sky),#fff);padding:48px 0 32px}
.hero .g{display:grid;grid-template-columns:1.1fr 1fr;gap:32px;align-items:center}
h1{font-size:clamp(30px,4.4vw,46px);line-height:1.15;color:var(--navy);margin:0 0 14px}
h2{font-size:clamp(24px,3vw,32px);color:var(--navy);line-height:1.25;margin:0 0 12px}
h3{font-size:20px;color:var(--navy);margin:0 0 8px}
.lead{font-size:19px;color:var(--mute)}
.slogan{font-style:italic;color:var(--sea);border-left:4px solid var(--sea);padding-left:14px;margin:18px 0}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:18px}
section{padding:44px 0}section.tint{background:var(--sky)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:20px}
.card{border:1px solid var(--line);border-radius:var(--r);padding:20px;background:#fff}
.card img{border-radius:10px;margin-bottom:12px;background:#f6f8fb}
.card a.more{font-weight:700;text-decoration:none}
.pill{display:inline-block;background:var(--sky);color:var(--navy);border-radius:999px;padding:2px 10px;font-size:14px;font-weight:700}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:start}
table{width:100%;border-collapse:collapse;font-size:16px}th,td{text-align:left;padding:10px;border-bottom:1px solid var(--line)}th{color:var(--navy)}
.tbl{overflow-x:auto}
ul.ticks{padding-left:0;list-style:none}ul.ticks li{padding-left:28px;position:relative;margin:6px 0}
ul.ticks li:before{content:"";position:absolute;left:4px;top:10px;width:12px;height:7px;border-left:3px solid var(--sea);border-bottom:3px solid var(--sea);transform:rotate(-45deg)}
.bc{font-size:14px;color:var(--mute);padding:14px 0 0}.bc a{color:var(--mute)}
details{border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:10px 0;background:#fff}
summary{font-weight:700;cursor:pointer;color:var(--navy)}
form{display:grid;gap:14px}label{font-weight:600;display:grid;gap:6px}
input,select,textarea{font:inherit;padding:11px 12px;border:1px solid #b8c4d2;border-radius:10px;width:100%}
textarea{min-height:110px}
.note{font-size:15px;color:var(--mute)}
footer{background:var(--navy);color:#dbe6f5;padding:36px 0;font-size:15px}footer a{color:#fff}
footer .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px}
.fab{position:fixed;right:16px;bottom:16px;z-index:9;border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.2)}
@media(max-width:820px){.hero .g,.grid2{grid-template-columns:1fr}nav ul{gap:4px 12px}nav a{font-size:14px}.hd{flex-wrap:wrap;padding-top:8px;padding-bottom:8px}header{position:static}}
"""

NAV = [
    ("/urunler/", "Ürünler"),
    ("/hangi-su-yapici/", "Model seçimi"),
    ("/servis-bakim/", "Servis"),
    ("/bolgeler/", "Bölgeler"),
    ("/rehber/", "Rehber"),
    ("/bayi-ol/", "Bayi ol"),
    ("/iletisim/", "İletişim"),
]

COMMON_FEATURES = [
    "Yüksek basınç pompası: Annovi Reverberi (İtalya)",
    "Deniz suyu besleme pompası: Tellarini (İtalya)",
    "Membran: FilmTec (ABD), %99'un üzerinde tuz giderimi",
    "Titreşim takozları hem kasada hem pompaların altında",
    "Her durdurmada otomatik ters yıkama, sistemde tuzlu su kalmaz",
    "Çıkışta pH filtresi; büyük modellerde UV dezenfeksiyon",
    "AISI 316 paslanmaz yüksek basınç hatları ve sensörler",
    "Gewiss (İtalya) kontrol paneli, kablolu uzaktan kumanda",
    "Mekanik aksamda 3 yıl garanti",
]

PRODUCTS = [
    {
        "slug": "nemo",
        "name": "FSM Nemo",
        "img": "nemo",
        "cap": "100 L/saat",
        "power": "230 V, 1,1 kW",
        "fit": "Yelkenliler ve 30-45 ft motorlu tekneler",
        "short": "Kompakt, sessiz ve küçük teknelere sığan su yapıcı.",
        "body": "Nemo, saatte 100 litre içme suyu üreten kompakt FSM modelidir. Dar makine dairelerine sığar, jeneratör veya kara elektriğiyle çalışır. İki kişilik bir mürettebatın günlük ihtiyacını bir saatten kısa sürede karşılar.",
    },
    {
        "slug": "shark",
        "name": "FSM Shark",
        "img": "shark",
        "cap": "150 L/saat",
        "power": "230 V, 1,9 kW",
        "fit": "40-55 ft yatlar ve guletler",
        "short": "En çok tercih edilen model; ultra sessiz sürümü de var.",
        "body": "Shark, saatte 150 litre üretimiyle aile tekneleri için en dengeli seçimdir. Ultra sessiz sürümünde pompa ve kasa ayrı titreşim takozlarına oturur; gece demirdeyken bile kabinde duyulmaz. Tek tuşla çalışır, durduğunda kendini tatlı suyla yıkar.",
    },
    {
        "slug": "octopus",
        "name": "FSM Octopus",
        "img": "octopus",
        "cap": "100-140 L/saat",
        "power": "230 V",
        "fit": "Ayrık montaj gereken tekneler",
        "short": "Modüler yapı: pompa, membran ve panel ayrı yerlere kurulur.",
        "body": "Octopus, parçaları teknenin boş alanlarına dağıtılarak kurulan modüler bir su yapıcıdır. Membran grubu, pompa ve kontrol paneli ayrı yerleştirilebilir; bu sayede yeri dar teknelerde bile montaj mümkündür.",
    },
    {
        "slug": "whale",
        "name": "FSM Whale",
        "img": "whale",
        "cap": "180-500 L/saat",
        "power": "230 V",
        "fit": "55 ft üzeri yatlar, guletler, ticari tekneler",
        "short": "Yüksek kapasite, uzun membran gövdeli güçlü seri.",
        "body": "Whale serisi kalabalık misafir ağırlayan guletler ve büyük yatlar için tasarlandı. Uzun membran gövdeleri ile saatte 180 litreden 500 litreye kadar üretim yapar; duş, mutfak ve çamaşır ihtiyacını rahatlıkla karşılar.",
    },
    {
        "slug": "poseidon",
        "name": "FSM Poseidon",
        "img": "poseidon",
        "cap": "Tek veya çift uzun membran",
        "power": "230 V / 380 V",
        "fit": "Büyük yatlar, gemiler ve kıyı tesisleri",
        "short": "Tek ve çift membran seçenekli, profesyonel kullanım serisi.",
        "body": "Poseidon, tek veya çift uzun membranla kurulan profesyonel seridir. Kapasite teknenin ihtiyacına göre belirlenir; yüksek kapasiteli modellerde 380 V besleme ve UV dezenfeksiyon kullanılır.",
    },
]

CAPACITY_TABLE = [
    ("FSM 50 / 60 DC", "50-60 L/saat", "12 V DC", "Jeneratörsüz yelkenliler"),
    ("FSM 70-100 Mini", "70-100 L/saat", "230 V, 1,1 kW", "30-45 ft tekneler"),
    ("FSM 150", "150 L/saat", "230 V, 1,9 kW", "40-55 ft yatlar"),
    ("FSM 180", "180 L/saat", "230 V, 3 kW", "45-60 ft yatlar"),
    ("FSM 240", "240 L/saat", "230 V, 3 kW", "Guletler, büyük yatlar"),
    ("FSM 350", "350 L/saat", "230 V, 3,6 kW", "60 ft üzeri, ticari"),
    ("FSM 500", "500 L/saat", "230 V, 4,5 kW", "Guletler, ticari tekneler"),
    ("FSM 750", "750 L/saat", "380 V, 7,5 kW", "Mega yatlar, gemiler"),
    ("FSM 1000", "1.000 L/saat", "380 V, 7,5 kW", "Gemiler"),
    ("FSM 1500", "1.500 L/saat", "380 V, 9 kW", "Gemiler, tesisler"),
    ("Kara tesisi", "2-5 ton/gün", "110-440 V", "Adalar, oteller, kıyı tesisleri"),
]

REGIONS = [
    {
        "slug": "bodrum",
        "name": "Bodrum",
        "marinas": "Yalıkavak, Turgutreis D-Marin, Milta Bodrum, Gümbet ve Torba",
        "text": "Bodrum, FSM'nin en çok cihaz kurduğu bölgedir. Yalıkavak'tan Turgutreis'e kadar yatlara ve guletlere 180, 200, 240 ve 250 L/saat modellerimizi kurduk. Kaptanlarımızın en sık istediği şey, gece demirdeyken su yapıcının duyulmaması.",
    },
    {
        "slug": "marmaris",
        "name": "Marmaris",
        "marinas": "Netsel, Marmaris Yat Marin, Albatros, Aksaz ve Selimiye-Bozburun koyları",
        "text": "Marmaris ve Aksaz çevresinde 350 L/saat sınıfına kadar sistemler kurduk. Bozburun ve Selimiye koylarında haftalarca demirde kalan tekneler için sessiz ve az bakım isteyen modeller öneriyoruz.",
    },
    {
        "slug": "gocek-fethiye",
        "name": "Göcek ve Fethiye",
        "marinas": "D-Marin Göcek, Skopea, Club Marina, Ece Saray ve Fethiye limanı",
        "text": "Göcek koyları Türkiye'nin en kalabalık demirleme alanlarından biri. Burada gulet ve yat sahipleri için kompakt Shark ve yüksek kapasiteli Whale modellerimizle hizmet veriyoruz.",
    },
    {
        "slug": "kibris",
        "name": "Kıbrıs",
        "marinas": "Girne, Karpaz Gate, Lefkoşa çevresi; Limasol ve Larnaka",
        "text": "Kıbrıs'taki tekneler için cihaz gönderimi, kurulum ve servis planlaması yapıyoruz. Adada sürekli kalan tekneler için bakım takvimi ve yedek membran paketleri hazırlıyoruz.",
    },
    {
        "slug": "istanbul-marmara",
        "name": "İstanbul ve Marmara",
        "marinas": "Tuzla, Ataköy, Kalamış, Fenerbahçe, Pendik ve Marmara adaları",
        "text": "Merkezimiz İstanbul Ümraniye'de. Tuzla'daki tersaneler ve İstanbul marinalarındaki teknelere atölyemizden doğrudan kurulum ve servis veriyoruz.",
    },
    {
        "slug": "ege-akdeniz",
        "name": "Ege ve Akdeniz",
        "marinas": "Çeşme, Kuşadası, Didim, Kaş, Kemer, Antalya ve Mersin",
        "text": "Çeşme'den Mersin'e kadar tüm Ege ve Akdeniz kıyısında kurulum ve servis yapıyoruz. Bölgeniz listede yoksa bize yazın; en yakın servis noktamızı yönlendirelim.",
    },
    {
        "slug": "karadeniz",
        "name": "Karadeniz",
        "marinas": "Samsun, Trabzon, Sinop, Rize ve Karadeniz'in tüm kıyıları",
        "text": "Karadeniz'deki balıkçı tekneleri, yatlar ve ticari tekneler için su yapıcı tedarik ediyoruz. Karadeniz'in düşük tuzluluğu membran ömrünü uzatır; kapasite hesabını buna göre yapıyoruz.",
    },
]

REFERENCES = [
    "Barış Kaptan, Bodrum",
    "Hakkı Kaptan, Bodrum",
    "Cengiz Bey, Bodrum",
    "Murat Bey, Bodrum",
    "Aksaz, Marmaris",
    "Altan Bey, Tuzla",
    "Lagoon katamaran",
    "Ümit Kaptan",
    "Selçuk Kaptan",
    "Muhammet Kaptan",
    "Mesut Kaptan",
]
PARTNERS = ["Mert Mobil Marin", "CSY Marine", "Craft Marine"]

FAQ = [
    (
        "Su yapıcı nedir, nasıl çalışır?",
        "Su yapıcı (watermaker), deniz suyunu ters ozmoz yöntemiyle içme suyuna çeviren cihazdır. Pompa deniz suyunu yaklaşık 55-60 bar basınçla membrandan geçirir; membran tuzu ve mikroorganizmaları tutar, temiz su tankınıza gider.",
    ),
    (
        "Teknem için kaç litre/saat kapasite gerekir?",
        "Kişi başına günde 30-50 litre su hesaplanır. Dört kişilik bir tekne günde yaklaşık 200 litre kullanır; 100 L/saat bir cihaz bu ihtiyacı iki saatte karşılar. Model seçimi sayfamızdaki tabloya bakabilir ya da bize tekne boyunuzu yazabilirsiniz.",
    ),
    (
        "FSM su yapıcılar ne kadar sessiz?",
        "Pompalar ve kasa ayrı titreşim takozlarına oturur, yüksek basınç hatları paslanmaz çeliktir. Ultra sessiz Shark sürümü gece demirdeyken kabinde rahatsız etmeyecek şekilde tasarlandı.",
    ),
    (
        "Fiyatlar ne kadar?",
        "Fiyat; kapasiteye, elektrik tipine ve montaj koşullarına göre değişir. Teknenizin bilgilerini teklif formuna yazın, aynı gün içinde size özel teklif gönderelim.",
    ),
    (
        "Garanti ve servis nasıl?",
        "Cihazlarımız mekanik aksamda 3 yıl garantilidir (12 V DC modellerde 2 yıl). Kurulum, kışlama, membran değişimi ve periyodik bakım hizmeti veriyoruz.",
    ),
    (
        "Başka marka su yapıcılara servis veriyor musunuz?",
        "Evet. Idromar, Tecnicomar, AES, Voyager ve diğer markaların bakım, onarım ve membran değişimini yapıyoruz.",
    ),
    (
        "12 V su yapıcı mı, 230 V mu almalıyım?",
        "Jeneratörü olmayan yelkenliler için 12 V DC modeller uygundur. Jeneratörü olan teknelerde 230 V modeller daha yüksek kapasiteyi daha düşük maliyetle verir.",
    ),
    (
        "Membran ne zaman değiştirilir?",
        "Düzenli kullanılan ve kışın doğru korunan bir membran genellikle 3-5 yıl dayanır. Üretim düşer veya çıkan suyun tuzluluğu artarsa değişim zamanı gelmiştir.",
    ),
]

GUIDES = [
    {
        "slug": "su-yapici-nedir",
        "title": "Su yapıcı (watermaker) nedir, nasıl çalışır?",
        "desc": "Teknelerde deniz suyunu içme suyuna çeviren su yapıcının çalışma prensibi, parçaları ve doğru kullanımı.",
        "html": """<p>Su yapıcı, deniz suyunu <strong>ters ozmoz</strong> yöntemiyle tatlı suya çeviren cihazdır. Denizcilerin dilinde <em>watermaker</em> olarak da geçer.</p>
<h2>Adım adım çalışma prensibi</h2>
<ol><li><strong>Emiş ve ön filtre:</strong> Deniz suyu pompası suyu teknenin altından çeker; 20 ve 5 mikronluk filtreler kumu ve partikülleri tutar.</li>
<li><strong>Yüksek basınç:</strong> İtalyan Annovi Reverberi pompası suyu 55-60 bar basınca çıkarır.</li>
<li><strong>Membran:</strong> Basınçlı su, FilmTec membrandan geçer. Tuzun %99'undan fazlası ve mikroorganizmalar membranda kalır, tuzlu su denize geri döner.</li>
<li><strong>Son işlem:</strong> Çıkan su pH filtresinden geçer; büyük modellerde UV lambayla dezenfekte edilir ve tankınıza gider.</li>
<li><strong>Otomatik ters yıkama:</strong> Cihaz durdurulduğunda sistem kendini tatlı suyla yıkar; içeride tuzlu su kalmaz.</li></ol>
<h2>Neden önemli?</h2>
<p>Su yapıcı sayesinde marinaya su almak için dönmek zorunda kalmazsınız. Koyda istediğiniz kadar kalır, duş ve mutfak için suyu kısmazsınız.</p>""",
    },
    {
        "slug": "tekne-su-yapici-fiyatlari",
        "title": "Tekne su yapıcı fiyatları neye göre belirlenir?",
        "desc": "Tekne su yapıcı fiyatını belirleyen kapasite, enerji, parça kalitesi ve montaj gibi etkenler; doğru teklif için gereken bilgiler.",
        "html": """<p>Su yapıcı fiyatı tek bir rakamla verilemez; aynı kapasitedeki iki cihaz arasında parça kalitesi ve montaj koşulları büyük fark yaratır. Fiyatı belirleyen başlıca etkenler:</p>
<ul class="ticks"><li><strong>Kapasite:</strong> 50 L/saatten 1.500 L/saate kadar; kapasite arttıkça pompa ve membran büyür.</li>
<li><strong>Enerji tipi:</strong> 12 V DC, 230 V veya 380 V. DC modeller jeneratörsüz çalışır ama litre başına daha pahalıdır.</li>
<li><strong>Parça kalitesi:</strong> Pompa markası, membran, paslanmaz hatlar ve kontrol paneli uzun vadeli maliyeti belirler.</li>
<li><strong>Otomasyon:</strong> Otomatik ters yıkama, basınç sensörleri ve uzaktan kumanda.</li>
<li><strong>Montaj:</strong> Deniz suyu emiş delinmesi, elektrik hattı, marangozluk ve marina ücretleri.</li></ul>
<h2>Doğru teklif için bize iletmeniz gerekenler</h2>
<p>Tekne tipi ve boyu, kişi sayısı, jeneratör olup olmadığı, montaj için ayrılan yer ve teknenin bulunduğu marina. Bu bilgilerle size aynı gün içinde net bir teklif hazırlıyoruz.</p>""",
    },
    {
        "slug": "12v-mi-230v-mi",
        "title": "12 V mu, 230 V su yapıcı mı?",
        "desc": "Jeneratörlü ve jeneratörsüz tekneler için doğru su yapıcı enerji tipini seçme rehberi.",
        "html": """<p>Seçim, teknenizde jeneratör olup olmamasına ve günlük su ihtiyacınıza bağlıdır.</p>
<h2>12 V DC modeller</h2><p>Jeneratörü olmayan yelkenliler için uygundur. Akü ve güneş paneliyle çalışır, saatte 50-60 litre üretir. Akım çekişi yaklaşık 30 amperdir; akü kapasitenizi buna göre planlamalısınız.</p>
<h2>230 V modeller</h2><p>Jeneratörü veya kara elektriği olan teknelerde saatte 100 litreden 500 litreye kadar üretim sağlar. Litre başına maliyeti daha düşüktür.</p>
<h2>380 V modeller</h2><p>Büyük yatlar, gemiler ve tesisler için saatte 750-1.500 litre üretim sağlar.</p>""",
    },
    {
        "slug": "membran-degisimi-ve-kislama",
        "title": "Su yapıcı bakımı: membran değişimi ve kışlama",
        "desc": "Su yapıcının ömrünü uzatan periyodik bakım, filtre ve membran değişimi ile kışlama adımları.",
        "html": """<h2>Düzenli bakım</h2><ul class="ticks"><li>Ön filtreleri giriş basıncı 1,5 barın altına düşünce değiştirin.</li><li>Cihazı uzun süre kullanmayacaksanız her hafta kısa bir çalıştırma ve ters yıkama yapın.</li><li>Çıkan suyun litre/saat değerini ve tuzluluğunu not edin; düşüş membran yorgunluğunu gösterir.</li></ul>
<h2>Membran değişimi</h2><p>Doğru kullanılan bir membran genellikle 3-5 yıl dayanır. Üretim belirgin şekilde düştüğünde veya su tuzlu gelmeye başladığında değiştirilmelidir.</p>
<h2>Kışlama</h2><p>Tekne kışın kullanılmayacaksa membran koruyucu solüsyonla doldurulur, filtreler değiştirilir ve sistem donmaya karşı korunur. Kışlama hizmetimiz için servis sayfamızdan talep bırakabilirsiniz.</p>""",
    },
]


def page(path, title, desc, body, schema=None, crumbs=None, lang="tr"):
    """Render a full HTML page to public/<path>index.html."""
    canonical = SITE + path
    schemas = [org_schema()] if path == "/" else []
    if schema:
        schemas += schema if isinstance(schema, list) else [schema]
    if crumbs:
        items = [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
            for i, (u, n) in enumerate([("/", "Ana sayfa")] + crumbs)
        ]
        schemas.append(
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": items,
            }
        )
        bc = (
            '<div class="wrap bc"><a href="/">Ana sayfa</a>'
            + "".join(
                f' › {"<a href=" + chr(34) + u + chr(34) + ">" + escape(n) + "</a>" if i < len(crumbs) - 1 else escape(n)}'
                for i, (u, n) in enumerate(crumbs)
            )
            + "</div>"
        )
    else:
        bc = ""
    ld = "".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in schemas
    )
    nav = "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in NAV)
    html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="tr" href="{canonical}"><link rel="alternate" hreflang="x-default" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}/img/hero-1200.webp"><meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="#0b2a5b"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{CSS.strip()}</style>{ld}</head><body>
<a class="skip" href="#main">İçeriğe geç</a>
<header><div class="wrap hd"><a href="/" aria-label="FSM Watermakers ana sayfa"><img src="/img/logo-480.webp" alt="FSM Watermakers" width="170" height="50"></a>
<nav aria-label="Ana menü"><ul>{nav}</ul></nav><a class="btn" href="/teklif-al/">Teklif al</a></div></header>
{bc}<main id="main">{body}</main>
<footer><div class="wrap g">
<div><strong>FSM Watermakers</strong><br>Tekne ve yatlar için sessiz su yapıcı sistemleri. Türkiye'de üretim, İtalyan pompa ve bileşenler.</div>
<div><strong>İletişim</strong><br>{BIZ['street']}, {BIZ['district']} / {BIZ['city']}<br><a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a><br><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></div>
<div><strong>Ürünler</strong><br>{'<br>'.join(f'<a href="/urunler/{p["slug"]}/">{p["name"]}</a>' for p in PRODUCTS)}</div>
<div><strong>Bölgeler</strong><br>{'<br>'.join(f'<a href="/bolgeler/{r["slug"]}/">{r["name"]}</a>' for r in REGIONS)}</div>
</div><div class="wrap note" style="color:#b9c8dc;margin-top:18px">© {date.today().year} FSM Watermakers. Tüm hakları saklıdır.</div></footer>
<a class="btn wa fab" href="https://wa.me/{BIZ['whatsapp']}?text={escape('Merhaba, su yapıcı hakkında bilgi almak istiyorum.')}" rel="noopener">WhatsApp</a>
</body></html>"""
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    PAGES.append(path)


PAGES = []


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": SITE + "/#org",
        "name": BIZ["name"],
        "url": SITE + "/",
        "logo": SITE + "/img/logo-480.webp",
        "image": SITE + "/img/hero-1200.webp",
        "telephone": BIZ["phone"],
        "email": BIZ["email"],
        "description": "Tekne, yat, gulet ve ticari gemiler için deniz suyundan içme suyu üreten sessiz su yapıcı (watermaker) üreticisi. Satış, kurulum ve servis.",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": BIZ["street"],
            "addressLocality": BIZ["district"],
            "addressRegion": BIZ["city"],
            "addressCountry": BIZ["country"],
        },
        "areaServed": [r["name"] for r in REGIONS] + ["Türkiye", "Kıbrıs"],
        "knowsAbout": [
            "su yapıcı",
            "watermaker",
            "deniz suyu arıtma",
            "ters ozmoz",
            "membran değişimi",
        ],
    }


def img(name, alt, w=640, big=None, eager=False):
    w_h = {
        "logo": (480, 140),
        "hero": (640, 425),
        "atolye": (640, 480),
        "montaj-tekne": (640, 853),
        "yat-sirena": (640, 427),
        "pompa": (640, 853),
        "nemo": (640, 390),
        "octopus": (640, 328),
        "poseidon": (640, 359),
        "whale": (640, 299),
        "shark": (640, 347),
    }
    ww, hh = w_h[name]
    srcset = (
        f' srcset="/img/{name}-640.webp 640w, /img/{name}-{big}.webp {big}w" sizes="(max-width:820px) 100vw, 560px"'
        if big
        else ""
    )
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="/img/{name}-640.webp"{srcset} alt="{escape(alt)}" width="{ww}" height="{hh}" {load}>'


BIG = {
    "hero": 1200,
    "atolye": 1200,
    "montaj-tekne": 1200,
    "yat-sirena": 1200,
    "nemo": 1200,
    "octopus": 1200,
    "poseidon": 1060,
    "whale": 1200,
    "shark": 1194,
}


def quote_btn(model=""):
    q = f"?model={model}" if model else ""
    return f'<a class="btn" href="/teklif-al/{q}">Teklif al</a>'


def build():
    os.makedirs(OUT, exist_ok=True)
    cards = "".join(
        f"""<div class="card">{img(p['img'], p['name'] + ' su yapıcı')}<span class="pill">{p['cap']}</span>
<h3>{p['name']}</h3><p>{p['short']}</p><a class="more" href="/urunler/{p['slug']}/">İncele →</a></div>"""
        for p in PRODUCTS
    )

    # Home
    home = f"""<section class="hero"><div class="wrap g"><div>
<h1>Denizin ortasında, sessizce kendi içme suyunuz</h1>
<p class="lead">FSM su yapıcılar deniz suyunu saatte 50 litreden 1.500 litreye kadar içme suyuna çevirir. Sessiz çalışır, kendini yıkar, sizi marinaya bağlamaz.</p>
<p class="slogan">Çölde su yok. Dağ başında su yok. Deniz ortasında içme suyu yok.<br><strong>Ama FSM var.</strong></p>
<div class="cta">{quote_btn()}<a class="btn alt" href="/hangi-su-yapici/">Hangi model bana uygun?</a></div></div>
<div>{img('hero', 'FSM su yapıcı kontrol paneli ve basınç göstergeleri', big=1200, eager=True)}</div></div></section>
<section><div class="wrap"><h2>Neden FSM?</h2><div class="cards">
<div class="card"><h3>Sessiz</h3><p>Pompalar ve kasa ayrı titreşim takozlarına oturur. Motor sustuğunda koyun sesini duyarsınız, su yapıcıyı değil.</p></div>
<div class="card"><h3>Sorunsuz</h3><p>Tek tuşla çalışır, durduğunda kendini tatlı suyla yıkar. Basınç sensörleri cihazı kendiliğinden korur.</p></div>
<div class="card"><h3>İtalyan kalbi</h3><p>Annovi Reverberi ve Tellarini pompalar, FilmTec membran, Gewiss panel. Türkiye'de üretilir, 3 yıl garantilidir.</p></div>
<div class="card"><h3>Yakında servis</h3><p>Bodrum'dan Kıbrıs'a, İstanbul'dan Karadeniz'e kurulum, kışlama ve bakım.</p></div></div></div></section>
<section class="tint"><div class="wrap"><h2>Modeller</h2><p class="lead">Her teknenin ihtiyacı farklı. Fiyatı teknenize göre hazırlıyoruz.</p><div class="cards">{cards}</div></div></section>
<section><div class="wrap grid2"><div>{img('yat-sirena', 'FSM su yapıcı kurulu motoryat', big=1200)}</div><div>
<h2>Bodrum'dan Kıbrıs'a yüzlerce tekne</h2><p>Bodrum, Marmaris, Göcek, Tuzla ve Kıbrıs'ta yatlara, guletlere, katamaranlara ve balıkçı teknelerine FSM su yapıcı kurduk. Kaptanların bizi en çok anlattığı cümle: <em>"Kurduk, unuttuk."</em></p>
<ul class="ticks"><li>Atölyede test edilip teslim edilir</li><li>Kurulum, devreye alma ve kullanım eğitimi</li><li>Diğer markalara da bakım ve onarım</li></ul>
<div class="cta"><a class="btn alt" href="/bolgeler/">Bölgemde servis var mı?</a></div></div></div></section>
<section class="tint"><div class="wrap"><h2>Sık sorulanlar</h2>{''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FAQ[:4])}
<p><a href="/sss/">Tüm sorular →</a></p></div></section>"""
    page(
        "/",
        "Tekne Su Yapıcı ve Watermaker | Sessiz Deniz Suyu Arıtma | FSM",
        "FSM Watermakers: yat, gulet ve tekneler için sessiz su yapıcı. Deniz suyunu saatte 50-1.500 litre içme suyuna çevirir. İtalyan pompa, 3 yıl garanti. Teklif alın.",
        home,
    )

    # Products list
    rows = "".join(
        f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>"
        for a, b, c, d in CAPACITY_TABLE
    )
    body = f"""<section><div class="wrap"><h1>FSM su yapıcı modelleri</h1>
<p class="lead">Beş seri, 50 L/saatten 1.500 L/saate kadar kapasite. Tüm modeller aynı İtalyan bileşenlerle üretilir.</p>
<div class="cards">{cards}</div></div></section>
<section class="tint"><div class="wrap"><h2>Kapasite tablosu</h2><div class="tbl"><table><thead><tr><th>Model</th><th>Kapasite</th><th>Enerji</th><th>Uygun tekne</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Fiyatlar tekneye, enerji tipine ve montaja göre değiştiği için teklifle verilir.</p><div class="cta">{quote_btn()}</div></div></section>
<section><div class="wrap"><h2>Tüm modellerde ortak özellikler</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in COMMON_FEATURES)}</ul>
<h2>Ek ürünler</h2><ul class="ticks"><li>FSM Pure içme suyu ünitesi</li><li>UV ve aktif karbon filtre seti</li><li>Yedek membran, filtre ve pompalar</li></ul></div></section>"""
    page(
        "/urunler/",
        "Su Yapıcı Modelleri ve Kapasiteleri | FSM Watermakers",
        "FSM Nemo, Shark, Octopus, Whale ve Poseidon su yapıcı modelleri. 50-1.500 L/saat kapasite, 12 V, 230 V ve 380 V seçenekleri.",
        body,
        schema={
            "@context": "https://schema.org",
            "@type": "ItemList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "url": f"{SITE}/urunler/{p['slug']}/",
                    "name": p["name"],
                }
                for i, p in enumerate(PRODUCTS)
            ],
        },
        crumbs=[("/urunler/", "Ürünler")],
    )

    for p in PRODUCTS:
        body = f"""<section><div class="wrap grid2"><div>{img(p['img'], p['name'] + ' su yapıcı teknik görünüş', big=BIG[p['img']], eager=True)}</div><div>
<h1>{p['name']} su yapıcı</h1><p class="lead">{p['short']}</p><p>{p['body']}</p>
<div class="tbl"><table><tbody><tr><th>Kapasite</th><td>{p['cap']}</td></tr><tr><th>Enerji</th><td>{p['power']}</td></tr><tr><th>Uygun tekne</th><td>{p['fit']}</td></tr><tr><th>Garanti</th><td>Mekanik aksamda 3 yıl</td></tr></tbody></table></div>
<div class="cta">{quote_btn(p['slug'])}<a class="btn alt" href="/hangi-su-yapici/">Kapasite hesapla</a></div></div></div></section>
<section class="tint"><div class="wrap"><h2>Teknik donanım</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in COMMON_FEATURES)}</ul></div></section>"""
        schema = {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": p["name"] + " su yapıcı (watermaker)",
            "brand": {"@type": "Brand", "name": "FSM Watermakers"},
            "image": f"{SITE}/img/{p['img']}-640.webp",
            "description": p["body"],
            "category": "Su yapıcı / Watermaker",
            "additionalProperty": [
                {"@type": "PropertyValue", "name": "Kapasite", "value": p["cap"]},
                {"@type": "PropertyValue", "name": "Enerji", "value": p["power"]},
            ],
            "manufacturer": {"@id": SITE + "/#org"},
        }
        page(
            f"/urunler/{p['slug']}/",
            f"{p['name']} Su Yapıcı – {p['cap']} | FSM Watermakers",
            f"{p['name']} su yapıcı: {p['cap']}, {p['power']}. {p['short']} {p['fit']} için. Teklif alın.",
            body,
            schema=schema,
            crumbs=[("/urunler/", "Ürünler"), (f"/urunler/{p['slug']}/", p["name"])],
        )

    # Model selection
    body = f"""<section><div class="wrap"><h1>Hangi su yapıcı bana uygun?</h1>
<p class="lead">Kişi başına günde 30-50 litre su hesaplanır. Cihazın günde 2-4 saat çalışacağını düşünerek kapasiteyi seçin.</p>
<div class="grid2"><form id="calc" onsubmit="return false"><label>Teknedeki kişi sayısı<input id="k" type="number" min="1" max="60" value="4" inputmode="numeric"></label>
<label>Günde kaç saat çalışsın?<select id="h"><option>2</option><option selected>3</option><option>4</option><option>6</option></select></label>
<label>Jeneratör var mı?<select id="g"><option value="1">Evet</option><option value="0">Hayır</option></select></label>
<p id="r" class="lead" aria-live="polite"></p><div class="cta">{quote_btn()}</div></form>
<div class="tbl"><table><thead><tr><th>Kişi</th><th>Günlük ihtiyaç</th><th>Önerilen</th></tr></thead><tbody>
<tr><td>2</td><td>~100 L</td><td>FSM 50 DC / Nemo</td></tr><tr><td>4</td><td>~200 L</td><td>Nemo / Shark</td></tr><tr><td>6-8</td><td>~350 L</td><td>Shark / FSM 180</td></tr>
<tr><td>10-12</td><td>~550 L</td><td>Whale 240-350</td></tr><tr><td>15+</td><td>800 L+</td><td>Whale 500 / Poseidon</td></tr></tbody></table></div></div></div></section>
<script>(function(){{var k=document.getElementById('k'),h=document.getElementById('h'),g=document.getElementById('g'),r=document.getElementById('r');
function c(){{var n=Math.max(1,+k.value||1),d=n*45,need=Math.ceil(d/+h.value),m;
if(g.value==='0'&&need<=60)m='FSM 50/60 DC (12 V)';else if(need<=100)m='FSM Nemo (100 L/saat)';else if(need<=150)m='FSM Shark (150 L/saat)';else if(need<=240)m='FSM Whale 180-240';else if(need<=500)m='FSM Whale 350-500';else m='FSM Poseidon (750 L/saat ve üzeri)';
r.textContent='Günlük ihtiyaç yaklaşık '+d+' litre. Saatte en az '+need+' litre gerekiyor. Önerimiz: '+m+'.'+(g.value==='0'&&need>60?' Jeneratör olmadan bu kapasite için akü ve güneş paneli planı gerekir; bize danışın.':'');}}
[k,h,g].forEach(function(e){{e.addEventListener('input',c)}});c();}})();</script>"""
    page(
        "/hangi-su-yapici/",
        "Tekne Su Yapıcı Kapasite Hesaplama | Hangi Model? | FSM",
        "Teknenizdeki kişi sayısına göre su yapıcı kapasitesini hesaplayın. Kaç litre/saat gerektiğini ve uygun FSM modelini hemen görün.",
        body,
        crumbs=[("/hangi-su-yapici/", "Model seçimi")],
    )

    # Quote form
    opts = "".join(
        f'<option value="{p["slug"]}">{p["name"]} ({p["cap"]})</option>'
        for p in PRODUCTS
    )
    body = f"""<section><div class="wrap grid2"><div><h1>Teklif alın</h1>
<p class="lead">Teknenizin bilgilerini yazın, size özel teklifi aynı gün içinde gönderelim. Form WhatsApp veya e-posta ile bize iletilir.</p>
<form id="q"><label>Adınız<input name="ad" required autocomplete="name"></label>
<label>Telefon<input name="tel" type="tel" required autocomplete="tel"></label>
<label>Model<select name="model"><option value="">Emin değilim, önerin</option>{opts}<option value="dc">12 V DC model</option><option value="kara">Kara tesisi</option></select></label>
<label>Tekne tipi ve boyu<input name="tekne" placeholder="Örn. 48 ft motoryat"></label>
<label>Kişi sayısı<input name="kisi" type="number" min="1" inputmode="numeric"></label>
<label>Jeneratör<select name="jen"><option>Var</option><option>Yok</option></select></label>
<label>Bulunduğu yer / marina<input name="yer" placeholder="Örn. Yalıkavak Marina"></label>
<label>Notunuz<textarea name="not"></textarea></label>
<div class="cta"><button class="btn wa" type="submit" name="via" value="wa">WhatsApp ile gönder</button><button class="btn alt" type="submit" name="via" value="mail">E-posta ile gönder</button></div></form></div>
<div>{img('montaj-tekne', 'Teknede kurulu FSM su yapıcı', big=1200)}<p class="note">Telefon: <a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></p></div></div></section>
<script>(function(){{var f=document.getElementById('q'),p=new URLSearchParams(location.search).get('model');if(p)f.model.value=p;var via='wa';
f.querySelectorAll('button').forEach(function(b){{b.addEventListener('click',function(){{via=b.value}})}});
f.addEventListener('submit',function(e){{e.preventDefault();var d=new FormData(f),t='Teklif talebi\\n';
[['ad','Ad'],['tel','Telefon'],['model','Model'],['tekne','Tekne'],['kisi','Kişi'],['jen','Jeneratör'],['yer','Yer'],['not','Not']].forEach(function(x){{var v=d.get(x[0]);if(v)t+=x[1]+': '+v+'\\n'}});
location.href=via==='wa'?'https://wa.me/{BIZ['whatsapp']}?text='+encodeURIComponent(t):'mailto:{BIZ['email']}?subject='+encodeURIComponent('Su yapıcı teklif talebi')+'&body='+encodeURIComponent(t);}});}})();</script>"""
    page(
        "/teklif-al/",
        "Su Yapıcı Teklif Al | FSM Watermakers",
        "Tekneniz için su yapıcı teklifi alın. Tekne boyu, kişi sayısı ve marinayı yazın; size özel teklifi aynı gün gönderelim.",
        body,
        crumbs=[("/teklif-al/", "Teklif al")],
    )

    # Dealer
    body = f"""<section><div class="wrap grid2"><div><h1>FSM bayisi olun</h1>
<p class="lead">Marinanızda veya bölgenizde FSM su yapıcıların satış ve servis noktası olun.</p>
<ul class="ticks"><li>Türkiye'de üretilen, İtalyan bileşenli ürün</li><li>Teknik eğitim ve kurulum desteği</li><li>Yedek parça ve membran tedariki</li><li>Bölgenize yönlendirilen müşteri talepleri</li></ul></div>
<form id="b"><label>Firma adı<input name="firma" required></label><label>Yetkili<input name="ad" required></label><label>Telefon<input name="tel" type="tel" required></label>
<label>Şehir / marina<input name="yer" required></label><label>Faaliyet alanı<select name="alan"><option>Marin servis</option><option>Yat ekipmanı satışı</option><option>Tersane</option><option>Diğer</option></select></label>
<label>Notunuz<textarea name="not"></textarea></label><button class="btn wa" type="submit">WhatsApp ile başvur</button></form></div></section>
<script>document.getElementById('b').addEventListener('submit',function(e){{e.preventDefault();var d=new FormData(this),t='Bayilik başvurusu\\n';d.forEach(function(v,k){{if(v)t+=k+': '+v+'\\n'}});location.href='https://wa.me/{BIZ['whatsapp']}?text='+encodeURIComponent(t);}});</script>"""
    page(
        "/bayi-ol/",
        "Su Yapıcı Bayiliği | FSM Watermakers Bayi Başvurusu",
        "Marinanızda FSM su yapıcı satış ve servis noktası olun. Teknik eğitim, yedek parça ve müşteri yönlendirme desteği.",
        body,
        crumbs=[("/bayi-ol/", "Bayi ol")],
    )

    # Service
    body = f"""<section><div class="wrap grid2"><div><h1>Su yapıcı servis, bakım ve kışlama</h1>
<p class="lead">FSM ve diğer markaların su yapıcılarına kurulum, bakım, onarım ve membran değişimi.</p>
<ul class="ticks"><li>Kurulum ve devreye alma</li><li>Periyodik bakım, filtre değişimi</li><li>Membran değişimi ve kimyasal temizlik</li><li>Kışlama ve sezon açılışı</li><li>Idromar, Tecnicomar, AES, Voyager ve diğer markalara servis</li><li>Pompa, sensör ve panel onarımı</li></ul>
<div class="cta"><a class="btn wa" href="https://wa.me/{BIZ['whatsapp']}?text={escape('Merhaba, su yapıcım için servis talebim var.')}">Servis talebi</a><a class="btn alt" href="/rehber/membran-degisimi-ve-kislama/">Bakım rehberi</a></div></div>
<div>{img('atolye', 'FSM atölyesinde test edilen su yapıcı', big=1200)}</div></div></section>"""
    page(
        "/servis-bakim/",
        "Su Yapıcı Servisi, Bakım ve Membran Değişimi | FSM",
        "Su yapıcı kurulum, bakım, kışlama ve membran değişimi. FSM ile Idromar, Tecnicomar, AES ve diğer markalara servis.",
        body,
        schema={
            "@context": "https://schema.org",
            "@type": "Service",
            "serviceType": "Su yapıcı servis ve bakım",
            "provider": {"@id": SITE + "/#org"},
            "areaServed": [r["name"] for r in REGIONS],
        },
        crumbs=[("/servis-bakim/", "Servis")],
    )

    # Regions
    rc = "".join(
        f'<div class="card"><h3>{r["name"]}</h3><p>{r["marinas"]}</p><a class="more" href="/bolgeler/{r["slug"]}/">Bölge sayfası →</a></div>'
        for r in REGIONS
    )
    page(
        "/bolgeler/",
        "Su Yapıcı Satış ve Servis Bölgeleri | FSM Watermakers",
        "Bodrum, Marmaris, Göcek, Fethiye, Kıbrıs, İstanbul, Ege, Akdeniz ve Karadeniz'de su yapıcı satış, kurulum ve servis.",
        f'<section><div class="wrap"><h1>Hizmet bölgelerimiz</h1><p class="lead">Denizin olduğu her yerdeyiz.</p><div class="cards">{rc}</div></div></section>',
        crumbs=[("/bolgeler/", "Bölgeler")],
    )
    for r in REGIONS:
        body = f"""<section><div class="wrap grid2"><div><h1>{r['name']} su yapıcı satış ve servis</h1>
<p class="lead">{r['text']}</p><h2>Hizmet verdiğimiz yerler</h2><p>{r['marinas']}</p>
<ul class="ticks"><li>Yeni su yapıcı satışı ve kurulum</li><li>Bakım, kışlama ve membran değişimi</li><li>Diğer marka cihazlara servis</li></ul>
<div class="cta">{quote_btn()}<a class="btn wa" href="https://wa.me/{BIZ['whatsapp']}?text={escape('Merhaba, ' + r['name'] + ' bölgesindeyim, su yapıcı hakkında bilgi almak istiyorum.')}">WhatsApp</a></div></div>
<div>{img('yat-sirena' if r['slug'] in ('bodrum', 'gocek-fethiye', 'marmaris') else 'montaj-tekne', r['name'] + ' bölgesinde FSM su yapıcı kurulumu', big=1200)}</div></div></section>
<section class="tint"><div class="wrap"><h2>{r['name']} için önerilen modeller</h2><div class="cards">{cards}</div></div></section>"""
        page(
            f"/bolgeler/{r['slug']}/",
            f"{r['name']} Su Yapıcı (Watermaker) Satış ve Servis | FSM",
            f"{r['name']} bölgesinde tekne su yapıcı satışı, kurulum, bakım ve membran değişimi. {r['marinas']}.",
            body,
            schema={
                "@context": "https://schema.org",
                "@type": "Service",
                "serviceType": "Su yapıcı satış ve servis",
                "provider": {"@id": SITE + "/#org"},
                "areaServed": r["name"],
            },
            crumbs=[("/bolgeler/", "Bölgeler"), (f"/bolgeler/{r['slug']}/", r["name"])],
        )

    # Guides
    gc = "".join(
        f'<div class="card"><h3>{g["title"]}</h3><p>{g["desc"]}</p><a class="more" href="/rehber/{g["slug"]}/">Oku →</a></div>'
        for g in GUIDES
    )
    page(
        "/rehber/",
        "Su Yapıcı Rehberi | Watermaker Bilgi Merkezi | FSM",
        "Su yapıcı nedir, nasıl çalışır, fiyatı neye göre belirlenir, 12 V mu 230 V mu, membran değişimi ve kışlama rehberleri.",
        f'<section><div class="wrap"><h1>Su yapıcı rehberi</h1><div class="cards">{gc}</div></div></section>',
        crumbs=[("/rehber/", "Rehber")],
    )
    for g in GUIDES:
        body = f'<section><div class="wrap" style="max-width:780px"><h1>{g["title"]}</h1><p class="lead">{g["desc"]}</p>{g["html"]}<div class="cta">{quote_btn()}<a class="btn alt" href="/hangi-su-yapici/">Kapasite hesapla</a></div></div></section>'
        page(
            f"/rehber/{g['slug']}/",
            g["title"] + " | FSM",
            g["desc"],
            body,
            schema={
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": g["title"],
                "description": g["desc"],
                "author": {"@id": SITE + "/#org"},
                "publisher": {"@id": SITE + "/#org"},
                "dateModified": TODAY,
                "inLanguage": "tr",
            },
            crumbs=[("/rehber/", "Rehber"), (f"/rehber/{g['slug']}/", g["title"])],
        )

    # FAQ
    page(
        "/sss/",
        "Su Yapıcı Hakkında Sık Sorulan Sorular | FSM Watermakers",
        "Su yapıcı kapasitesi, sessizlik, garanti, membran değişimi, 12 V ve 230 V seçimi hakkında sık sorulan sorular.",
        '<section><div class="wrap" style="max-width:820px"><h1>Sık sorulan sorular</h1>'
        + "".join(
            f"<details open><summary>{escape(q)}</summary><p>{escape(a)}</p></details>"
            for q, a in FAQ
        )
        + "</div></section>",
        schema={
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in FAQ
            ],
        },
        crumbs=[("/sss/", "SSS")],
    )

    # About + references
    body = f"""<section><div class="wrap grid2"><div><h1>Hakkımızda</h1>
<p class="lead">FSM Watermakers, İstanbul Ümraniye'de tekne ve yatlar için su yapıcı üreten bir denizcilik firmasıdır.</p>
<p>Cihazlarımızı Türkiye'de, İtalyan pompa ve bileşenlerle üretiyoruz. Küçük yelkenliler için 12 V modellerden gemiler ve kıyı tesisleri için günde 5 ton kapasiteli sistemlere kadar geniş bir yelpazede çalışıyoruz. Amacımız basit: denizdeki huzurunuzu bozmayan, sessiz ve sorunsuz bir su yapıcı.</p>
<h2>Referanslarımızdan bazıları</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in REFERENCES)}</ul>
<h2>İş ortaklarımız</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in PARTNERS)}</ul></div>
<div>{img('atolye', 'FSM atölyesi', big=1200)}{img('pompa', 'Annovi Reverberi yüksek basınç pompası')}</div></div></section>"""
    page(
        "/hakkimizda/",
        "Hakkımızda ve Referanslar | FSM Watermakers",
        "FSM Watermakers: İstanbul merkezli su yapıcı üreticisi. Bodrum, Marmaris, Tuzla ve Kıbrıs'taki referanslarımız.",
        body,
        crumbs=[("/hakkimizda/", "Hakkımızda")],
    )

    # Contact
    body = f"""<section><div class="wrap grid2"><div><h1>İletişim</h1>
<p class="lead">Sorunuz, teklif talebiniz veya servis ihtiyacınız için bize ulaşın.</p>
<p><strong>Adres:</strong> {BIZ['street']}, {BIZ['district']} / {BIZ['city']}</p>
<p><strong>Telefon:</strong> <a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></p>
<p><strong>E-posta:</strong> <a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
<div class="cta">{quote_btn()}<a class="btn wa" href="https://wa.me/{BIZ['whatsapp']}">WhatsApp</a></div></div>
<div><a class="btn alt" href="https://www.google.com/maps/search/?api=1&query={escape('FSM Watermakers Natoyolu Cad. 236A Ümraniye İstanbul')}" rel="noopener">Haritada aç</a></div></div></section>"""
    page(
        "/iletisim/",
        "İletişim | FSM Watermakers Ümraniye İstanbul",
        "FSM Watermakers iletişim: Natoyolu Cad. 236A Ümraniye/İstanbul. Telefon ve WhatsApp ile su yapıcı teklif ve servis talebi.",
        body,
        crumbs=[("/iletisim/", "İletişim")],
    )

    # 404
    page(
        "/404/",
        "Sayfa bulunamadı | FSM Watermakers",
        "Aradığınız sayfa bulunamadı.",
        f'<section><div class="wrap"><h1>Sayfa bulunamadı</h1><p class="lead">Aradığınız sayfa taşınmış olabilir.</p><div class="cta"><a class="btn" href="/">Ana sayfa</a><a class="btn alt" href="/urunler/">Ürünler</a></div></div></section>',
    )
    os.replace(os.path.join(OUT, "404", "index.html"), os.path.join(OUT, "404.html"))
    os.rmdir(os.path.join(OUT, "404"))
    PAGES.remove("/404/")

    # Static files
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(
                f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n"
                for p in PAGES
            )
            + "</urlset>\n"
        )
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(
            f"""# FSM Watermakers

> FSM Watermakers, İstanbul Ümraniye merkezli bir su yapıcı (watermaker) üreticisidir. Yat, gulet, yelkenli, balıkçı teknesi, gemi ve kıyı tesisleri için deniz suyunu ters ozmozla içme suyuna çeviren sessiz sistemler üretir, kurar ve servis eder. Annovi Reverberi ve Tellarini (İtalya) pompalar, FilmTec membran kullanır; mekanik aksamda 3 yıl garanti verir. Fiyatlar teklifle verilir.

## Ürünler
"""
            + "".join(
                f"- [{p['name']}]({SITE}/urunler/{p['slug']}/): {p['cap']}, {p['power']}. {p['short']}\n"
                for p in PRODUCTS
            )
            + "- Kapasite aralığı: 50 L/saat (12 V DC) ile 1.500 L/saat (380 V) arası; kara tesisleri 2-5 ton/gün.\n\n## Bölgeler\n"
            + "".join(
                f"- [{r['name']}]({SITE}/bolgeler/{r['slug']}/): {r['marinas']}\n"
                for r in REGIONS
            )
            + f"\n## Rehberler\n"
            + "".join(f"- [{g['title']}]({SITE}/rehber/{g['slug']}/)\n" for g in GUIDES)
            + f"\n## İletişim\n- Adres: {BIZ['street']}, {BIZ['district']} / {BIZ['city']}\n- Telefon / WhatsApp: {BIZ['phone_display']}\n- Teklif: {SITE}/teklif-al/\n"
        )
    with open(os.path.join(OUT, "favicon.svg"), "w") as f:
        f.write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b2a5b"/><path d="M32 12c8 11 14 19 14 27a14 14 0 0 1-28 0c0-8 6-16 14-27z" fill="#4fa3ff"/></svg>'
        )
    with open(os.path.join(OUT, "_headers"), "w") as f:
        f.write(
            "/img/*\n  Cache-Control: public, max-age=31536000, immutable\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
        )
    with open(os.path.join(OUT, "_redirects"), "w") as f:
        f.write("/urunler/octobus/ /urunler/octopus/ 301\n")
    print(f"{len(PAGES)} pages built")


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
# Copyright (c) 2026 Mehmet KURU Dev. Tüm hakları saklıdır / All rights reserved.
# İzinsiz kopyalanamaz, dağıtılamaz, başka sitede kullanılamaz. Ayrıntı: LICENSE
"""Static site generator of fsmwatermakers.com (Python standard library only).

`python3 build.py` writes every page, sitemap.xml, robots.txt, llms.txt and the
Cloudflare Pages files to public/. All texts are in the lists below.
"""

import json
import os
import re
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

NOTICE = "Copyright (c) 2026 Mehmet KURU Dev. Tüm hakları saklıdır. All rights reserved. İzinsiz kopyalanamaz."

CSS = """
@font-face{font-family:SairaC;src:url(/fonts/saira-condensed-600-latin.woff2) format("woff2");font-weight:600;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:SairaC;src:url(/fonts/saira-condensed-600-latin-ext.woff2) format("woff2");font-weight:600;font-display:swap;unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F}
@font-face{font-family:Hanken;src:url(/fonts/hanken-latin.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:Hanken;src:url(/fonts/hanken-latin-ext.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F}
:root{--red:#d8261c;--blue:#c01f16;--ink:#030303;--mute:#5d5c58;--line:#d6d4cb;--sand:#e4e2d9;--h:80px;--g:24px;--e:cubic-bezier(.2,.7,.2,1)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:100px;-webkit-text-size-adjust:100%}
body{margin:0;font:400 16px/1.55 Hanken,system-ui,"Segoe UI",Arial,sans-serif;color:var(--ink);background:#fff;-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video,svg{max-width:100%}img,video{height:auto;display:block}
a{color:inherit;text-underline-offset:4px}main p a,main li a{color:var(--blue)}
:focus-visible{outline:2px solid var(--red);outline-offset:3px}
h1,h2,h3{font-family:SairaC,"Arial Narrow",Arial,sans-serif;font-weight:600;text-transform:uppercase;line-height:.96;letter-spacing:-.005em;margin:0 0 .4em;text-wrap:balance}
h1,.xl{font-size:clamp(3.1rem,8.3vw,7.5rem)}h2{font-size:clamp(2.3rem,4.6vw,4rem)}h3{font-size:1.65rem;line-height:1.05}
p{margin:0 0 1em;text-wrap:pretty}
.wrap{width:min(1712px,100% - 2*var(--g));margin-inline:auto}
section{padding:clamp(72px,9vw,150px) 0}
.skip{position:absolute;left:-999px;top:8px;z-index:99;background:#fff;color:#000;padding:10px 16px}.skip:focus{left:8px}
.lead{font-size:clamp(1.2rem,1.75vw,1.55rem);line-height:1.35;letter-spacing:-.01em}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:14px;min-height:54px;padding:12px 24px;background:var(--red);color:#fff!important;font:500 1rem/1.2 Hanken,Arial,sans-serif;text-decoration:none;border:0;cursor:pointer;transition:background .3s,color .3s}
.btn:after{content:"";width:12px;height:9px;flex:none;background:currentColor;clip-path:polygon(0 42%,72% 42%,50% 12%,62% 0,100% 50%,62% 100%,50% 88%,72% 58%,0 58%);transition:transform .35s var(--e)}.btn:hover:after{transform:translateX(5px)}
.btn:hover{background:#a81810}
.btn.alt,.btn.ghost,.btn.wa{background:#030303}.btn.alt:hover,.btn.ghost:hover,.btn.wa:hover{background:#3a3936}
.btn.wh{background:#fff;color:#030303!important}.btn.wh:hover{background:var(--sand)}.btn.ln{background:#fff;color:#030303!important;box-shadow:inset 0 0 0 1px var(--line)}.btn.ln:hover{background:var(--sand)}
.cta{display:flex;flex-wrap:wrap;margin-top:30px}
header{position:fixed;inset:0 0 auto;z-index:50;color:#030303;background:#fff;transition:background .3s,color .3s}
.hd{display:grid;grid-template-columns:1fr auto auto;align-items:center;gap:clamp(24px,4.5vw,84px);height:var(--h);border-bottom:1px solid var(--line);transition:border-color .3s}
.lo{display:grid;width:150px}.lo img{grid-area:1/1;width:150px;height:auto;transition:opacity .3s}.lo .w{opacity:0}
nav ul{list-style:none;margin:0;padding:0;display:flex;gap:clamp(20px,3vw,52px)}nav a{position:relative;display:flex;align-items:center;height:var(--h);text-decoration:none}
nav a:after{content:"";position:absolute;inset:auto 0 0;height:2px;background:var(--red);transform:scaleX(0);transform-origin:left;transition:transform .4s var(--e)}nav a:hover:after,nav [aria-current]:after{transform:none}
nav .q{display:none}.mb{display:none}
.dk header:not(.sc):not(:has(.on)){background:transparent;color:#fff}.dk header:not(.sc):not(:has(.on)) .hd{border-color:#ffffff38}.dk header:not(.sc):not(:has(.on)) .w{opacity:1}.dk header:not(.sc):not(:has(.on)) .d{opacity:0}
.dk header:not(.sc):not(:has(.on)) .btn{background:#fff;color:#030303!important}
body:not(.dk){padding-top:var(--h)}
.bc{padding-top:26px;font-size:.92rem;color:var(--mute)}.bc+main section:first-child{padding-top:clamp(36px,4vw,64px)}
.hero{position:relative;height:100vh;height:100svh;min-height:600px;padding:0;background:#0b1211;color:#fff;overflow:hidden;isolation:isolate}
.hero>picture img,.hero>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}.hero>video{opacity:0;transition:opacity 1.2s}.hero>video.on{opacity:1}
.hero:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(#0009,#0000 26%),linear-gradient(90deg,#0006,#0000 70%)}
.hero .wrap{padding-top:max(130px,31vh)}.hero h1{max-width:17ch;margin:0}
.in{display:grid;grid-template-columns:repeat(12,1fr);gap:40px var(--g);padding-top:48px}.in>div:first-child{grid-column:1/5}.in>.lead{grid-column:7/13;font-size:clamp(1.6rem,3vw,2.65rem);line-height:1.13;letter-spacing:-.025em;margin:0}
.lu{padding:0 0 clamp(80px,9vw,140px)}.lu .pb+.ln-up{width:100%}
.pb{display:grid;grid-template-columns:repeat(12,1fr);gap:var(--g);align-items:center;margin-block:clamp(56px,8vw,120px) 40px}.pb .t{grid-column:7/12;height:2px;background:var(--line)}.pb i{display:block;height:2px;width:20%;background:var(--red)}.pb div:last-child{display:flex;justify-content:flex-end;gap:4px}
.pb button{width:44px;height:44px;border:0;background:none;cursor:pointer;display:grid;place-items:center;color:var(--red)}.pb button:before{content:"";width:16px;height:11px;background:currentColor;clip-path:polygon(0 42%,72% 42%,50% 12%,62% 0,100% 50%,62% 100%,50% 88%,72% 58%,0 58%)}.pb button:first-child:before{transform:scaleX(-1)}.pb button:disabled{color:#b9b7ae;cursor:default}
html:not(.js) .pb{display:none}
.ln-up{--u:clamp(.25px,.031vw,.56px);display:flex;align-items:flex-start;gap:clamp(56px,8vw,150px);overflow-x:auto;scrollbar-width:none;padding-inline:max(var(--g),(100vw - 1712px)/2);scroll-snap-type:x proximity;scroll-padding-inline:max(var(--g),(100vw - 1712px)/2);background:linear-gradient(var(--line),var(--line)) 0 calc(450*var(--u))/100% 1px no-repeat}.ln-up::-webkit-scrollbar{display:none}
.ln-up a{flex:none;width:calc(var(--w)*var(--u));min-width:200px;scroll-snap-align:start;text-align:center;text-decoration:none;color:var(--ink)}
.ln-up .b{display:flex;align-items:flex-end;justify-content:center;height:calc(450*var(--u) + 1px)}.ln-up img{width:calc(var(--w)*var(--u));filter:grayscale(1);transition:filter .5s}.ln-up a:hover img,.ln-up a:focus-visible img{filter:none}
.ln-up h3{margin:40px 0 8px;font-size:1.75rem}.ln-up h3:after{content:"";display:block;width:0;height:2px;margin:8px auto 0;background:var(--red);transition:width .4s var(--e)}.ln-up a:hover h3:after{width:44px}.ln-up p{margin:0;font-size:.95rem;color:var(--mute)}
.sa{background:var(--sand);--line:#c9c6ba}.sa .st{display:grid;grid-template-columns:repeat(12,1fr);gap:48px var(--g)}.sa .st>div{grid-column:1/8;display:flex;flex-direction:column;justify-content:space-between;gap:56px}.sa .st>img{grid-column:8/13;width:100%;aspect-ratio:5/6;object-fit:cover}.sa .st p{max-width:46ch}.sa .st h2{font-size:clamp(3rem,7.6vw,7rem);margin:0}.hk{width:44px;margin-top:28px}
.fb{position:relative;min-height:min(100vh,62vw);min-height:min(100svh,62vw);display:flex;align-items:center;padding:90px 0;color:#fff;background:#0b0b0b;isolation:isolate}.fb>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}.fb:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,#000c,#0003 60%,#0000)}.fb p{max-width:50ch}.fb h2{max-width:14ch}
.nu{display:grid;grid-template-columns:repeat(4,1fr);gap:32px var(--g);margin:0}.nu div{border-top:1px solid var(--line);padding-top:16px}.nu dt{color:var(--mute);font-size:.95rem}.nu dd{margin:10px 0 0;font:600 clamp(2.4rem,4.6vw,4.4rem)/1 SairaC,"Arial Narrow",Arial,sans-serif;letter-spacing:-.01em}.nu small{font:400 .95rem Hanken,Arial,sans-serif;letter-spacing:0;margin-left:6px;color:var(--mute)}
.sp{display:grid;grid-template-columns:repeat(12,1fr);gap:32px var(--g);margin-top:clamp(56px,7vw,100px);padding:0;list-style:none}.sp li{grid-column:span 3}.sp b{display:block;font:600 1.65rem/1.05 SairaC,Arial,sans-serif;text-transform:uppercase;margin-bottom:10px}.sp p{color:var(--mute);margin:0;max-width:34ch}
.cr{display:grid;grid-template-columns:1fr 1fr;gap:var(--g);margin-top:clamp(36px,4vw,64px)}.cr img{width:100%;aspect-ratio:1;object-fit:cover;filter:grayscale(1) contrast(1.05)}.cr video{grid-column:1/-1;width:100%;aspect-ratio:16/8;object-fit:cover;background:#111}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px;margin-bottom:clamp(28px,3vw,48px)}.top h2{margin:0}
.nw{display:grid;grid-template-columns:repeat(3,1fr);gap:40px var(--g)}.nw a{text-decoration:none}.nw .f{overflow:hidden;aspect-ratio:4/3}.nw img{width:100%;height:100%;object-fit:cover;transition:transform .9s var(--e)}.nw a:hover img{transform:scale(1.04)}.nw h3{font:500 1.15rem/1.35 Hanken,Arial,sans-serif;text-transform:none;letter-spacing:-.005em;margin:18px 0 0}
.rf{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);column-gap:var(--g)}.rf li{border-top:1px solid var(--line);padding:18px 0 34px;font-size:1.05rem}
.qa{display:grid;grid-template-columns:repeat(12,1fr);gap:32px var(--g)}.qa>div:first-child{grid-column:1/6}.qa>div:last-child{grid-column:7/13}
details{border-top:1px solid var(--line)}details:last-of-type{border-bottom:1px solid var(--line)}summary{list-style:none;cursor:pointer;padding:22px 48px 22px 0;position:relative;font-size:1.15rem;font-weight:500;line-height:1.35}summary::-webkit-details-marker{display:none}
summary:before,summary:after{content:"";position:absolute;right:4px;top:50%;width:15px;height:2px;background:var(--red);transition:transform .3s}summary:after{transform:rotate(90deg)}details[open] summary:after{transform:none}details p{color:var(--mute);max-width:64ch}
.ph1{height:78vh;height:78svh;min-height:480px;padding:var(--h) 0 0;background:#000;display:grid;place-items:center;text-align:center;overflow:hidden}
.ph1 h1{margin:0;font-size:min(27vw,25rem);line-height:.8;padding:.06em .04em;background:url(/img/v3-deniz-1600.webp) center/cover;color:transparent;-webkit-background-clip:text;background-clip:text;filter:brightness(2.3)}.ph1 h1.lg{font-size:min(19vw,21rem)}.ph1 p{color:#c9c7c0;margin:28px 0 0}
.sx h2 span{color:#8f8d85}.pf{margin:clamp(20px,4vw,60px) 0 0;text-align:center}.pf .b{border-bottom:1px solid var(--line);display:grid;justify-items:center}.pf img{width:calc(var(--w)*clamp(.27px,.05vw,.84px))}.pf+.nu{margin-top:44px}.pf+.nu dd{font-size:clamp(1.9rem,3.2vw,3.1rem)}
.sh{display:grid;grid-template-columns:repeat(12,1fr);gap:40px var(--g);align-items:center}.sh .f{grid-column:1/8;background:#fff}.sh .f img{width:100%}.sh>div:last-child{grid-column:8/13}
.pl{list-style:none;margin:clamp(40px,5vw,72px) 0 0;padding:0}.pl a{display:grid;grid-template-columns:repeat(12,1fr);gap:16px var(--g);align-items:center;border-top:1px solid var(--line);padding:34px 0;color:var(--ink);text-decoration:none}.pl li:last-child a{border-bottom:1px solid var(--line)}.pl h2{grid-column:1/5;margin:0;font-size:clamp(2.6rem,5.4vw,5rem);transition:color .3s}.pl .i{grid-column:5/9;display:grid;justify-items:center}.pl img{width:calc(var(--w)*clamp(.2px,.022vw,.36px));filter:grayscale(1);transition:filter .5s}.pl p{grid-column:9/13;margin:0;color:var(--mute)}.pl p b{display:block;color:var(--ink);font-weight:500;font-size:1.25rem;margin-bottom:4px}.pl a:hover h2{color:var(--red)}.pl a:hover img{filter:none}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(36px,6vw,110px);align-items:start}.grid2>*{min-width:0}.grid2 h1{font-size:clamp(2.7rem,5.6vw,5.2rem)}.wrap[style*=max-width] h1{font-size:clamp(2.6rem,5vw,4.4rem)}.wrap h2+.refs{margin-bottom:48px}
.rounded{width:100%}.rounded img{width:100%}.tint{background:var(--sand);--line:#c9c6ba}.tight{padding-top:0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:var(--g)}
.card{border-top:1px solid var(--line);padding:22px 0 0}.card p{color:var(--mute)}.more{color:var(--red)!important;font-weight:500!important}.pc{border:0;padding:0;background:#fff}.ph{aspect-ratio:4/3;overflow:hidden;background:#fff}.ph img{width:100%;height:100%;object-fit:cover}.ph.ct img{object-fit:contain;padding:14px}.bd{padding:20px}.pill{font-size:.95rem;color:var(--mute);display:block;margin-bottom:10px}
.tbl{overflow-x:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:16px 16px 16px 0;border-bottom:1px solid var(--line);vertical-align:top}th{font-weight:400;color:var(--mute)}
.ticks{list-style:none;padding:0;margin:24px 0}.ticks li{padding:14px 0 14px 28px;border-bottom:1px solid var(--line);position:relative}.ticks li:before{content:"";position:absolute;left:0;top:24px;width:12px;height:2px;background:var(--red)}
.refs{display:flex;flex-wrap:wrap;gap:8px 28px}p+h2,ol+h2,ul+h2{margin-top:1.15em}form .btn.wa{background:var(--red)}form .btn.wa:hover{background:#a81810}.note{color:var(--mute);font-size:.95rem;margin-top:16px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
form{display:grid;gap:20px}label{color:var(--mute);font-size:.95rem}input,select,textarea{width:100%;margin-top:4px;min-height:50px;padding:10px 0;border:0;border-bottom:1px solid #8d8b84;border-radius:0;background:transparent;color:var(--ink);font:400 1.1rem Hanken,Arial,sans-serif}input:focus,select:focus,textarea:focus{outline:0;border-color:var(--red);box-shadow:0 1px 0 var(--red)}textarea{min-height:110px}::placeholder{color:#77756e;opacity:1}
footer{background:#202020;color:#fff;padding:32px 0 28px}footer .wm{width:100%}footer .g{display:grid;grid-template-columns:repeat(4,2fr) 3fr;gap:44px var(--g);margin-top:clamp(64px,10vw,170px)}footer strong{font-weight:400;color:#a9a7a0;font-size:.95rem}footer ul{list-style:none;margin:18px 0 0;padding:0}footer li a,footer .g>div>a{display:inline-block;padding:4px 0;text-decoration:none}footer a:hover{color:#ff8a80}footer .ad{color:#c9c7c0;margin-top:14px}.cp{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px;margin-top:clamp(56px,7vw,110px);font-size:.9rem;color:#a9a7a0}
@media(prefers-reduced-motion:no-preference){.hero h1,.hero .cta{animation:cu 1s var(--e) both}.hero .cta{animation-delay:.25s}@keyframes cu{from{clip-path:inset(-20% 100% -20% 0)}to{clip-path:inset(-20% -5% -20% 0)}}@supports(animation-timeline:view()){.sa .st>img,.cr img,.nw .f{animation:rv both linear;animation-timeline:view();animation-range:entry 0% entry 70%}@keyframes rv{from{clip-path:inset(22% 0 0 0)}to{clip-path:inset(0)}}}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
@media(max-width:1020px){.mb{display:grid;place-items:center;width:48px;height:48px;margin-right:-12px;padding:0;border:0;background:none;color:inherit;cursor:pointer}.mb i{position:relative;width:24px;height:10px}.mb i:before,.mb i:after{content:"";position:absolute;inset:0 0 auto;height:2px;background:currentColor;transition:transform .3s,top .3s}.mb i:after{top:8px}.mb[aria-expanded=true] i:before{top:4px;transform:rotate(45deg)}.mb[aria-expanded=true] i:after{top:4px;transform:rotate(-45deg)}
.hd{grid-template-columns:1fr auto auto;gap:12px}.hd>.btn{min-height:44px;padding:8px 16px}nav{position:absolute;inset:100% 0 auto;background:#fff;color:#030303;height:calc(100vh - var(--h));height:calc(100dvh - var(--h));overflow:auto;padding:12px var(--g) 40px;display:none}nav.on{display:block}.nl{overflow:hidden}nav ul{display:block}nav li{border-bottom:1px solid var(--line)}nav a{height:auto;padding:16px 0;font:600 2.1rem/1 SairaC,Arial,sans-serif;text-transform:uppercase}nav a:after{display:none}nav [aria-current]{color:var(--red)}
html:not(.js) nav{display:block;position:static;height:auto}html:not(.js) .mb{display:none}
.nu,.rf{grid-template-columns:1fr 1fr}.sp li{grid-column:span 6}.sh .f,.sh>div:last-child,.qa>div:first-child,.qa>div:last-child{grid-column:1/-1}footer .g{grid-template-columns:1fr 1fr}footer .g>div:last-child{grid-column:1/-1}}
@media(max-width:760px){:root{--g:16px;--h:68px}.lo,.lo img{width:128px}.hero .wrap{padding-top:0;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:28px}.hero:after{background:linear-gradient(#0009,#0000 26%),linear-gradient(0deg,#000a,#0000 60%)}.hero .cta .btn{flex:1}.in>div:first-child,.in>.lead,.sa .st>div,.sa .st>img{grid-column:1/-1}.in>.lead{order:-1}.pb .t{grid-column:1/9}.pb div:last-child{grid-column:9/13}.sa .st>div{gap:32px}.grid2,.nw{grid-template-columns:1fr}.fb{align-items:flex-end;min-height:88vh;padding:48px 0}.fb>img{object-position:62% 50%}.fb:after{background:linear-gradient(0deg,#000d,#0000 80%)}.pl h2{grid-column:1/-1}.pl .i{grid-column:1/-1;justify-items:start}.pl p{grid-column:1/-1}.cr{gap:var(--g) 8px}.ph1{height:62vh;height:62svh;min-height:380px}}
@media(max-width:480px){.sp li{grid-column:1/-1}.rf li{padding-bottom:22px}}
"""

NAV = [
    ("/urunler/", "Ürünler"),
    ("/hangi-su-yapici/", "Model seçimi"),
    ("/servis-bakim/", "Servis"),
    ("/bolgeler/", "Bölgeler"),
    ("/rehber/", "Rehber"),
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
        "cap": "Tek / çift membran",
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
        "Fiyat; kapasiteye, elektrik tipine ve montaj koşullarına göre değişir. Teknenizin bilgilerini teklif formuna yazın, en kısa sürede size özel teklif gönderelim.",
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
<p>Tekne tipi ve boyu, kişi sayısı, jeneratör olup olmadığı, montaj için ayrılan yer ve teknenin bulunduğu marina. Bu bilgilerle size en kısa sürede net bir teklif hazırlıyoruz.</p>""",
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


# Overall size in mm, from FSM's technical drawings (width, height).
SIZE = {"nemo": (830, 400), "shark": (1260, 420), "octopus": (805, 450), "whale": (1260, 420), "poseidon": (820, 430)}
WA = f"https://wa.me/{BIZ['whatsapp']}?text={escape('Merhaba, su yapıcı hakkında bilgi almak istiyorum.')}"


def short_name(p):
    return p["name"].replace("FSM ", "")


def profile(p, eager=False):
    """Side profile cut from the technical drawing, sized by the device's real width."""
    w, h = webp_size(os.path.join(OUT, "img", f"v3-{p['slug']}-900.webp"))
    load = "" if eager else ' loading="lazy" decoding="async"'
    return f'<img src="/img/v3-{p["slug"]}-900.webp" alt="{p["name"]} su yapıcının önden görünüşü" width="{w}" height="{h}"{load}>'


def lineup(skip=None):
    items = "".join(
        f'<a href="/urunler/{p["slug"]}/" style="--w:{SIZE[p["slug"]][0]}"><span class="b">{profile(p)}</span><h3>{short_name(p)}</h3><p>{p["cap"]}<br>{p["fit"]}</p></a>'
        for p in PRODUCTS
        if p["slug"] != skip
    )
    return f"""<div class="wrap pb"><div class="t"><i></i></div><div><button type="button" aria-label="Önceki modeller" disabled></button><button type="button" aria-label="Sonraki modeller"></button></div></div>
<div class="ln-up" tabindex="0" role="region" aria-label="FSM modelleri">{items}</div>
<script>(function(d){{var g=d.querySelector('.ln-up'),b=d.querySelectorAll('.pb button'),t=d.querySelector('.pb .t'),i=t.firstChild,rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function u(){{var m=g.scrollWidth-g.clientWidth,r=m>1?g.scrollLeft/m:0,v=Math.max(.12,Math.min(1,g.clientWidth/g.scrollWidth));i.style.width=v*100+'%';i.style.transform='translateX('+r*t.clientWidth*(1-v)+'px)';b[0].disabled=r<.01;b[1].disabled=m<2||r>.99}}
b.forEach(function(x,n){{x.onclick=function(){{g.scrollBy({{left:(n?1:-1)*g.clientWidth*.6,behavior:rm?'auto':'smooth'}})}}}});g.addEventListener('scroll',u,{{passive:true}});addEventListener('resize',u);addEventListener('load',u);u()}})(document)</script>"""


PAGES = []


def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": SITE + "/#org",
        "name": BIZ["name"],
        "url": SITE + "/",
        "logo": SITE + "/img/logo-480.webp",
        "image": SITE + "/img/hero-bg-1600.webp",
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


def photo(p):
    """Beyaz zeminli ürün fotoğrafı. /img bir yıl önbellekte kaldığı için yeni dosya adı kullanılır."""
    new = f"p-{p['slug']}-beyaz"
    return new if os.path.exists(os.path.join(OUT, "img", f"{new}-640.webp")) else f"p-{p['slug']}"


def webp_size(path):
    """Return (width, height) of a WebP file using only its header."""
    with open(path, "rb") as f:
        d = f.read(40)
    kind = d[12:16]
    if kind == b"VP8X":
        return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
    if kind == b"VP8 ":
        return int.from_bytes(d[26:28], "little") & 0x3FFF, int.from_bytes(d[28:30], "little") & 0x3FFF
    b = int.from_bytes(d[21:25], "little")
    return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1


def img(name, alt, big=None, eager=False, sizes="(max-width:820px) 100vw, 560px", cls=""):
    base = 800 if os.path.exists(os.path.join(OUT, "img", f"{name}-800.webp")) else 640
    ww, hh = webp_size(os.path.join(OUT, "img", f"{name}-{base}.webp"))
    if big is None:
        for cand in (1600, 1200, 1194, 1060):
            if os.path.exists(os.path.join(OUT, "img", f"{name}-{cand}.webp")):
                big = cand
                break
    srcset = f' srcset="/img/{name}-{base}.webp {base}w, /img/{name}-{big}.webp {big}w" sizes="{sizes}"' if big else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="/img/{name}-{base}.webp"{srcset} alt="{escape(alt)}" width="{ww}" height="{hh}" {load}>'



def quote_btn(model=""):
    q = f"?model={model}" if model else ""
    return f'<a class="btn" href="/teklif-al/{q}">Teklif al</a>'


def home():
    news = "".join(
        f'<a href="/rehber/{g["slug"]}/"><div class="f">{img(n, a, sizes="(max-width:760px) 100vw, 33vw")}</div><h3>{g["title"]}</h3></a>'
        for g, (n, a) in zip(
            (GUIDES[0], GUIDES[1], GUIDES[3]),
            (
                ("v2-kontrol", "FSM su yapıcının basınç göstergeleri"),
                ("v2-g4", "FSM su yapıcının ön paneli"),
                ("v2-g3", "FSM su yapıcının ön filtreleri"),
            ),
        )
    )
    return f"""<section class="hero"><picture><source media="(max-width:760px)" srcset="/img/v3-deniz-800.webp"><img src="/img/v3-deniz-1600.webp" alt="" width="1600" height="900" fetchpriority="high"></picture>
<video muted loop playsinline preload="none" data-src="/img/v3-deniz.mp4" aria-hidden="true" tabindex="-1"></video>
<div class="wrap"><h1>Denizin ortasında kendi suyunuz</h1><div class="cta"><a class="btn" href="/teklif-al/">Teklif al</a><a class="btn wh" href="/urunler/">Modellerimiz</a></div></div></section>
<section class="lu"><div class="wrap in"><div><p>Küçük yelkenliden gemiye beş seri. Saatte 50 litreden 1.500 litreye kadar içme suyu. Fiyatı teknenize göre hazırlıyoruz.</p><a class="btn" href="/hangi-su-yapici/">Modelimi bul</a></div>
<p class="lead">Yat, gulet ve tekneler için sessiz su yapıcı üretiyoruz. Marinaya bağlı kalmak istemeyenler için.</p></div>
<h2 class="sr">Modeller</h2>{lineup()}</section>
<section class="sa"><div class="wrap st"><div><h2>Suyunuz bitti diye dönmeyin</h2><div><p>Koyda istediğiniz kadar kalın. FSM deniz suyunu içme suyuna çevirir; duşta ve mutfakta suyu kısmazsınız.</p><p>Pompalar ve kasa ayrı titreşim takozlarına oturur. Cihaz durduğunda kendini tatlı suyla yıkar.</p><img class="hk" src="/img/v3-halka.svg" alt="" width="44" height="42" loading="lazy"></div></div>
{img('v3-yat', 'Marinada bağlı beyaz motoryat', sizes='(max-width:760px) 100vw, 42vw')}</div></section>
<section class="fb"><img src="/img/v2-hero2-1600.webp" srcset="/img/v2-hero2-800.webp 800w, /img/v2-hero2-1600.webp 1600w" sizes="100vw" alt="Teknede çalışan FSM su yapıcı paneli, mavi başlatma ışığı yanıyor" width="1600" height="900" loading="lazy" decoding="async">
<div class="wrap"><h2>Türkiye'de üretim, İtalyan pompa</h2><p>Annovi Reverberi ve Tellarini pompa, FilmTec membran, AISI 316 paslanmaz hatlar. Her cihazı İstanbul Ümraniye'de üretiyoruz.</p><div class="cta"><a class="btn" href="/hakkimizda/">FSM'yi tanıyın</a></div></div></section>
<section><div class="wrap"><h2>Tuz denize, su tankınıza</h2><dl class="nu" style="margin-top:clamp(36px,4vw,64px)"><div><dt>Kapasite</dt><dd>50-1.500<small>L/saat</small></dd></div><div><dt>Çalışma basıncı</dt><dd>55-60<small>bar</small></dd></div><div><dt>Tuz giderimi</dt><dd>%99+</dd></div><div><dt>Mekanik garanti</dt><dd>3<small>yıl</small></dd></div></dl>
<ol class="sp"><li><b>Filtrele</b><p>20 ve 5 mikron ön filtreler kumu ve partikülleri tutar.</p></li><li><b>Basınçla</b><p>Pompa suyu 55-60 bara çıkarır.</p></li><li><b>Arıt</b><p>Membran tuzu ve mikroorganizmaları ayırır.</p></li><li><b>Yıka</b><p>Her durdurmada otomatik ters yıkama; içeride tuzlu su kalmaz.</p></li></ol></div></section>
<section style="padding-top:0"><div class="wrap"><h2 class="xl">İşçilik</h2><p style="max-width:48ch">Göstergeler ön panelde, bağlantılar paslanmaz çelikten. Her parça tuzlu suya ve titreşime göre seçilir.</p>
<div class="cr">{img('v2-pompa', 'FSM su yapıcının yüksek basınç bağlantıları ve vanaları', sizes='50vw')}{img('v2-motor', 'FSM su yapıcının kasa içindeki elektrik motoru', sizes='50vw')}
<video muted loop playsinline preload="none" poster="/img/basinc-poster.webp" width="960" height="540" aria-label="FSM su yapıcının basınç göstergesi çalışırken" data-src="/img/basinc.mp4"></video></div></div></section>
<section class="sa"><div class="wrap"><h2>FSM kullanan teknelerden</h2><ul class="rf" style="margin-top:clamp(32px,4vw,56px)">{''.join(f'<li>{escape(x)}</li>' for x in REFERENCES)}</ul></div></section>
<section><div class="wrap"><div class="top"><h2>Su yapıcı rehberi</h2><a class="btn ln" href="/rehber/">Tüm yazılar</a></div><div class="nw">{news}</div></div></section>
<section style="padding-top:0"><div class="wrap qa"><div><h2>Merak ettikleriniz</h2><p>Aklınızdaki soruyu WhatsApp'tan yazın ya da arayın: <a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></p><div class="cta"><a class="btn" href="/teklif-al/">Teklif al</a><a class="btn alt" href="{WA}" rel="noopener">WhatsApp</a></div></div>
<div>{''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FAQ[:5])}<p style="margin-top:24px"><a href="/sss/">Tüm sorular</a></p></div></div></section>"""


def product_list():
    rows = "".join(
        f'<li><a href="/urunler/{p["slug"]}/"><h2>{short_name(p)}</h2><span class="i" style="--w:{SIZE[p["slug"]][0]}">{profile(p)}</span><p><b>{p["cap"]}</b>{p["short"]}</p></a></li>'
        for p in PRODUCTS
    )
    return f'<section><div class="wrap"><h1>Modeller</h1><p class="lead" style="max-width:44ch">Beş seri, 50 L/saatten 1.500 L/saate kadar kapasite. Hepsi aynı İtalyan bileşenlerle üretilir.</p><ul class="pl">{rows}</ul></div></section>'


def product(p):
    w, h = SIZE[p["slug"]]
    cap = p["cap"].replace(" L/saat", "<small>L/saat</small>")
    name = short_name(p)
    return f"""<section class="ph1"><div><h1{' class="lg"' if len(name) > 5 else ''}><span class="sr">FSM </span>{name}</h1><p>{p['short']}</p></div></section>
<section class="sx"><div class="wrap"><h2>Teknik bilgiler <span>{name}</span></h2><div class="pf" style="--w:{w}"><div class="b">{profile(p, True)}</div></div>
<dl class="nu"><div><dt>Kapasite</dt><dd>{cap}</dd></div><div><dt>Enerji</dt><dd>{p['power']}</dd></div><div><dt>Genişlik</dt><dd>{w}<small>mm</small></dd></div><div><dt>Yükseklik</dt><dd>{h}<small>mm</small></dd></div></dl>
<p class="note">Ölçüler kapasiteye göre değişebilir. Mekanik aksamda 3 yıl garanti.</p></div></section>
<section class="sa"><div class="wrap sh"><div class="f">{img(photo(p), p['name'] + ' su yapıcı', sizes='(max-width:1020px) 100vw, 58vw')}</div><div><h2>{p['fit']} için</h2><p>{p['body']}</p><div class="cta"><a class="btn" href="/teklif-al/?model={p['slug']}">Teklif al</a><a class="btn alt" href="/hangi-su-yapici/">Kapasite hesapla</a></div></div></div></section>
<section><div class="wrap qa"><div><h2>Her parçası denize göre seçildi</h2></div><div><ul class="ticks" style="margin:0">{''.join(f'<li>{x}</li>' for x in COMMON_FEATURES)}</ul></div></div></section>
<section class="lu"><div class="wrap"><h2>Diğer modeller</h2></div>{lineup(p['slug'])}</section>"""


def page(path, title, desc, body, schema=None, crumbs=None, lang="tr"):
    """Write one full HTML page to public/<path>index.html."""
    canonical = SITE + path
    dark = path == "/" or bool(re.fullmatch(r"/urunler/[a-z]+/", path))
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
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    bc = ""
    if crumbs and not dark:
        links = "".join(f' / <a href="{u}">{escape(n)}</a>' for u, n in crumbs[:-1])
        bc = f'<div class="wrap bc"><a href="/">Ana sayfa</a>{links} / {escape(crumbs[-1][1])}</div>'
    nav = "".join(f'<li><a href="{u}"{" aria-current=page" if path.startswith(u) else ""}>{n}</a></li>' for u, n in NAV)
    preload = '<link rel="preload" as="image" href="/img/v3-deniz-1600.webp" media="(min-width:761px)"><link rel="preload" as="image" href="/img/v3-deniz-800.webp" media="(max-width:760px)">' if path == "/" else ""
    index = '<meta name="robots" content="noindex">' if path == "/404/" else f'<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="tr" href="{canonical}"><link rel="alternate" hreflang="x-default" href="{canonical}">'
    html = f"""<!doctype html><!-- {NOTICE} --><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
{index}<meta name="author" content="Mehmet KURU Dev"><meta name="copyright" content="© {date.today().year} Mehmet KURU Dev, FSM Watermakers">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}/img/g-yat-1200.webp"><meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="{'#0b1211' if dark else '#ffffff'}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/saira-condensed-600-latin.woff2" as="font" type="font/woff2" crossorigin>{preload}<style>{CSS.strip()}</style>{ld}</head><body{' class="dk"' if dark else ''}>
<a class="skip" href="#main">İçeriğe geç</a>
<header><div class="wrap hd"><a class="lo" href="/" aria-label="FSM Watermakers ana sayfa"><img class="d" src="/img/logo-480.webp" alt="FSM Watermakers" width="150" height="44"><img class="w" src="/img/logo-light-480.webp" alt="" width="150" height="44"></a>
<nav id="nav" aria-label="Ana menü"><ul>{nav}</ul></nav><a class="btn" href="/teklif-al/">Teklif al</a><button class="mb" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menü"><i></i></button></div></header>
<script>(function(d){{d.documentElement.classList.add('js');var h=d.querySelector('header'),b=d.querySelector('.mb'),n=d.getElementById('nav'),t=function(o){{n.classList.toggle('on',o);b.setAttribute('aria-expanded',o);d.body.classList.toggle('nl',o)}},s=function(){{h.classList.toggle('sc',scrollY>40)}};
b.onclick=function(){{t(!n.classList.contains('on'))}};d.addEventListener('keydown',function(e){{if(e.key=='Escape'&&n.classList.contains('on')){{t(false);b.focus()}}}});addEventListener('scroll',s,{{passive:true}});s();
addEventListener('load',function(){{var c=navigator.connection;if(matchMedia('(prefers-reduced-motion: reduce)').matches||(c&&c.saveData)||!('IntersectionObserver'in window))return;d.querySelectorAll('video[data-src]').forEach(function(v){{new IntersectionObserver(function(e){{if(e[0].isIntersecting){{if(!v.src)v.src=v.dataset.src;v.play().then(function(){{v.classList.add('on')}}).catch(function(){{}})}}else v.pause()}}).observe(v)}})}})}})(document)</script>
{bc}<main id="main">{body}</main>
<footer><div class="wrap"><img class="wm" src="/img/v3-fsm.svg" alt="FSM Watermakers" width="1843" height="194" loading="lazy"><div class="g">
<div><strong>Modeller</strong><ul>{''.join(f'<li><a href="/urunler/{p["slug"]}/">{short_name(p)}</a></li>' for p in PRODUCTS)}</ul></div>
<div><strong>FSM</strong><ul><li><a href="/hakkimizda/">Hakkımızda</a></li><li><a href="/servis-bakim/">Servis ve bakım</a></li><li><a href="/bayi-ol/">Bayi ol</a></li></ul></div>
<div><strong>Bilgi</strong><ul><li><a href="/hangi-su-yapici/">Model seçimi</a></li><li><a href="/rehber/">Rehber</a></li><li><a href="/sss/">Sık sorulanlar</a></li></ul></div>
<div><strong>Bölgeler</strong><ul>{''.join(f'<li><a href="/bolgeler/{r["slug"]}/">{r["name"]}</a></li>' for r in REGIONS)}</ul></div>
<div><strong>İletişim</strong><ul><li><a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></li><li><a href="{WA}" rel="noopener">WhatsApp</a></li><li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li></ul><div class="ad">{BIZ['street']}<br>{BIZ['district']} / {BIZ['city']}</div></div>
</div><div class="cp"><span>© {date.today().year} FSM Watermakers. Tüm hakları saklıdır.</span><span>Tasarım ve kod © {date.today().year} Mehmet KURU Dev. İzinsiz kopyalanamaz.</span></div></div></footer>
</body></html>"""
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    PAGES.append(path)


def build():
    os.makedirs(OUT, exist_ok=True)
    cards = "".join(
        f"""<a class="card pc" href="/urunler/{p['slug']}/" style="text-decoration:none;color:inherit"><div class="ph{' ct' if p['slug'] in ('nemo','whale') or photo(p).endswith('-beyaz') else ''}">{img(photo(p), p['name'] + ' su yapıcı', sizes='(max-width:520px) 100vw, (max-width:900px) 50vw, 380px')}</div>
<div class="bd"><span class="pill">{p['cap']}</span><h3>{p['name']}</h3><p>{p['short']}</p><span class="more" style="color:var(--blue);font-weight:700">İncele →</span></div></a>"""
        for p in PRODUCTS
    )
    page(
        "/",
        "Tekne Su Yapıcı ve Watermaker | Sessiz Deniz Suyu Arıtma | FSM",
        "FSM Watermakers: yat, gulet ve tekneler için sessiz su yapıcı. Deniz suyunu saatte 50-1.500 litre içme suyuna çevirir. İtalyan pompa, 3 yıl garanti. Teklif alın.",
        home(),
    )

    # Products list
    rows = "".join(
        f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>"
        for a, b, c, d in CAPACITY_TABLE
    )
    body = product_list() + f"""<section class="tint"><div class="wrap"><h2>Kapasite tablosu</h2><div class="tbl"><table><thead><tr><th>Model</th><th>Kapasite</th><th>Enerji</th><th>Uygun tekne</th></tr></thead><tbody>{rows}</tbody></table></div>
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
        body = product(p)
        schema = {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": p["name"] + " su yapıcı (watermaker)",
            "brand": {"@type": "Brand", "name": "FSM Watermakers"},
            "image": f"{SITE}/img/{photo(p)}-1200.webp",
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
<p class="lead">Teknenizin bilgilerini yazın, size özel teklifi en kısa sürede gönderelim. Form WhatsApp veya e-posta ile bize iletilir.</p>
<form id="q"><label>Adınız<input name="ad" required autocomplete="name"></label>
<label>Telefon<input name="tel" type="tel" required autocomplete="tel"></label>
<label>Model<select name="model"><option value="">Emin değilim, önerin</option>{opts}<option value="dc">12 V DC model</option><option value="kara">Kara tesisi</option></select></label>
<label>Tekne tipi ve boyu<input name="tekne" placeholder="Örn. 48 ft motoryat"></label>
<label>Kişi sayısı<input name="kisi" type="number" min="1" inputmode="numeric"></label>
<label>Jeneratör<select name="jen"><option>Var</option><option>Yok</option></select></label>
<label>Bulunduğu yer / marina<input name="yer" placeholder="Örn. Yalıkavak Marina"></label>
<label>Notunuz<textarea name="not"></textarea></label>
<div class="cta"><button class="btn wa" type="submit" name="via" value="wa">WhatsApp ile gönder</button><button class="btn alt" type="submit" name="via" value="mail">E-posta ile gönder</button></div></form></div>
<div><div class="rounded">{img('g-panel', 'Teknede kurulu FSM su yapıcı paneli')}</div><p class="note">Telefon: <a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></p></div></div></section>
<script>(function(){{var f=document.getElementById('q'),p=new URLSearchParams(location.search).get('model');if(p)f.model.value=p;var via='wa';
f.querySelectorAll('button').forEach(function(b){{b.addEventListener('click',function(){{via=b.value}})}});
f.addEventListener('submit',function(e){{e.preventDefault();var d=new FormData(f),t='Teklif talebi\\n';
[['ad','Ad'],['tel','Telefon'],['model','Model'],['tekne','Tekne'],['kisi','Kişi'],['jen','Jeneratör'],['yer','Yer'],['not','Not']].forEach(function(x){{var v=d.get(x[0]);if(v)t+=x[1]+': '+v+'\\n'}});
location.href=via==='wa'?'https://wa.me/{BIZ['whatsapp']}?text='+encodeURIComponent(t):'mailto:{BIZ['email']}?subject='+encodeURIComponent('Su yapıcı teklif talebi')+'&body='+encodeURIComponent(t);}});}})();</script>"""
    page(
        "/teklif-al/",
        "Su Yapıcı Teklif Al | FSM Watermakers",
        "Tekneniz için su yapıcı teklifi alın. Tekne boyu, kişi sayısı ve marinayı yazın; size özel teklifi en kısa sürede gönderelim.",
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
<div class="rounded">{img('g-pompa', 'FSM atölyesinde test edilen su yapıcı')}</div></div></section>"""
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
        f'<section><div class="wrap"><h1>Hizmet bölgelerimiz</h1><p class="lead">Denizin olduğu her yerdeyiz.</p><h2 class="sr">Bölgeler</h2><div class="cards">{rc}</div></div></section>',
        crumbs=[("/bolgeler/", "Bölgeler")],
    )
    for r in REGIONS:
        body = f"""<section><div class="wrap grid2"><div><h1>{r['name']} su yapıcı satış ve servis</h1>
<p class="lead">{r['text']}</p><h2>Hizmet verdiğimiz yerler</h2><p>{r['marinas']}</p>
<ul class="ticks"><li>Yeni su yapıcı satışı ve kurulum</li><li>Bakım, kışlama ve membran değişimi</li><li>Diğer marka cihazlara servis</li></ul>
<div class="cta">{quote_btn()}<a class="btn wa" href="https://wa.me/{BIZ['whatsapp']}?text={escape('Merhaba, ' + r['name'] + ' bölgesindeyim, su yapıcı hakkında bilgi almak istiyorum.')}">WhatsApp</a></div></div>
<div><div class="rounded">{img('g-yat' if r['slug'] in ('bodrum', 'gocek-fethiye', 'marmaris', 'kibris') else 'g-panel', r['name'] + ' bölgesinde FSM su yapıcı kurulumu')}</div></div></div></section>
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
        f'<section><div class="wrap"><h1>Su yapıcı rehberi</h1><h2 class="sr">Yazılar</h2><div class="cards">{gc}</div></div></section>',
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
<h2>Referanslarımızdan bazıları</h2><div class="refs">{''.join(f'<span>{x}</span>' for x in REFERENCES)}</div>
<h2>İş ortaklarımız</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in PARTNERS)}</ul></div>
<div style="display:grid;gap:14px"><div class="rounded">{img('g-membran', 'FSM atölyesinde yüksek kapasiteli sistem')}</div><div class="rounded">{img('g-tektus', 'FSM start stop butonu ve basınç göstergesi')}</div></div></div></section>"""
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
            "/img/*\n  Cache-Control: public, max-age=31536000, immutable\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
        )
    with open(os.path.join(OUT, "_redirects"), "w") as f:
        f.write("/urunler/octobus/ /urunler/octopus/ 301\n" + "".join(f"/{v} / 301\n/{v}/urunler/octobus/ /urunler/octopus/ 301\n/{v}/* /:splat 301\n" for v in ("versiyon2", "versiyon3")))
    print(f"{len(PAGES)} pages built")


if __name__ == "__main__":
    build()

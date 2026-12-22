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
@font-face{font-family:Manrope;src:url(/fonts/manrope-latin.woff2) format("woff2");font-weight:200 800;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:Manrope;src:url(/fonts/manrope-latin-ext.woff2) format("woff2");font-weight:200 800;font-display:swap;unicode-range:U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F}
:root{--navy:#0a0a0a;--navy2:#141618;--blue:#bdd2ee;--cyan:#bdd2ee;--sky:#8fb2df;--pale:#16181b;--sea:#bdd2ee;--red:#f5f5f0;--ink:#f4f3ef;--mute:#aab3bd;--line:#2b2e32;--bg:#0a0a0a;--r:22px;--sh:none;--h:76px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:96px;-webkit-text-size-adjust:100%}
body{margin:0;font:400 17px/1.6 Manrope,system-ui,"Segoe UI",Arial,sans-serif;color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased;overflow-x:clip}
img,video,svg{max-width:100%}img,video{height:auto;display:block}
a{color:var(--blue);text-underline-offset:4px}
:focus-visible{outline:2px solid var(--blue);outline-offset:4px;border-radius:6px}
h1,h2,h3{font-weight:500;letter-spacing:-.04em;line-height:1.04;margin:0 0 .5em;text-wrap:balance}
h1{font-size:clamp(2.5rem,6vw,5rem)}h2{font-size:clamp(2.1rem,4.9vw,4.1rem)}h3{font-size:1.35rem;letter-spacing:-.025em;line-height:1.25}
p{margin:0 0 1em;text-wrap:pretty}
.wrap{width:min(1360px,100% - 48px);margin-inline:auto}
section{padding:clamp(72px,10vw,150px) 0}
.skip{position:absolute;left:-999px;top:8px;z-index:99;background:#fff;color:#000;padding:10px 16px;border-radius:8px}.skip:focus{left:8px}
.lead{font-size:clamp(1.08rem,1.5vw,1.28rem);line-height:1.55;color:#c9d0d7}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:12px 26px;border-radius:99px;background:#f5f5f0;color:#101114;font:600 1rem/1.2 inherit;font-family:inherit;text-decoration:none;border:1px solid #f5f5f0;cursor:pointer;transition:background .25s,color .25s,border-color .25s}
.btn:hover{background:var(--blue);border-color:var(--blue)}
.btn svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.btn.alt,.btn.ghost,.btn.wa,.btn.nv{background:transparent;color:var(--ink);border-color:#565a5f}
.btn.alt:hover,.btn.ghost:hover,.btn.wa:hover{background:#f5f5f0;color:#101114;border-color:#f5f5f0}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
header{position:sticky;top:0;z-index:50;background:#0a0a0ae6;backdrop-filter:blur(14px)}
.hd{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:var(--h);gap:16px}
.hd .lo{grid-column:2;grid-row:1}.hd .lo img{width:158px;height:auto}
.mb{grid-column:1;grid-row:1;justify-self:start;display:none;align-items:center;gap:12px;min-height:48px;padding:0;background:none;border:0;color:var(--ink);font:500 1rem inherit;font-family:inherit;cursor:pointer}
.js .mb{display:inline-flex}
.mb i{position:relative;width:26px;height:10px}.mb i:before,.mb i:after{content:"";position:absolute;left:0;right:0;height:1.5px;background:currentColor;transition:transform .3s,top .3s}.mb i:before{top:0}.mb i:after{top:8px}
.mb[aria-expanded=true] i:before{top:4px;transform:rotate(45deg)}.mb[aria-expanded=true] i:after{top:4px;transform:rotate(-45deg)}
.rt{grid-column:3;grid-row:1;justify-self:end;display:flex;align-items:center;gap:22px}.rt .te{color:var(--ink);text-decoration:none;font-weight:500;white-space:nowrap}.rt .te:hover{color:var(--blue)}.rt .btn{min-height:44px;padding:9px 22px;font-size:.95rem}
nav ul{list-style:none;margin:0;padding:0}
#nav{border-top:1px solid var(--line)}#nav ul{display:flex;flex-wrap:wrap;gap:4px 24px;padding:12px 24px}#nav a{color:var(--ink);text-decoration:none}
.js #nav{position:absolute;left:0;right:0;top:100%;height:calc(100vh - var(--h));height:calc(100dvh - var(--h));background:#0a0a0a;overflow:auto;visibility:hidden;opacity:0;transition:opacity .3s,visibility .3s}
.js #nav.on{visibility:visible;opacity:1}
.js #nav ul{display:block;width:min(1360px,100% - 48px);margin:auto;padding:22px 0 40px}
.js #nav li{border-bottom:1px solid var(--line)}
.js #nav li a{display:block;padding:clamp(12px,1.9vh,20px) 0;font-size:clamp(1.7rem,5.2vh,3.2rem);font-weight:500;letter-spacing:-.04em;line-height:1.1;transition:padding .3s,color .3s}
#nav li a:hover,#nav [aria-current]{color:var(--blue)}.js #nav li a:hover{padding-left:16px}
.nl{overflow:hidden}
.bc{padding:26px 0 0;font-size:.92rem;color:var(--mute)}.bc a{color:var(--mute)}
.ph-hero{padding-bottom:clamp(36px,5vw,64px)}.ph-hero h1{max-width:18ch}.bc+main section:first-child{padding-top:clamp(36px,5vw,72px)}
.eyebrow{color:var(--blue);font-weight:500;margin-bottom:14px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,6vw,96px);align-items:center}.grid2>*{min-width:0}
.rounded{border-radius:var(--r);width:100%}
.tint,.dark{background:#101214}.tight{padding-top:0}.center{text-align:center}.center .lead{max-width:60ch;margin-inline:auto}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:18px}
.card{background:#141618;border:1px solid var(--line);border-radius:var(--r);padding:28px;color:var(--ink);text-decoration:none;overflow:hidden;transition:border-color .3s,background .3s}
a.card:hover{border-color:#6a7683;background:#191c1f}.card p{color:var(--mute);margin-bottom:.6em}.card h3 a{color:inherit;text-decoration:none}
.pc{padding:0;display:flex;flex-direction:column}.ph{background:#fff;aspect-ratio:4/3;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover}.ph.ct img{object-fit:contain;padding:14px}
.bd{padding:24px 26px 28px}.pill{display:inline-block;border:1px solid #565a5f;border-radius:99px;padding:4px 13px;font-size:.88rem;color:var(--ink);margin-bottom:14px}.more{color:var(--blue);font-weight:600}
.ico{width:46px;height:46px;border-radius:50%;border:1px solid #565a5f;display:grid;place-items:center;margin-bottom:22px}.ico svg{width:21px;fill:none;stroke:var(--blue);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.tbl{overflow-x:auto}table{width:100%;border-collapse:collapse}caption{text-align:left}th,td{text-align:left;padding:16px 18px 16px 0;border-bottom:1px solid var(--line);vertical-align:top}th{font-weight:500;color:var(--mute)}td:first-child{font-weight:600}
.ticks{list-style:none;padding:0;margin:20px 0}.ticks li{padding:13px 0 13px 32px;border-bottom:1px solid var(--line);position:relative}.ticks li:before{content:"";position:absolute;left:4px;top:19px;width:13px;height:7px;border:solid var(--blue);border-width:0 0 1.8px 1.8px;transform:rotate(-45deg)}
.refs{display:flex;flex-wrap:wrap;gap:10px}.refs span{border:1px solid var(--line);border-radius:99px;padding:9px 18px;color:#d5dade}
.band{background:#141618;border:1px solid var(--line);border-radius:var(--r);padding:clamp(28px,4vw,56px)}
.note{color:var(--mute);font-size:.95rem}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
details{border-bottom:1px solid var(--line)}summary{list-style:none;cursor:pointer;padding:26px 52px 26px 0;position:relative;font-size:clamp(1.1rem,1.6vw,1.35rem);font-weight:500;letter-spacing:-.02em;line-height:1.35}summary::-webkit-details-marker{display:none}
summary:before,summary:after{content:"";position:absolute;right:6px;top:50%;width:16px;height:1.5px;background:var(--ink);transition:transform .3s}summary:after{transform:rotate(90deg)}details[open] summary:after{transform:none}details p{color:var(--mute);max-width:66ch;padding-bottom:12px}
form{display:grid;gap:18px}label{font-weight:500}input,select,textarea{width:100%;margin-top:8px;min-height:54px;padding:13px 18px;border-radius:14px;border:1px solid #565a5f;background:#141618;color:var(--ink);font:inherit}textarea{min-height:130px}input[type=radio],input[type=checkbox]{width:20px;min-height:20px;height:20px;margin:0 8px 0 0;accent-color:var(--blue);vertical-align:middle}::placeholder{color:#8d969f;opacity:1}
footer{border-top:1px solid var(--line);padding:72px 0 28px;font-size:.97rem;color:var(--mute)}footer .g{display:grid;grid-template-columns:1.7fr 1fr 1fr 1fr 1.5fr;gap:40px 32px}
footer .lg img{width:150px;height:auto;margin-bottom:12px}footer strong{color:var(--ink);font-weight:600}footer ul{list-style:none;margin:12px 0 0;padding:0}footer li{padding:3px 0}footer li a{color:var(--mute);text-decoration:none;display:inline-block;padding:3px 0}footer li a:hover{color:var(--ink)}
footer svg{width:18px;height:18px;flex:none;fill:none;stroke:var(--blue);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.ct li{display:flex;gap:10px;align-items:center;overflow-wrap:anywhere}.soc{display:flex;gap:10px;margin-top:20px}.soc a{width:46px;height:46px;border:1px solid #565a5f;border-radius:50%;display:grid;place-items:center}.soc a:hover{border-color:var(--blue)}
.cp{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px;margin-top:56px;padding-top:24px;border-top:1px solid var(--line);font-size:.9rem}
.fab{position:fixed;right:18px;bottom:18px;z-index:40;background:#141618!important;color:var(--ink)!important}.fab:hover{background:#f5f5f0!important;color:#101114!important}
.home header{background:linear-gradient(#0a0a0ad9,#0a0a0a00);backdrop-filter:none;transition:background .3s}.home header.sc,.home header:has(.on){background:#0a0a0af2}
.h0{position:relative;margin-top:calc(-1*var(--h));min-height:max(620px,100vh);min-height:max(620px,100svh);padding:0;display:flex;align-items:flex-end;isolation:isolate;overflow:hidden}
.h0 picture{position:absolute;inset:0 0 0 22%;z-index:-1}.h0 picture img{width:100%;height:100%;object-fit:cover;object-position:60% 40%}.h0 .rn{margin-right:clamp(0px,6vw - 20px,76px)}
.h0 picture:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0a0a0a 0,#0a0a0a66 16%,#0a0a0a00 38%),linear-gradient(0deg,#0a0a0a 0,#0a0a0a99 20%,#0a0a0a00 46%)}
.h0 .wrap{display:grid;grid-template-columns:1.25fr .8fr auto;gap:28px clamp(28px,4vw,72px);align-items:end;padding-bottom:clamp(28px,4.4vw,60px)}
.h0 h1{font-size:clamp(2.7rem,6.3vw,6.1rem);line-height:.98;margin:0;max-width:11ch}.h0 .lead{margin:0;color:#e1e5e8}.h0 .cta{margin-top:22px}
.rn{width:62px;height:62px;border-radius:50%;border:1px solid #7b8087;display:grid;place-items:center;color:var(--ink);flex:none;background:none;cursor:pointer;transition:background .3s,color .3s}.rn:hover{background:#f5f5f0;color:#101114}.rn svg{width:22px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.rn.d svg{transform:rotate(90deg)}.rn.l svg{transform:rotate(180deg)}.rn:disabled{opacity:.35;cursor:default;background:none;color:var(--ink)}
.st{position:relative;text-align:center;isolation:isolate}.st:before{content:"";position:absolute;left:50%;top:44%;width:min(900px,96vw);aspect-ratio:1.5;transform:translate(-50%,-50%);background:radial-gradient(closest-side,#36659f70,#36659f00);z-index:-1}
.st h2{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:clamp(18px,3.4vw,56px);font-size:clamp(2.3rem,6.6vw,6.2rem);margin-bottom:.55em}.st h2 span:first-child{text-align:right}.st h2 span:last-child{text-align:left}.st h2 img{width:clamp(130px,17vw,250px);aspect-ratio:3/4;object-fit:cover;border-radius:var(--r)}.st .lead{max-width:56ch;margin-inline:auto}
.sp{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(32px,6vw,110px)}.sp>*{min-width:0}.sk{position:sticky;top:120px;align-self:start}.sk .lead{max-width:36ch}
.rows{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}.rows li{border-bottom:1px solid var(--line)}.rows a,.rows .r{display:grid;grid-template-columns:1.1fr .9fr 28px;gap:4px 20px;align-items:center;padding:25px 0;color:var(--ink);text-decoration:none;transition:padding .35s,color .3s}.rows a:hover{padding-left:16px;color:var(--blue)}.rows b{font-weight:500;font-size:clamp(1.6rem,3vw,2.5rem);letter-spacing:-.035em;line-height:1.1}.rows small{grid-column:1/3;font-size:1rem;color:var(--mute)}.rows span{font-size:1.08rem;text-align:right}.rows svg{width:24px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.lt{background:#fff;color:#101114;text-align:center;overflow:hidden;padding-bottom:clamp(56px,7vw,100px)}.lt a:not(.btn){color:#101114}.lt .im{position:relative;isolation:isolate;display:grid;place-items:center}.lt .im svg{position:absolute;inset:0;width:100%;height:100%;z-index:-1;overflow:visible}.lt text{font:800 330px Manrope,Arial,sans-serif;letter-spacing:-.04em;fill:none;stroke:#b8c3d0;stroke-width:1.5}.lt img{width:min(520px,72vw);mix-blend-mode:multiply}.lt h2{margin:26px 0 .3em}.lt p{color:#4b535c;max-width:48ch;margin:0 auto 1.4em}.lt .btn{background:#101114;color:#fff;border-color:#101114}.lt .btn:hover{background:#2c4f80}
.tl{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:28px}.fe{margin:34px 0 0}.fe div{border-top:1px solid var(--line);padding:20px 0;display:grid;grid-template-columns:.8fr 1.2fr;gap:6px 20px}.fe dt{font-weight:500;font-size:1.2rem;letter-spacing:-.02em}.fe dd{margin:0;color:var(--mute)}
.tw{display:grid;grid-template-columns:1fr 1fr;gap:20px}.tw figure{margin:0;position:relative;border-radius:28px;overflow:hidden;isolation:isolate}.tw img{width:100%;aspect-ratio:4/5;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}.tw figure:hover img{transform:scale(1.035)}.tw figure:after{content:"";position:absolute;inset:40% 0 0;background:linear-gradient(#0a0a0a00,#0a0a0ae6)}.tw figcaption{position:absolute;z-index:1;left:clamp(20px,3vw,44px);right:clamp(20px,3vw,44px);bottom:clamp(20px,3vw,40px)}.tw h3{font-size:clamp(1.6rem,3.2vw,2.8rem);letter-spacing:-.04em;line-height:1.05;margin-bottom:.35em}.tw p{margin:0;color:#dfe3e6;max-width:38ch}
.vd{padding-top:0}.vd video{width:100%;aspect-ratio:16/9;max-height:84vh;object-fit:cover;border-radius:28px;background:#141618}.vd .hh{display:grid;grid-template-columns:1.2fr .8fr;gap:24px 72px;align-items:end;margin-bottom:44px}.vd .hh>*{margin:0}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin-top:40px;list-style:none;padding:0}.step{border-top:1px solid #565a5f;padding-top:20px}.step p{color:var(--mute);margin:0}
.gx{overflow:hidden}.gh{display:flex;justify-content:space-between;align-items:end;gap:24px;margin-bottom:40px}.gh h2{margin:0}.gh div{display:none;gap:10px}.js .gh div{display:flex}
.gl{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding-inline:max(24px,(100vw - 1360px)/2);scroll-padding-inline:max(24px,(100vw - 1360px)/2)}.gl::-webkit-scrollbar{display:none}.gl figure{margin:0;flex:0 0 min(78vw,410px);scroll-snap-align:start}.gl img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:var(--r)}.gl figcaption{padding-top:14px;color:#d5dade}
.pg{height:1px;background:#3a3e43;margin-top:36px}.pg i{display:block;height:3px;margin-top:-1px;width:25%;background:var(--ink)}
.tb{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;padding:4px;margin:40px -4px 0}.tb button{flex:none;min-height:50px;padding:10px 22px;border-radius:99px;border:1px solid #565a5f;background:none;color:var(--ink);font:500 1rem Manrope,Arial,sans-serif;cursor:pointer}.tb button[aria-selected=true]{background:#f5f5f0;color:#101114;border-color:#f5f5f0}
.tp{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:24px 40px;align-items:end;border-top:1px solid var(--line);margin-top:34px;padding-top:34px}.tp[hidden]{display:none}.tp .n{font-size:clamp(4.4rem,14vw,12.5rem);font-weight:500;letter-spacing:-.065em;line-height:.86}.tp .n small{font-size:.17em;letter-spacing:-.02em;margin-left:.35em;color:var(--mute)}.tp div:not(.n){font-size:clamp(1.15rem,1.9vw,1.6rem);letter-spacing:-.02em;line-height:1.3}.tp div b{display:block;font-weight:400;font-size:1rem;letter-spacing:0;color:var(--mute);margin-bottom:6px}
.mq{overflow:hidden;border-block:1px solid var(--line);padding:38px 0}.mq h2{font-size:1.05rem;font-weight:500;letter-spacing:0;color:var(--mute);text-align:center;margin-bottom:26px}.mq>div{display:flex;width:max-content;animation:mq 46s linear infinite}.mq:hover>div{animation-play-state:paused}.mq ul{display:flex;list-style:none;margin:0;padding:0}.mq li{padding-right:clamp(40px,5vw,84px);font-size:clamp(1.4rem,2.6vw,2.2rem);font-weight:500;letter-spacing:-.035em;white-space:nowrap;color:#d5dade}@keyframes mq{to{transform:translateX(-50%)}}
.bn{padding:0}.bn img{width:100%;height:clamp(300px,52vw,760px);object-fit:cover}
.co h2{font-size:clamp(2.4rem,6.6vw,6rem);max-width:15ch}.co .rows{margin-top:clamp(36px,5vw,72px)}.co .rows a,.co .rows .r{grid-template-columns:.7fr 1.3fr 28px}.co .rows span{text-align:left;color:var(--mute)}.co .rows b{font-size:clamp(1.15rem,2.5vw,2rem);overflow-wrap:anywhere}
@media(prefers-reduced-motion:no-preference){@supports(animation-timeline:view()){.rv{animation:rv both ease-out;animation-timeline:view();animation-range:entry 0% entry 60%}@keyframes rv{from{opacity:.15;transform:translateY(44px)}}}.h0 picture img{animation:zo 2.4s cubic-bezier(.2,.7,.2,1) both}@keyframes zo{from{transform:scale(1.05)}}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}.mq>div{flex-wrap:wrap;width:auto}.mq ul{flex-wrap:wrap;padding-inline:24px;row-gap:10px}.mq ul+ul{display:none}}
@media(max-width:980px){.sp,.vd .hh,.tw.o{grid-template-columns:1fr}.sk{position:static}.steps{grid-template-columns:1fr 1fr}footer .g{grid-template-columns:1fr 1fr}footer .g>div:first-child,footer .ct{grid-column:1/-1}.h0 .wrap{grid-template-columns:1fr auto}.h0 h1{grid-column:1/-1}.rt .te{display:none}}
@media(max-width:720px){body{font-size:16px}.wrap,.js #nav ul{width:calc(100% - 40px)}:root{--h:68px}.hd .lo img{width:128px}.mb span{display:none}.mb{min-width:48px}.rt .btn{padding:9px 16px;min-height:42px}.grid2,.tw{grid-template-columns:1fr}.h0 picture{inset:0 0 34% 0}.h0 picture img{object-position:50% 50%}.h0 picture:after{background:linear-gradient(0deg,#0a0a0a 0,#0a0a0a80 18%,#0a0a0a00 42%),linear-gradient(180deg,#0a0a0a99 0,#0a0a0a00 22%)}.h0 .wrap{grid-template-columns:1fr}.h0 .rn{display:none}.st h2{grid-template-columns:1fr;gap:20px;justify-items:center}.st h2 span:first-child,.st h2 span:last-child{text-align:center}.st h2 img{width:190px}.tp{grid-template-columns:1fr 1fr}.tp .n{grid-column:1/-1}.rows a,.rows .r{grid-template-columns:1fr auto 24px;padding:20px 0}.co .rows a,.co .rows .r{grid-template-columns:1fr 24px}.co .rows span{grid-column:1/-1}.co .rows b{grid-column:1}.fe div{grid-template-columns:1fr}.gl{padding-inline:20px;scroll-padding-inline:20px}.lt text{font-size:400px}.fab{right:14px;bottom:14px}.vd video{aspect-ratio:4/5;border-radius:22px}}
@media(max-width:420px){.steps{grid-template-columns:1fr}}

.js .home .fab,.js.home .fab{transition:opacity .25s,visibility .25s}.top0 .fab{opacity:0;visibility:hidden}"""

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
    nav = "".join(f'<li><a href="{u}"{" aria-current=page" if path.startswith(u) else ""}>{n}</a></li>' for u, n in NAV)
    html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="tr" href="{canonical}"><link rel="alternate" hreflang="x-default" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}/img/g-yat-1200.webp"><meta property="og:locale" content="tr_TR">
<meta name="theme-color" content="#0a0a0a"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin><style>{CSS.strip()}</style>{ld}</head><body{" class=home" if path == "/" else ""}>
<a class="skip" href="#main">İçeriğe geç</a>
<header><div class="wrap hd"><button class="mb" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menü"><i></i><span>Menü</span></button>
<a class="lo" href="/" aria-label="FSM Watermakers ana sayfa"><img src="/img/logo-light-480.webp" alt="FSM Watermakers" width="158" height="46"></a>
<div class="rt"><a class="te" href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a><a class="btn" href="/teklif-al/">Teklif al</a></div></div>
<nav id="nav" aria-label="Ana menü"><ul>{nav}</ul></nav></header>
<script>(function(d){{d.documentElement.classList.add('js');var b=d.querySelector('.mb'),n=d.getElementById('nav'),t=function(o){{n.classList.toggle('on',o);b.setAttribute('aria-expanded',o);d.body.classList.toggle('nl',o)}};b.onclick=function(){{t(!n.classList.contains('on'))}};d.addEventListener('keydown',function(e){{if(e.key=='Escape'&&n.classList.contains('on')){{t(false);b.focus()}}}})}})(document)</script>
{bc}<main id="main">{body}</main>
{FOOT_CTA if path == "/" else ""}<footer><div class="wrap g">
<div><span class="lg"><img src="/img/logo-light-480.webp" alt="FSM Watermakers" width="150" height="44" loading="lazy"></span><br>Tekne ve yatlar için sessiz su yapıcı sistemleri. Türkiye'de üretim, İtalyan pompa ve bileşenler.
<div class="soc"><a href="https://wa.me/{BIZ['whatsapp']}" rel="noopener" aria-label="WhatsApp ile yazın">{UI['chat']}</a><a href="tel:{BIZ['phone']}" aria-label="Telefonla arayın">{UI['phone']}</a><a href="mailto:{BIZ['email']}" aria-label="E-posta gönderin">{UI['mail']}</a></div></div>
<div><strong>Ürünler</strong><ul>{''.join(f'<li><a href="/urunler/{p["slug"]}/">{p["name"]}</a></li>' for p in PRODUCTS)}</ul></div>
<div><strong>Bölgeler</strong><ul>{''.join(f'<li><a href="/bolgeler/{r["slug"]}/">{r["name"]}</a></li>' for r in REGIONS)}</ul></div>
<div><strong>Kurumsal</strong><ul><li><a href="/hakkimizda/">Hakkımızda</a></li><li><a href="/servis-bakim/">Servis ve bakım</a></li><li><a href="/rehber/">Rehber</a></li><li><a href="/sss/">Sık sorulanlar</a></li><li><a href="/bayi-ol/">Bayi ol</a></li><li><a href="/teklif-al/">Teklif al</a></li></ul></div>
<div class="ct"><strong>İletişim</strong><ul><li>{UI['phone']}<a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></li><li>{UI['mail']}<a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li><li>{UI['pin']}<span>{BIZ['street']}, {BIZ['district']} / {BIZ['city']}</span></li></ul></div>
</div><div class="wrap"><div class="cp"><span>© {date.today().year} FSM Watermakers. Tüm hakları saklıdır.</span><span>Deniz suyundan içme suyu</span></div></div></footer>
<a class="btn wa fab" href="https://wa.me/{BIZ['whatsapp']}?text={escape('Merhaba, su yapıcı hakkında bilgi almak istiyorum.')}" rel="noopener">WhatsApp</a>
</body></html>"""
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    PAGES.append(path)


UI = {
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-7.5 7-13a7 7 0 0 0-14 0c0 5.500 7 13 7 13z"/><circle cx="12" cy="9" r="2.5"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.300-4A8 8 0 1 1 8.500 19z"/><path d="M8.500 11.500h7M8.500 14h4"/></svg>',
    "flag": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16M14 6l6 6-6 6"/></svg>',
    "people": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3.500"/><path d="M2.500 20a6.500 6.500 0 0 1 13 0M16 4.800a3.500 3.500 0 0 1 0 6.400M18 14.500a6.500 6.500 0 0 1 3.500 5.500"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 5 14h6l-1 8 8-12h-6z"/></svg>',
}

FOOT_CTA = f"""<section class="bn"><img src="/img/v2-band2-800.webp" srcset="/img/v2-band2-800.webp 800w, /img/v2-band2-1600.webp 1600w" sizes="100vw" alt="Karanlıkta çalışan FSM su yapıcı paneli" width="800" height="343" loading="lazy" decoding="async"></section>
<section class="co"><div class="wrap"><h2>Tekneniz için doğru su yapıcıyı birlikte seçelim</h2><p class="lead">Tekne boyunu ve kişi sayısını yazın, size özel teklifi hazırlayalım.</p>
<ul class="rows"><li><a href="tel:{BIZ['phone']}"><span>Telefon</span><b>{BIZ['phone_display']}</b>{UI['arrow']}</a></li><li><a href="https://wa.me/{BIZ['whatsapp']}" rel="noopener"><span>WhatsApp</span><b>Hemen yazın</b>{UI['arrow']}</a></li><li><a href="mailto:{BIZ['email']}"><span>E-posta</span><b>{BIZ['email']}</b>{UI['arrow']}</a></li><li><div class="r"><span>Adres</span><b>{BIZ['street']}, {BIZ['district']} / {BIZ['city']}</b></div></li></ul>
<div class="cta" style="margin-top:44px"><a class="btn" href="/teklif-al/">Teklif al</a></div></div></section>"""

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



ICONS = {
    "quiet": '<svg viewBox="0 0 24 24"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="m22 9-6 6M16 9l6 6"/></svg>',
    "auto": '<svg viewBox="0 0 24 24"><path d="M21 12a9 9 0 1 1-3-6.7L21 8"/><path d="M21 3v5h-5"/></svg>',
    "italy": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 1 7 7c0 5-7 13-7 13S5 14 5 9a7 7 0 0 1 7-7z"/><circle cx="12" cy="9" r="2.5"/></svg>',
    "service": '<svg viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
    "drop": '<svg viewBox="0 0 24 24"><path d="M12 2.7S5 10 5 15a7 7 0 0 0 14 0c0-5-7-12.3-7-12.3z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
}


def icon(k):
    return f'<div class="ico" aria-hidden="true">{ICONS[k]}</div>'


def quote_btn(model=""):
    q = f"?model={model}" if model else ""
    return f'<a class="btn" href="/teklif-al/{q}">Teklif al</a>'


def build():
    os.makedirs(OUT, exist_ok=True)
    cards = "".join(
        f"""<a class="card pc" href="/urunler/{p['slug']}/" style="text-decoration:none;color:inherit"><div class="ph{' ct' if p['slug'] in ('nemo','whale') else ''}">{img('p-' + p['slug'], p['name'] + ' su yapıcı', sizes='(max-width:520px) 100vw, (max-width:900px) 50vw, 380px')}</div>
<div class="bd"><span class="pill">{p['cap']}</span><h3>{p['name']}</h3><p>{p['short']}</p><span class="more" style="color:var(--blue);font-weight:700">İncele →</span></div></a>"""
        for p in PRODUCTS
    )
    # Home (Versiyon 2: koyu, sinematik)
    hero_img = """<picture><source media="(max-width:720px)" srcset="/img/v2-herom2-800.webp" width="800" height="1000"><img src="/img/v2-hero2-1600.webp" srcset="/img/v2-hero2-800.webp 800w, /img/v2-hero2-1600.webp 1600w" sizes="78vw" alt="Teknede çalışan FSM su yapıcı paneli, mavi başlatma ışığı yanıyor" width="1600" height="900" fetchpriority="high"></picture>"""
    model_rows = "".join(
        f'<li><a href="/urunler/{p["slug"]}/"><b>{p["name"].replace("FSM ", "")}</b><span>{p["cap"]}</span>{UI["arrow"]}<small>{p["fit"]}</small></a></li>'
        for p in PRODUCTS
    )
    fit = [CAPACITY_TABLE[i] for i in (0, 1, 2, 4, 6, 9)]
    tabs = "".join(
        f'<button type="button" role="tab" id="t{i}" aria-controls="k{i}" aria-selected="{"true" if i == 2 else "false"}"{"" if i == 2 else " tabindex=-1"}>{escape(r[3].split(", ")[1].capitalize() if i == 4 else r[3].split(",")[0])}</button>'
        for i, r in enumerate(fit)
    )
    panels = "".join(
        f'<div class="tp" role="tabpanel" id="k{i}" aria-labelledby="t{i}"><div class="n">{r[1].replace(" L/saat", "")}<small>L/saat</small></div><div><b>Model</b>{r[0]}</div><div><b>Enerji</b>{r[2]}</div></div>'
        for i, r in enumerate(fit)
    )
    gallery = "".join(
        f'<figure>{img(n, a, sizes="(max-width:520px) 78vw, 410px")}<figcaption>{c}</figcaption></figure>'
        for n, a, c in (
            ("v2-g2", "Tekneye monte edilmiş FSM kontrol paneli ve çelik membran gövdesi", "Panel ve membran gövdesi"),
            ("v2-g1", "Makine dairesine kurulmuş FSM su yapıcı", "Makine dairesinde FSM"),
            ("v2-g4", "FSM su yapıcının beyaz ön paneli ve göstergeleri", "Göstergeler tek panelde"),
            ("v2-g3", "FSM su yapıcının mavi ön filtreleri", "Ön filtre grubu"),
            ("v2-g5", "Denizin üzerinde asma köprü", "Teknede bir servis günü"),
        )
    )
    ref_list = "".join(f"<li>{escape(x)}</li>" for x in REFERENCES)
    home = f"""<section class="h0">{hero_img}<div class="wrap">
<h1>Denizin ortasında kendi içme suyunuz</h1>
<div><p class="lead">Yat, gulet ve tekneler için sessiz su yapıcı. Kendini yıkar, sizi marinaya bağlamaz.</p>
<div class="cta"><a class="btn" href="/teklif-al/">Teklif al</a><a class="btn alt" href="/urunler/">Modelleri incele</a></div></div>
<a class="rn d" href="#modeller" aria-label="Modellere in">{UI['arrow']}</a></div></section>
<section class="st"><div class="wrap rv"><h2><span>Deniz suyu girer,</span>{img('v2-kontrol', 'FSM su yapıcının basınç göstergeleri ve mavi ayar düğmesi', sizes='250px')}<span>içme suyu çıkar.</span></h2>
<p class="lead">FSM su yapıcılar deniz suyunu saatte 50 litreden 1.500 litreye kadar içme suyuna çevirir. İtalyan pompa, FilmTec membran ve mekanik aksamda 3 yıl garanti.</p></div></section>
<section id="modeller" style="padding-top:0"><div class="wrap sp"><div class="sk"><h2>Her tekneye bir FSM</h2><p class="lead">Küçük yelkenliden gemiye beş seri. Fiyatı teknenize göre hazırlıyoruz.</p><div class="cta"><a class="btn" href="/hangi-su-yapici/">Modelimi bul</a></div></div>
<ul class="rows">{model_rows}</ul></div></section>
<section class="lt"><div class="wrap"><div class="im"><svg viewBox="0 0 1300 420" aria-hidden="true"><text x="650" y="330" text-anchor="middle">NEMO</text></svg>{img('p-nemo', 'FSM Nemo su yapıcı', sizes='(max-width:720px) 72vw, 520px')}</div>
<h2>FSM Nemo</h2><p>Kompakt, sessiz ve küçük teknelere sığar. Saatte 100 litre içme suyu.</p><a class="btn" href="/urunler/nemo/">Nemo'yu incele</a></div></section>
<section><div class="wrap grid2"><div><h2>Tekneyi zaten aldınız. Eksik olan su.</h2>
<dl class="fe"><div><dt>Sessiz</dt><dd>Pompalar ve kasa ayrı titreşim takozlarına oturur.</dd></div><div><dt>Kendini yıkar</dt><dd>Durduğunda sistemi otomatik tatlı suyla temizler.</dd></div><div><dt>İtalyan pompa</dt><dd>Annovi Reverberi ve Tellarini, FilmTec membran.</dd></div><div><dt>Yakında servis</dt><dd>Bodrum'dan Kıbrıs'a, İstanbul'dan Karadeniz'e.</dd></div></dl></div>
<div class="rv">{img('v2-pompa', 'FSM su yapıcının yüksek basınç bağlantıları ve vanaları', sizes='(max-width:720px) 100vw, 640px', cls='tl')}</div></div></section>
<section style="padding-top:0"><div class="wrap tw">
<figure class="rv">{img('v2-valf', 'FSM su yapıcının basınç ayar düğmesi, yakın çekim', sizes='(max-width:720px) 100vw, 670px')}<figcaption><h3>Basınç elinizin altında</h3><p>Ayar düğmesi ve göstergeler ön panelde, tek bakışta görünür.</p></figcaption></figure>
<figure class="rv">{img('v2-motor', 'FSM su yapıcının kasa içindeki elektrik motoru', sizes='(max-width:720px) 100vw, 670px')}<figcaption><h3>Titreşim kasada kalır</h3><p>Takozlar hem kasada hem pompaların altındadır.</p></figcaption></figure></div></section>
<section class="vd"><div class="wrap"><div class="hh"><h2>55 bar basınç, tek bir membran, tertemiz su</h2><p class="lead">Tuz denize döner, içme suyu tankınıza gider. <a href="/rehber/su-yapici-nedir/">Adım adım oku</a></p></div>
<video muted loop playsinline preload="none" poster="/img/basinc-poster.webp" width="960" height="540" aria-label="FSM su yapıcının basınç göstergesi çalışırken" data-src="/img/basinc.mp4"></video>
<ol class="steps"><li class="step"><h3>Filtrele</h3><p>20 ve 5 mikron ön filtreler kumu ve partikülleri tutar.</p></li><li class="step"><h3>Basınçla</h3><p>Annovi Reverberi pompa suyu 55-60 bara çıkarır.</p></li><li class="step"><h3>Arıt</h3><p>FilmTec membran tuzun %99'undan fazlasını ayırır.</p></li><li class="step"><h3>Yıka</h3><p>Her durdurmada otomatik ters yıkama; içeride tuzlu su kalmaz.</p></li></ol></div></section>
<section class="gx" style="padding-top:0"><div class="wrap gh"><h2>Teknelerde FSM</h2><div><button class="rn l" type="button" aria-label="Önceki fotoğraflar" disabled>{UI['arrow']}</button><button class="rn" type="button" aria-label="Sonraki fotoğraflar">{UI['arrow']}</button></div></div>
<div class="gl" tabindex="0" role="region" aria-label="Fotoğraf galerisi">{gallery}</div><div class="wrap"><div class="pg"><i></i></div></div></section>
<section style="padding-top:0"><div class="wrap"><h2>Teknenize kaç litre yeter?</h2><div class="tb" role="tablist" aria-label="Tekne tipi">{tabs}</div>{panels}
<div class="cta" style="margin-top:44px"><a class="btn" href="/hangi-su-yapici/">Üç soruda modelimi bul</a><a class="btn alt" href="/urunler/">Tüm kapasiteler</a></div></div></section>
<section class="mq"><h2>FSM kullanan teknelerden</h2><div><ul>{ref_list}</ul><ul aria-hidden="true">{ref_list}</ul></div></section>
<section><div class="wrap sp"><div class="sk"><h2>Kurulumdan kışlamaya yanınızdayız</h2><div class="cta"><a class="btn alt" href="/servis-bakim/">Servis ve bakım</a></div></div>
<dl class="fe" style="margin:0"><div><dt>Kurulum</dt><dd>Montaj ve devreye alma.</dd></div><div><dt>Bakım</dt><dd>Filtre ve membran değişimi, sezon öncesi kontrol.</dd></div><div><dt>Kışlama</dt><dd>Membran koruyucu solüsyonla doldurulur, sistem donmaya karşı korunur.</dd></div></dl></div></section>
<section style="padding-top:0"><div class="wrap sp"><div class="sk"><h2>Sık sorulanlar</h2><p><a href="/sss/">Tüm soruları gör</a></p></div><div style="border-top:1px solid var(--line)">{''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FAQ[:5])}</div></div></section>
<script>(function(d){{var tb=function(){{d.body.classList.toggle('top0',scrollY<innerHeight*.6)}};tb();addEventListener('scroll',tb,{{passive:true}});var q=function(s){{return d.querySelector(s)}},v=q('video[data-src]'),rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(v&&!rm&&'IntersectionObserver'in window){{var o=new IntersectionObserver(function(e){{if(e[0].isIntersecting){{v.src=v.dataset.src;v.play().catch(function(){{}});o.disconnect()}}}});o.observe(v)}}
var g=q('.gl'),b=d.querySelectorAll('.gh button'),p=q('.pg i'),u=function(){{var m=g.scrollWidth-g.clientWidth,r=m>0?g.scrollLeft/m:0;p.style.transform='translateX('+r*300+'%)';b[0].disabled=r<.01;b[1].disabled=r>.99}};
b.forEach(function(x,i){{x.onclick=function(){{g.scrollBy({{left:(i?1:-1)*428,behavior:rm?'auto':'smooth'}})}}}});g.addEventListener('scroll',u,{{passive:true}});
var t=[].slice.call(d.querySelectorAll('[role=tab]')),s=function(n,f){{t.forEach(function(x,i){{x.setAttribute('aria-selected',i==n);x.tabIndex=i==n?0:-1;d.getElementById('k'+i).hidden=i!=n}});if(f)t[n].focus()}};
t.forEach(function(x,i){{x.onclick=function(){{s(i)}};x.onkeydown=function(e){{var k=e.key=='ArrowRight'?1:e.key=='ArrowLeft'?-1:0;if(k){{e.preventDefault();s((i+k+t.length)%t.length,1)}}}}}});s(2);
var h=q('header'),c=function(){{h.classList.toggle('sc',scrollY>innerHeight*.6)}};addEventListener('scroll',c,{{passive:true}});c()}})(document)</script>"""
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
<h2 class="sr">Modeller</h2>
<div class="cards five" style="margin-top:30px">{cards}</div></div></section>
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
        body = f"""<section class="ph-hero"><div class="wrap grid2"><div class="rounded">{img('p-' + p['slug'], p['name'] + ' su yapıcı', eager=True)}</div><div>
<span class="eyebrow">FSM su yapıcı</span><h1>{p['name']}</h1><p class="lead">{p['short']}</p><p>{p['body']}</p>
<div class="tbl"><table><tbody><tr><th>Kapasite</th><td>{p['cap']}</td></tr><tr><th>Enerji</th><td>{p['power']}</td></tr><tr><th>Uygun tekne</th><td>{p['fit']}</td></tr><tr><th>Garanti</th><td>Mekanik aksamda 3 yıl</td></tr></tbody></table></div>
<div class="cta">{quote_btn(p['slug'])}<a class="btn alt" href="/hangi-su-yapici/">Kapasite hesapla</a></div></div></div></section>
<section><div class="wrap grid2"><div><span class="eyebrow">Teknik donanım</span><h2>Her parçası denize göre seçildi</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in COMMON_FEATURES)}</ul></div>
<div class="card">{img(p['img'], p['name'] + ' teknik çizim ve ölçüler')}<p class="note" style="margin:10px 0 0">Teknik çizim ve ölçüler (mm). Ölçüler kapasiteye göre değişebilir.</p></div></div></section>
<section class="tight"><div class="wrap"><div class="band"><div><h2>{p['name']} için teklif alın</h2><p>Teknenizin bilgilerini yazın, aynı gün size özel teklif gönderelim.</p></div>{quote_btn(p['slug'])}</div></div></section>"""
        schema = {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": p["name"] + " su yapıcı (watermaker)",
            "brand": {"@type": "Brand", "name": "FSM Watermakers"},
            "image": f"{SITE}/img/p-{p['slug']}-1200.webp",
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
<div><div class="rounded">{img('g-panel', 'Teknede kurulu FSM su yapıcı paneli')}</div><p class="note">Telefon: <a href="tel:{BIZ['phone']}">{BIZ['phone_display']}</a></p></div></div></section>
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
        f.write("/urunler/octobus/ /urunler/octopus/ 301\n")
    print(f"{len(PAGES)} pages built")


if __name__ == "__main__":
    build()

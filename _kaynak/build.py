# -*- coding: utf-8 -*-
"""Ankara Hurdacı — statik site üretici. Çalıştır: python -I _kaynak/build.py
Görseller isteğe bağlı: _kaynak/foto/ içine kapak.*, metal.*, toplama.*, logo.* konursa kullanılır."""
import html, json, shutil, sys
from pathlib import Path
from urllib.parse import quote

KAYNAK = Path(__file__).resolve().parent
KOK = KAYNAK.parent
sys.path.insert(0, str(KAYNAK))
from veri import FIRMA, HIZMETLER, ILCELER  # noqa: E402
from metin import HIZMET_METIN, ANA_SSS, ORTAK  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402

E = html.escape
ALAN = FIRMA["alan"].rstrip("/")
TEL, TELG = FIRMA["tel"], FIRMA["tel_goster"]
WA = f"https://wa.me/{FIRMA['wa']}?text={quote('Merhaba, hurda satmak istiyorum.')}"
KORU = {"_kaynak", ".git", ".gitignore", "README.md"}
SURUM = "1"
GEN = (480, 800, 1400)
FOTO = {}   # ad -> (w, h)
FOTO_ALT = {"insan": "Hurdacıların apartman önünde hurda teslim aldığı an", "kapak": "Türlerine göre ayrılmış metal hurdalar", "metal": "Bakır, pirinç, alüminyum ve kablo hurdaları",
            "toplama": "Evden ve iş yerinden toplanan hurdalar"}
LOGO = None


def gorseller():
    global LOGO
    kl = KAYNAK / "foto"
    hedef = KOK / "img"
    hedef.mkdir(exist_ok=True)
    if not kl.exists():
        return
    for ad in FOTO_ALT:
        bul = sorted(kl.glob(ad + ".*"))
        if not bul:
            continue
        im = ImageOps.exif_transpose(Image.open(bul[0])).convert("RGB")
        FOTO[ad] = im.size
        for g in GEN:
            k = im if im.width <= g else im.resize((g, round(im.height * g / im.width)), Image.LANCZOS)
            k.save(hedef / f"{ad}-{g}.webp", "WEBP", quality=78, method=6)
        if ad == "kapak":
            ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(hedef / "paylasim.jpg", "JPEG", quality=82)
    lg = kl / "logo.png"
    if lg.exists():
        im = Image.open(lg).convert("RGBA")
        k = im.resize((420, round(im.height * 420 / im.width)), Image.LANCZOS)
        k.save(hedef / "logo.webp", "WEBP", quality=92)
        k.save(hedef / "logo.png", optimize=True)
        LOGO = k.size
    sm = kl / "simge.png"
    if sm.exists():
        im = Image.open(sm).convert("RGBA")
        im.resize((180, 180), Image.LANCZOS).save(KOK / "apple-touch-icon.png", optimize=True)
        im.resize((48, 48), Image.LANCZOS).save(KOK / "favicon.png", optimize=True)


def resim(ad, sizes="(max-width: 800px) 100vw, 50vw", oncelik=False, alt=None):
    if ad not in FOTO:
        return ""
    w, h = FOTO[ad]
    gor, par = set(), []
    for g in GEN:
        if min(g, w) not in gor:
            gor.add(min(g, w)); par.append(f"/img/{ad}-{g}.webp {min(g, w)}w")
    yuk = 'fetchpriority="high"' if oncelik else 'loading="lazy"'
    return (f'<img src="/img/{ad}-800.webp" srcset="{", ".join(par)}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{E(FOTO_ALT[ad] if alt is None else alt)}" {yuk} decoding="async">')


# ---------------------------------------------------------------- ikonlar
I_TEL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'
I_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.9 2.9 4.6 4 1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>'
IKON = {
    "demir": '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="10" width="36" height="7" rx="1.5"/><rect x="6" y="21" width="36" height="7" rx="1.5" opacity=".75"/><rect x="6" y="32" width="36" height="7" rx="1.5" opacity=".5"/></svg>',
    "bakir": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 34c10 0 10-20 20-20h12" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><circle cx="40" cy="14" r="4"/></svg>',
    "aluminyum": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 8h32v32H8z" fill="none" stroke="currentColor" stroke-width="4"/><path d="M8 24h32M24 8v32" stroke="currentColor" stroke-width="3"/></svg>',
    "sari": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M10 18h18v-6h6v6h4v8h-4v10h-6V26H10z"/><circle cx="31" cy="9" r="3"/></svg>',
    "kablo": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 30c8 0 8-12 16-12s8 12 16 12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M38 26h6v8h-6z"/></svg>',
    "ev": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 22 24 8l18 14v18H6z" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><rect x="18" y="26" width="12" height="14"/></svg>',
}
KISA = {"demir": "Demir", "bakir": "Bakır", "aluminyum": "Alüminyum", "sari": "Sarı (Pirinç)", "kablo": "Kablo", "ev": "Ev & Şantiye"}
I_LOGO = '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4 8 13v9l16-9 16 9v-9z"/><path d="M8 26v9l16 9 16-9v-9l-16 9z" opacity=".7"/></svg>'


def cta(ek=""):
    return (f'<div class="ah-cta {ek}"><a class="ah-b ah-b--tel" href="tel:{TEL}">{I_TEL}<span>{TELG}</span></a>'
            f'<a class="ah-b ah-b--wa" href="{WA}" target="_blank" rel="noopener">{I_WA}<span>WhatsApp\'tan Fotoğraf Gönder</span></a></div>')


MENU = [("/", "Ana Sayfa"), ("/hurda-turleri/", "Hurda Türleri"), ("/hizmet-bolgeleri/", "İlçeler"),
        ("/hakkimizda/", "Hakkımızda"), ("/iletisim/", "İletişim")]


def logo_html(alt_sinif=""):
    if LOGO:
        return f'<a class="ah-logo ah-logo--img {alt_sinif}" href="/"><img src="/img/logo.webp" width="{LOGO[0]}" height="{LOGO[1]}" alt="{E(FIRMA["ad"])}"></a>'
    return f'<a class="ah-logo {alt_sinif}" href="/" aria-label="{E(FIRMA["ad"])} ana sayfa"><i>{I_LOGO}</i><span><b>Ankara</b> Hurdacı</span></a>'


def ust(aktif):
    ac = ' aria-current="page"'
    m = "".join(f'<a href="{u}"{ac if u == aktif else ""}>{a}</a>' for u, a in MENU)
    return f'''<header class="ah-ust"><div class="ah-k ah-ust-ic">{logo_html()}
<nav id="ah-menu" class="ah-menu">{m}</nav>
<a class="ah-ust-tel" href="tel:{TEL}">{I_TEL}<span>{TELG}</span></a>
<button class="ah-burger" aria-label="Menü" aria-expanded="false" aria-controls="ah-menu"><span></span><span></span></button>
</div></header>'''


def alt():
    hz = "".join(f'<li><a href="/{s}/">{E(a)}</a></li>' for s, a, *_ in HIZMETLER)
    il = "".join(f'<li><a href="/{s}-hurdaci/">{E(a)} Hurdacı</a></li>' for s, a, *_ in ILCELER)
    return f'''<footer class="ah-alt"><div class="ah-k ah-alt-grid">
<div>{logo_html("ah-logo--acik")}<p>Ankara'da evden, iş yerinden ve şantiyeden hurda alımı. Adresten alım, kapıda ödeme.</p>
<p class="ah-alt-tel"><a href="tel:{TEL}">{TELG}</a></p>
<p>{E(" & ".join(FIRMA["yetkililer"]))}</p></div>
<div><h2>Hurda Türleri</h2><ul>{hz}</ul></div><div><h2>İlçeler</h2><ul>{il}</ul></div></div>
<div class="ah-k ah-alt-son">© {E(FIRMA["ad"])} · Ankara</div></footer>
<div class="ah-mobil"><a href="tel:{TEL}">{I_TEL}<span>Hemen Ara</span></a><a class="ah-mobil-wa" href="{WA}" target="_blank" rel="noopener">{I_WA}<span>WhatsApp</span></a></div>'''


def gtm_body():
    g = FIRMA.get("gtm", "")
    return (f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={g}" height="0" width="0" '
            f'style="display:none;visibility:hidden"></iframe></noscript>') if g else ""


def gtag():
    g = FIRMA.get("gtm", "")
    if g:
        return ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
                f"(window,document,'script','dataLayer','{g}');</script>")
    ids = [i for i in FIRMA.get("gtag_ids", []) if i]
    if not ids:
        return ""
    aw, lt, lw = FIRMA.get("aw", ""), FIRMA.get("aw_tel", ""), FIRMA.get("aw_wa", "")
    conf = "".join(f"gtag('config','{i}');" for i in ids)
    d = ""
    if aw and (lt or lw):
        d = (f"document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';"
             f"var l=h.indexOf('tel:')===0?'{lt}':(h.indexOf('wa.me/')>-1?'{lw}':'');if(l)gtag('event','conversion',{{send_to:'{aw}/'+l,value:1,currency:'TRY'}});}});")
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={ids[0]}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());{conf}{d}</script>")


ISL = f"{ALAN}/#isletme"


def isletme():
    d = {"@type": ["LocalBusiness", "RecyclingCenter"], "@id": ISL, "name": FIRMA["ad"], "url": ALAN + "/",
         "telephone": TEL, "address": {"@type": "PostalAddress", "addressLocality": "Ankara", "addressRegion": "Ankara", "addressCountry": "TR"},
         "employee": [{"@type": "Person", "name": n} for n in FIRMA["yetkililer"]],
         "areaServed": [{"@type": "AdministrativeArea", "name": f"{a}, Ankara"} for _, a, *_ in ILCELER],
         "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": a, "url": f"{ALAN}/{s}/"}} for s, a, *_ in HIZMETLER]}
    if "kapak" in FOTO:
        d["image"] = f"{ALAN}/img/paylasim.jpg"
    if LOGO:
        d["logo"] = f"{ALAN}/img/logo.png"
    return d


def sss(lst):
    return "".join(f'<details class="ah-sss"><summary>{E(s)}</summary><p>{E(c)}</p></details>' for s, c in lst)


def sss_ld(lst):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in lst]}


def yol_html(yol):
    return '<nav class="ah-yol" aria-label="Sayfa yolu"><ol class="ah-k">' + "".join(
        f'<li><a href="{u}">{E(a)}</a></li>' if u else f'<li aria-current="page">{E(a)}</li>' for a, u in yol) + "</ol></nav>"


def yol_ld(yol, url):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": a, "item": ALAN + (u or url)} for i, (a, u) in enumerate(yol, 1)]}


SAYFA = []


def yaz(url, title, desc, govde, aktif="", ld=None, noindex=False):
    graf = json.dumps({"@context": "https://schema.org", "@graph": [isletme()] + (ld or [])}, ensure_ascii=False, separators=(",", ":"))
    og = f'<meta property="og:image" content="{ALAN}/img/paylasim.jpg">' if "kapak" in FOTO else ""
    rob = "noindex" if noindex else "index,follow,max-image-preview:large"
    s = f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{rob}">
<link rel="canonical" href="{ALAN}{url}"><meta name="theme-color" content="#0d3b36">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="{E(FIRMA['ad'])}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{ALAN}{url}">{og}
<meta name="geo.region" content="TR-06"><meta name="geo.placename" content="Ankara">
<link rel="icon" href="/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="preload" href="/fonts/bricolage-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/ah.css?v={SURUM}">
<script type="application/ld+json">{graf}</script>{gtag()}
</head><body>{gtm_body()}
{ust(aktif)}
<main>{govde}</main>
{alt()}
<script src="/ah.js?v={SURUM}" defer></script>
</body></html>'''
    h = KOK / url.strip("/") / "index.html" if url.endswith("/") else KOK / url.lstrip("/")
    h.parent.mkdir(parents=True, exist_ok=True)
    h.write_text(s, encoding="utf-8")
    if not noindex:
        SAYFA.append(url)


# ---------------------------------------------------------------- bloklar
def ust_bolum(h1, giris, etiket="", foto=None, buyuk=False):
    if "kapak" in FOTO:
        et = f'<p class="ah-etiket">{E(etiket)}</p>' if etiket else ""
        bg = f'<div class="ah-hero-bg">{resim("kapak", "100vw", True, alt="")}</div>'
        rozet = '<ul class="ah-rozet"><li>Kapıda ödeme</li><li>Adresten alım</li><li>Tüm metal türleri</li></ul>'
        sag = ""
        if buyuk and "insan" in FOTO:
            sag = (f'<figure class="ah-hero-kart">{resim("insan", "(max-width: 900px) 100vw, 520px", True)}'
                   '<div class="ah-hero-rozet"><b>Kapıda ödeme</b><span>Hurdanız adresinizden alınır</span></div><figcaption>Temsili görsel</figcaption></figure>')
        return f'''<section class="ah-hero{' ah-hero--buyuk' if buyuk else ''}">{bg}<div class="ah-k ah-hero-ic{' ah-hero-ic--iki' if sag else ''}"><div class="ah-hero-metin">{et}<h1>{E(h1)}</h1><p class="ah-lead">{E(giris)}</p>{cta()}{rozet}</div>{sag}</div></section>'''
    f = ""
    if foto:
        f = '<div class="ah-ikonlar">' + "".join(f'<a href="/{s}/">{IKON[i]}<span>{E(KISA[i])}</span></a>' for s, a, i, _ in HIZMETLER) + "</div>"
    et = f'<p class="ah-etiket">{E(etiket)}</p>' if etiket else ""
    return f'''<section class="ah-giris{' ah-giris--iki' if f else ''}"><div class="ah-k ah-giris-ic"><div>{et}<h1>{E(h1)}</h1><p class="ah-lead">{E(giris)}</p>{cta()}</div>{f}</div></section>'''


def ikon_serit():
    k = "".join(f'<a href="/{s}/"><i>{IKON[i]}</i><span>{E(KISA[i])}</span></a>' for s, a, i, _ in HIZMETLER)
    return f'<div class="ah-serit"><div class="ah-k"><nav class="ah-serit-ic" aria-label="Hurda türleri">{k}</nav></div></div>'


GUVEN = [("Kapıda ödeme", "Ödemeyi hurdayı teslim aldığımız anda, kapıda yapıyoruz.", '<path d="M3 6h18v12H3z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3"/><path d="M6 9h2M16 15h2" stroke="currentColor" stroke-width="2"/>'),
         ("Adresten alım", "Hurdanızı taşımanıza gerek yok; adresinize gelip alıyoruz.", '<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9" r="2.5"/>'),
         ("Fotoğrafla ön değerlendirme", "WhatsApp'tan fotoğraf gönderin, değerini baştan konuşalım.", '<rect x="3" y="7" width="18" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="13.5" r="3.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 7l2-3h4l2 3"/>'),
         ("Türüne göre değerlendirme", "Demir, bakır, alüminyum ve sarıyı ayrı ayrı değerlendiriyoruz.", '<path d="M4 6h16M4 12h16M4 18h16" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/>')]


def guven():
    k = "".join(f'<li><i><svg viewBox="0 0 24 24" aria-hidden="true">{ik}</svg></i><div><b>{E(a)}</b><span>{E(m)}</span></div></li>' for a, m, ik in GUVEN)
    return f'<div class="ah-guven-d"><div class="ah-k"><ul class="ah-guven">{k}</ul></div></div>'


def foto_bolum(foto, baslik, paragraflar, liste=None, ters=False, zemin=False):
    if foto not in FOTO:
        return ""
    l = ('<ul class="ah-tik">' + "".join(f"<li>{E(x)}</li>" for x in liste) + "</ul>") if liste else ""
    p = "".join(f"<p>{E(x)}</p>" for x in paragraflar)
    return (f'<section class="ah-bolum{" ah-bolum--zemin" if zemin else ""}"><div class="ah-k ah-fb{" ah-fb--ters" if ters else ""}">'
            f'<figure class="ah-fb-foto">{resim(foto, "(max-width: 900px) 100vw, 50vw")}<figcaption>Temsili görsel</figcaption></figure>'
            f'<div class="ah-fb-metin"><h2>{E(baslik)}</h2>{p}{l}{cta()}</div></div></section>')


def turler(baslik="Aldığımız hurdalar"):
    k = "".join(f'<a class="ah-tur" href="/{s}/"><i>{IKON[i]}</i><div><h3>{E(a)}</h3><p>{E(m)}</p></div></a>' for s, a, i, m in HIZMETLER)
    return f'<section class="ah-bolum"><div class="ah-k"><h2>{E(baslik)}</h2><div class="ah-turler">{k}</div></div></section>'


ADIM = [("Arayın veya fotoğraf gönderin", "Hurdanın türünü, yaklaşık miktarını ve adresinizi telefonda anlatın ya da WhatsApp'tan fotoğraf gönderin."),
        ("Değerini konuşalım", "Malzemeyi değerlendirip güncel değeri söylüyor, alım için uygun gün ve saati birlikte belirliyoruz."),
        ("Adresinizden alalım, kapıda ödeyelim", "Belirlenen zamanda adresinize gelip hurdayı yüklüyor, ödemeyi kapıda yapıyoruz.")]


def adimlar():
    k = "".join(f'<li><b>{i}</b><h3>{E(a)}</h3><p>{E(m)}</p></li>' for i, (a, m) in enumerate(ADIM, 1))
    return f'<section class="ah-bolum ah-bolum--zemin"><div class="ah-k"><h2>Nasıl çalışıyoruz?</h2><ol class="ah-adim">{k}</ol></div></section>'


def ilceler(haric=None, baslik="Hizmet verdiğimiz ilçeler"):
    k = "".join(f'<a href="/{s}-hurdaci/"><b>{E(a)}</b><small>{E(y)}</small></a>' for s, a, b, y, *_ in ILCELER if s != haric)
    return f'<section class="ah-bolum ah-bolum--koyu"><div class="ah-k"><h2>{E(baslik)}</h2><div class="ah-ilce">{k}</div></div></section>'


def bant(b="Hurdanız mı var? Hemen arayın.", m="Türünü ve miktarını söyleyin ya da fotoğraf gönderin; değerini konuşup adresinizden alalım."):
    return f'<section class="ah-bant"><div class="ah-k"><h2>{E(b)}</h2><p>{E(m)}</p>{cta("ah-cta--orta")}</div></section>'


def iki_kolon(metin, yan_baslik="Hemen ulaşın", yan_ek=""):
    return f'''<section class="ah-bolum"><div class="ah-k ah-iki"><article class="ah-metin">{metin}</article>
<aside class="ah-yan"><div class="ah-kutu ah-kutu--koyu"><h2>{E(yan_baslik)}</h2><p><a href="tel:{TEL}">{TELG}</a></p>{cta("ah-cta--dik")}</div>{yan_ek}</aside></div></section>'''


# ---------------------------------------------------------------- sayfalar
def ana():
    giris = ust_bolum("Ankara'da Adresinizden Hurda Alımı",
                      "Demir, bakır, alüminyum, sarı, kablo ve ev-iş yeri hurdalarınızı adresinizden alıyoruz. Arayın ya da fotoğraf gönderin, değerini konuşalım.",
                      "Çankaya · Yenimahalle · Keçiören · Çubuk · Pursaklar · Akyurt · Gölbaşı", "kapak", buyuk=True)
    b1 = foto_bolum("metal", "Hurdanın değerini ne belirler?", [
        "Hurda metaller türüne göre çok farklı değerlendirilir. Bakır ve sarı (pirinç), demire göre çok daha değerlidir; alüminyum ise ikisinin arasında yer alır. Aynı metalin temiz olması, içinde plastik, ahşap, cam ya da başka metal bulunmaması da değeri artırır.",
        "Hurda fiyatları piyasaya göre sık değiştiği için sitede sabit fiyat yayınlamıyoruz. Güncel değeri öğrenmenin en hızlı yolu bizi aramak ya da fotoğraf göndermek."],
        ["Metalleri türüne göre ayrı tutun", "Kabloları yakmayın, olduğu gibi bırakın", "Doğramalardan camı, bataryalardan plastiği ayırın", "Emin değilseniz fotoğraf gönderin, birlikte bakalım"])
    b2 = foto_bolum("toplama", "Evden, iş yerinden ve şantiyeden", [
        "Ankara Hurdacı olarak Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresinize gelip hurda alıyoruz. Çalışmayan beyaz eşya, kombi, klima ve kalorifer peteğinden metal mobilyaya kadar ev hurdalarını da değerlendiriyoruz.",
        "Kentsel dönüşüm, tadilat ve taşınma sırasında çıkan hurdaları çöpe ya da sokağa bırakmak yerine bizi arayın. Hurdanızı bir yere taşımanıza gerek yok; uygun gün ve saatte adresinize gelip alalım, ödemeyi de kapıda yapalım."],
        ["Beyaz eşya, kombi, klima, petek", "Ofis, dükkân ve depo boşaltma", "Şantiye demiri, profil ve kablo artıkları"], ters=True, zemin=True)
    g = (giris + guven() + turler() + b1 + adimlar() + b2 + ilceler()
         + f'<section class="ah-bolum"><div class="ah-k ah-metin ah-metin--orta"><h2>Sık sorulan sorular</h2>{sss(ANA_SSS)}</div></section>' + bant())
    yaz("/", "Ankara Hurdacı | Evden ve İş Yerinden Hurda Alımı — 0545 871 05 91",
        "Ankara hurdacı: Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresten hurda alımı, kapıda ödeme. Demir, bakır, alüminyum, kablo, ev hurdası.",
        g, "/", [sss_ld(ANA_SSS), {"@type": "WebSite", "url": ALAN + "/", "name": FIRMA["ad"], "inLanguage": "tr"}])


def turler_sayfa():
    yol = [("Ana Sayfa", "/"), ("Hurda Türleri", None)]
    m = ("<p>Ankara Hurdacı olarak metal hurdaları türlerine göre ayrı değerlendiriyoruz. Aşağıdaki sayfalarda her hurda türünü, değerini etkileyen etkenleri ve sık sorulan soruları bulabilirsiniz.</p>"
         "<p>Elinizdeki malzemenin hangi türe girdiğinden emin değilseniz fotoğraf gönderin, birlikte bakalım. Mıknatıs tutan parçalar genellikle demir-çeliktir; mıknatıs tutmayan kırmızımsı parçalar bakır, sarı tonlu olanlar pirinç, hafif ve gri olanlar ise çoğunlukla alüminyumdur.</p>")
    g = yol_html(yol) + ust_bolum("Aldığımız Hurda Türleri", "Demir, bakır, alüminyum, sarı (pirinç), kablo ile ev, iş yeri ve şantiye hurdaları.") \
        + f'<section class="ah-bolum"><div class="ah-k ah-metin ah-metin--orta">{m}</div></section>' + turler("Tüm hurda türleri") + adimlar() + bant()
    yaz("/hurda-turleri/", "Aldığımız Hurda Türleri | Ankara Hurdacı",
        "Ankara'da demir, bakır, alüminyum, sarı (pirinç), kablo, beyaz eşya, kombi ve şantiye hurdası alımı. 0545 871 05 91",
        g, "/hurda-turleri/", [yol_ld(yol, "/hurda-turleri/")])


def hizmet(s, ad, ik, kart):
    m = HIZMET_METIN[s]
    url = f"/{s}/"
    yol = [("Ana Sayfa", "/"), ("Hurda Türleri", "/hurda-turleri/"), (ad, None)]
    metin = "".join(f"<h2>{E(b)}</h2><p>{E(p)}</p>" for b, p in m["bolumler"] + ORTAK) + f"<h2>Sık sorulan sorular</h2>{sss(m['sss'])}"
    diger = "".join(f'<li><a href="/{x}/">{E(a)}</a></li>' for x, a, *_ in HIZMETLER if x != s)
    ilc = "".join(f'<a href="/{x}-hurdaci/">{E(a)}</a>' for x, a, *_ in ILCELER)
    hf = {"evden-isyerinden-hurda-alimi": "toplama", "hurda-demir-alimi": "kapak"}.get(s, "metal")
    yf = f'<figure class="ah-yan-foto">{resim(hf, "(max-width: 900px) 100vw, 310px")}<figcaption>Temsili görsel</figcaption></figure>' if hf in FOTO else ""
    yan = yf + f'<div class="ah-kutu"><h2>Diğer hurda türleri</h2><ul>{diger}</ul></div><div class="ah-kutu"><h2>İlçeler</h2><div class="ah-etiket-lst">{ilc}</div></div>'
    g = yol_html(yol) + ust_bolum(m["h1"], m["giris"], "Ankara Hurdacı") + iki_kolon(metin, yan_ek=yan) + adimlar() + bant()
    yaz(url, m["title"], m["desc"], g, "/hurda-turleri/",
        [yol_ld(yol, url), sss_ld(m["sss"]), {"@type": "Service", "name": m["h1"], "serviceType": ad, "provider": {"@id": ISL}, "areaServed": {"@type": "City", "name": "Ankara"}, "url": ALAN + url}])


def ilce(s, ad, bul, yon, yerler, par):
    url = f"/{s}-hurdaci/"
    yol = [("Ana Sayfa", "/"), ("İlçeler", "/hizmet-bolgeleri/"), (f"{ad} Hurdacı", None)]
    yer = ""
    if yerler:
        yer = (f"<h2>{E(ad)} semtleri ve mahalleleri</h2><p>{E(', '.join(yerler[:-1]))} ve {E(yerler[-1])} gibi {E(ad)} semt ve mahallelerinde evden, iş yerinden ve şantiyeden hurda alıyoruz. "
               f"Adresinizi ve hurdanın binadaki yerini söylemeniz yeterli.</p>")
    hz = "".join(f'<li><a href="/{x}/"><b>{E(a)}</b></a> — {E(k)}</li>' for x, a, i, k in HIZMETLER)
    S = [(f"{bul} hurdacı var mı?", f"Evet. {FIRMA['ad']} olarak {ad}'da adresinize gelip hurda alıyoruz. {TELG} numarasını arayabilirsiniz.".replace(f"{ad}'da", bul)),
         (f"{bul} hangi hurdaları alıyorsunuz?", "Demir, bakır, alüminyum, sarı (pirinç), kablo ile beyaz eşya, kombi, klima, iş yeri ve şantiye hurdalarını alıyoruz."),
         (f"{bul} hurda fiyatları ne kadar?", "Fiyatlar piyasaya, hurdanın türüne ve durumuna göre değişir. Fotoğraf gönderin ya da arayın; güncel değeri söyleyelim."),
         (f"{bul} evden hurda alıyor musunuz?", "Evet. Evinizden, bahçenizden, deponuzdan ya da iş yerinizden hurdaları alıyoruz.")]
    metin = f'''<h2>{E(bul)} hurda alımı</h2>
<p>{E(ad)} ve çevresinde ({E(yon)}) evden, iş yerinden ve şantiyeden demir, bakır, alüminyum, sarı, kablo ve ev eşyası hurdalarını adresinizden alıyoruz. Arayıp hurdanın türünü ve yaklaşık miktarını söylemeniz ya da WhatsApp'tan fotoğraf göndermeniz yeterli.</p>
<p>{E(par)}</p>{yer}
<h2>{E(bul)} aldığımız hurdalar</h2><ul class="ah-liste">{hz}</ul>
<h2>{E(bul)} alım nasıl yapılıyor?</h2>
<p>Önce hurdanın türünü, miktarını ve {E(ad)} içindeki adresi öğreniyoruz. Fotoğraf gönderirseniz malzemeyi daha doğru değerlendirip güncel değeri baştan söyleyebiliyoruz. Ardından alım için uygun gün ve saati birlikte belirliyor, belirlenen zamanda adresinize gelip hurdayı yüklüyor, ödemeyi kapıda yapıyoruz.</p>
<h2>Ev, site ve iş yerlerinde alım</h2>
<p>{E(bul)} apartman dairesi, müstakil ev, site deposu, dükkân, atölye ya da şantiye fark etmeksizin hurdanın bulunduğu yere geliyoruz. Site ve iş yerlerinde yönetimin ya da iş yeri sorumlusunun bilgilendirilmesi, aracın yanaşacağı noktanın önceden belirlenmesi alımın sorunsuz ve kısa sürede tamamlanmasını sağlar. Bodrum, çatı katı ya da depo gibi ulaşılması zor yerlerdeki hurdalar için de yükleme şeklini önceden konuşuyoruz.</p>
<h2>Hurdanızın değerini artırmak için</h2>
<p>Demir, bakır, alüminyum ve sarı gibi metalleri mümkünse ayrı tutun. Kabloları yakmayın, olduğu gibi bırakın. Doğramalardan camı, bataryalardan plastik parçaları ayırmak da değeri artırır. Ayırma imkânınız yoksa malzemeyi görerek hangi kısımların ayrı değerlendirilebileceğini size söylüyoruz.</p>
<h2>{E(ad)} hurdacı hakkında sık sorulanlar</h2>{sss(S)}'''
    g = yol_html(yol) + ust_bolum(f"{ad} Hurdacı: Adresten Hurda Alımı", f"{bul} demir, bakır, alüminyum, kablo ve ev-iş yeri hurdalarınızı adresinizden alıyoruz.", f"Ankara · {ad}") \
        + iki_kolon(metin, f"{ad} için hemen arayın") + ilceler(s, "Diğer ilçeler") + bant(f"{bul} hurdanız mı var?")
    yaz(url, f"{ad} Hurdacı | Adresten Hurda Alımı — Ankara Hurdacı",
        f"{ad} hurdacı: demir, bakır, alüminyum, kablo, beyaz eşya ve şantiye hurdası adresinizden alınır. Hemen arayın: {TELG}",
        g, "/hizmet-bolgeleri/", [yol_ld(yol, url), sss_ld(S), {"@type": "Service", "name": f"{ad} Hurda Alımı", "provider": {"@id": ISL}, "areaServed": {"@type": "AdministrativeArea", "name": f"{ad}, Ankara"}, "url": ALAN + url}])


def bolgeler():
    yol = [("Ana Sayfa", "/"), ("İlçeler", None)]
    lst = "".join(f'<li><a href="/{s}-hurdaci/"><b>{E(a)} Hurdacı</b></a><p>{E(p.split(". ")[0])}.</p></li>' for s, a, b, y, z, p in ILCELER)
    m = ("<h2>Ankara'da hurda alımı yaptığımız ilçeler</h2>"
         "<p>Ankara Hurdacı olarak Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresinize gelip hurda alıyoruz. Şehir merkezindeki Çankaya ve Keçiören'de daha çok ev, ofis ve tadilat hurdaları; Yenimahalle'de Ostim ve İvedik gibi sanayi bölgelerinden çıkan atölye hurdaları; Çubuk, Pursaklar ve Akyurt'ta şantiye, depo ve tarım aleti hurdaları; Gölbaşı'nda ise müstakil ev ve site hurdaları öne çıkıyor.</p>"
         "<p>Her ilçenin sayfasında o bölgeye özel bilgileri ve sık sorulan soruları bulabilirsiniz. Bulunduğunuz yeri ve hurdanın türünü söyleyin, alımı birlikte planlayalım.</p>")
    g = yol_html(yol) + ust_bolum("Hizmet Verdiğimiz İlçeler", "Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresten hurda alımı.") \
        + f'<section class="ah-bolum"><div class="ah-k ah-metin ah-metin--orta">{m}<ul class="ah-blist">{lst}</ul></div></section>' + bant()
    yaz("/hizmet-bolgeleri/", "Ankara Hurdacı Hizmet Bölgeleri | Çankaya, Yenimahalle, Keçiören ve Diğer İlçeler",
        "Ankara Hurdacı: Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresten hurda alımı. 0545 871 05 91",
        g, "/hizmet-bolgeleri/", [yol_ld(yol, "/hizmet-bolgeleri/")])


def hakkimizda():
    yol = [("Ana Sayfa", "/"), ("Hakkımızda", None)]
    y = " ve ".join(FIRMA["yetkililer"])
    m = f'''<h2>Ankara Hurdacı</h2>
<p>Ankara Hurdacı, Ankara'da evden, iş yerinden ve şantiyeden hurda alımı yapan bir işletmedir. İşletmeyi {E(y)} yürütüyor. Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresinize gelip hurda alıyoruz.</p>
<h2>Nasıl çalışıyoruz?</h2>
<p>Hurdanın türünü, miktarını ve adresinizi öğreniyor, mümkünse fotoğrafını görüyoruz. Malzemeyi değerlendirip güncel değeri baştan söylüyor, alımı uygun gün ve saate planlıyoruz. Metalleri türüne göre ayrı değerlendirdiğimiz için hurdanızı mümkünse ayrı tutmanızı öneriyoruz.</p>
<h2>Neden hurdanızı satmalısınız?</h2>
<p>Metal hurdalar geri dönüştürülerek yeniden üretime kazandırılabilir. Evde, bahçede ya da depoda yer kaplayan hurdaları elden çıkarmak hem alan açar hem de bu malzemelerin çöpe gitmesini önler.</p>
<h2>Bize ulaşın</h2>
<p>{E(TELG)} numarasından arayabilir ya da WhatsApp'tan fotoğraf gönderebilirsiniz.</p>'''
    g = yol_html(yol) + ust_bolum("Hakkımızda", "Ankara'da evden, iş yerinden ve şantiyeden hurda alımı.") + f'<section class="ah-bolum"><div class="ah-k ah-metin ah-metin--orta">{m}</div></section>' + bant()
    yaz("/hakkimizda/", "Hakkımızda | Ankara Hurdacı", f"Ankara Hurdacı: {y}. Ankara'da evden, iş yerinden ve şantiyeden hurda alımı.", g, "/hakkimizda/", [yol_ld(yol, "/hakkimizda/")])


def iletisim():
    yol = [("Ana Sayfa", "/"), ("İletişim", None)]
    m = f'''<div class="ah-il">
<a href="tel:{TEL}">{I_TEL}<span><small>Telefon</small><b>{TELG}</b></span></a>
<a class="ah-il-wa" href="{WA}" target="_blank" rel="noopener">{I_WA}<span><small>WhatsApp</small><b>Fotoğraf gönder</b></span></a></div>
<h2>Ararken hazır tutun</h2><ul class="ah-liste"><li>Hurdanın türü (demir, bakır, alüminyum, kablo, beyaz eşya…)</li><li>Yaklaşık miktarı</li><li>Adres ve hurdanın binadaki yeri</li><li>Mümkünse birkaç fotoğraf</li></ul>
<h2>Ödeme</h2><p>Hurdayı adresinizden teslim aldığımız anda ödemeyi kapıda yapıyoruz.</p>
<h2>Yetkililer</h2><p>{E(" & ".join(FIRMA["yetkililer"]))}</p>
<h2>Hizmet bölgesi</h2><p>Ankara: Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt, Gölbaşı.</p>'''
    g = yol_html(yol) + ust_bolum("İletişim", "Arayın ya da WhatsApp'tan fotoğraf gönderin.") + f'<section class="ah-bolum"><div class="ah-k ah-metin ah-metin--orta">{m}</div></section>'
    yaz("/iletisim/", "İletişim | Ankara Hurdacı — 0545 871 05 91", "Ankara Hurdacı iletişim: 0545 871 05 91, WhatsApp. Adresten hurda alımı.", g, "/iletisim/", [yol_ld(yol, "/iletisim/")])


def bulunamadi():
    yaz("/404.html", "Sayfa bulunamadı | Ankara Hurdacı", "Sayfa bulunamadı.",
        ust_bolum("Sayfa bulunamadı", "Aradığınız sayfa yok ya da taşınmış. Hurdanız varsa bizi hemen arayın.") + turler(), noindex=True)


def main():
    for p in KOK.iterdir():
        if p.name in KORU or p.name == "img":
            continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()
    gorseller()
    shutil.copy(KAYNAK / "ah.css", KOK / "ah.css")
    shutil.copy(KAYNAK / "ah.js", KOK / "ah.js")
    shutil.copytree(KAYNAK / "fonts", KOK / "fonts", dirs_exist_ok=True)
    (KOK / "favicon-eski.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="10" fill="#0d3b36"/>'
                                     '<path d="M24 8 10 16v7l14-8 14 8v-7z" fill="#e08a3c"/><path d="M10 27v7l14 8 14-8v-7l-14 8z" fill="#f2c38f"/></svg>', encoding="utf-8")
    ana(); turler_sayfa()
    for h in HIZMETLER:
        hizmet(*h)
    bolgeler()
    for i in ILCELER:
        ilce(*i)
    hakkimizda(); iletisim(); bulunamadi()
    (KOK / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                     + "".join(f"<url><loc>{ALAN}{u}</loc></url>" for u in SAYFA) + "</urlset>", encoding="utf-8")
    (KOK / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ALAN}/sitemap.xml\n", encoding="utf-8")
    (KOK / ".nojekyll").write_text("", encoding="utf-8")
    (KOK / "CNAME").write_text(ALAN.split("//", 1)[1] + "\n", encoding="utf-8")
    print(len(SAYFA), "sayfa")


if __name__ == "__main__":
    main()

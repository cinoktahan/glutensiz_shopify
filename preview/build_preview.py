#!/usr/bin/env python3
"""Glutensiz teması için bağımsız (CSS gömülü) statik önizleme üretir.
Liquid Shopify'a özgü olduğundan, section'ların render edilmiş HTML
karşılığı burada birebir aynı CSS sınıflarıyla taklit edilir."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = (ROOT / "assets" / "base.css").read_text(encoding="utf-8")

ROOT_VARS = """
:root{
  --color-primary:#3f7a52; --color-secondary:#2c5238; --color-accent:#e0a83c;
  --color-background:#faf7f0; --color-text:#27331f;
  --color-border:rgba(39,51,31,0.12); --page-width:1200px;
  --font-heading-family:'Assistant',sans-serif; --font-heading-weight:600;
  --font-body-family:'Assistant',sans-serif; --font-body-weight:400;
  --font-body-scale:1; --font-heading-scale:1.1;
}
"""

# Offline-güvenli ürün görseli: degrade + emoji
def tile(emoji, grad):
    return (f'<div class="product-card__media" style="display:flex;align-items:center;'
            f'justify-content:center;font-size:5rem;background:{grad};">{emoji}</div>')

PRODUCTS = [
    ("Glutensiz Karabuğday Unu", "Doğal Değirmen", "₺89,90", "₺119,90", "🌾", "linear-gradient(135deg,#e7d8b5,#cdb585)"),
    ("Glutensiz Yulaf Ezmesi", "Glutensiz", "₺64,90", None, "🥣", "linear-gradient(135deg,#efe6d2,#d8c9a3)"),
    ("Glutensiz Çikolatalı Kurabiye", "Tatlı Köşe", "₺54,90", "₺69,90", "🍪", "linear-gradient(135deg,#d9b98f,#b88a5c)"),
    ("Glutensiz Makarna", "Bella", "₺42,90", None, "🍝", "linear-gradient(135deg,#f0e3c8,#e0cfa3)"),
    ("Glutensiz Pizza Tabanı", "Forno", "₺74,90", None, "🍕", "linear-gradient(135deg,#ecd9b0,#d6b97e)"),
    ("Glutensiz Granola", "Sabah", "₺59,90", "₺79,90", "🥜", "linear-gradient(135deg,#e8d6b0,#cbb583)"),
    ("Glutensiz Ekmek", "Fırın", "₺49,90", None, "🍞", "linear-gradient(135deg,#e9dcc0,#d2bd91)"),
    ("Glutensiz Kek Karışımı", "Pastane", "₺67,90", None, "🧁", "linear-gradient(135deg,#efe0cf,#d9c2a6)"),
]

def product_card(p):
    title, vendor, price, compare, emoji, grad = p
    if compare:
        price_html = (f'<div class="price price--on-sale">'
                      f'<span class="price__regular">{compare}</span>'
                      f'<span class="price__sale">{price}</span></div>')
        badge = '<span class="badge product-card__badge">İndirim</span>'
    else:
        price_html = f'<div class="price"><span>{price}</span></div>'
        badge = ''
    media = tile(emoji, grad).replace('class="product-card__media"',
                                      'class="product-card__media" ', 1)
    media = media[:-6] + badge + '</div>'
    return f"""<li><div class="product-card">
      {media}
      <div class="product-card__info">
        <span class="product-card__vendor">{vendor}</span>
        <h3 class="product-card__title"><a href="#">{title}</a></h3>
        {price_html}
      </div></div></li>"""

HEADER = """
<div class="announcement-bar">Tüm Türkiye'ye glutensiz kargo 🌾🚫</div>
<header class="header"><div class="header__inner page-width">
  <a href="#" class="header__logo">Glutensiz</a>
  <nav class="header__nav">
    <a href="#">Ana Sayfa</a><a href="#">Ürünler</a><a href="#">Koleksiyonlar</a>
    <a href="#">Blog</a><a href="#">Hakkımızda</a>
  </nav>
  <div class="header__actions">
    <span class="header__icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="24" height="24"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg></span>
    <span class="header__icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="24" height="24"><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2 2h3l2.4 12.3a1.5 1.5 0 0 0 1.5 1.2h8.3a1.5 1.5 0 0 0 1.5-1.2L22 6H6"/></svg><span class="cart-count">2</span></span>
  </div>
</div></header>
"""

FOOTER = """
<footer class="footer"><div class="page-width">
  <div class="footer__grid">
    <div>
      <div class="footer__heading">Glutensiz</div>
      <p>%100 glutensiz, sertifikalı ve güvenilir ürünler. Sağlıklı yaşamın lezzetli adresi.</p>
      <div class="footer__heading" style="margin-top:2rem;">Bizi takip edin</div>
      <div class="footer__social">
        <a href="#"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="22" height="22"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg></a>
        <a href="#"><svg viewBox="0 0 24 24" fill="currentColor" width="22" height="22"><path d="M14 9h3V6h-3c-2.2 0-3 1.6-3 3v2H8v3h3v6h3v-6h2.5l.5-3H14V9.5c0-.3.2-.5.5-.5z"/></svg></a>
      </div>
    </div>
    <div><div class="footer__heading">Hızlı bağlantılar</div><ul class="footer__menu"><li><a href="#">Tüm ürünler</a></li><li><a href="#">İndirimler</a></li><li><a href="#">Yeni gelenler</a></li></ul></div>
    <div><div class="footer__heading">Kurumsal</div><ul class="footer__menu"><li><a href="#">Hakkımızda</a></li><li><a href="#">İletişim</a></li><li><a href="#">Kargo & İade</a></li></ul></div>
  </div>
  <div class="footer__bottom">© 2026 Glutensiz. Tüm hakları saklıdır.</div>
</div></footer>
"""

def page(title, body):
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Glutensiz</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;600;700&display=swap" rel="stylesheet">
<style>{ROOT_VARS}{CSS}</style></head>
<body>{HEADER}{body}{FOOTER}</body></html>"""

# ---- Ana sayfa ----
home_body = f"""
<section class="hero">
  <div class="hero__placeholder" style="background:linear-gradient(120deg,#3f7a52,#2c5238);"></div>
  <div class="page-width"><div class="hero__content">
    <span class="section-header__subtitle" style="color:#fff;">100% GLUTENSİZ</span>
    <h1>Glutensiz lezzetin yeni adresi</h1>
    <p class="hero__text">Sertifikalı, sağlıklı ve nefis ürünlerle tanışın. Çölyak ve gluten hassasiyeti olanlar için özenle seçildi.</p>
    <a href="#" class="btn btn--accent">Alışverişe başla</a>
  </div></div>
</section>

<section class="section section--tight" style="background:#fff;">
  <div class="page-width"><div class="product-grid" style="--grid-cols:4;">
    <div class="text-center" style="padding:1.5rem;"><div style="font-size:3.6rem;">🌾</div><h4 style="margin:1rem 0 .5rem;">100% Glutensiz</h4><p style="font-size:1.4rem;opacity:.8;">Sertifikalı ve laboratuvar testli ürünler.</p></div>
    <div class="text-center" style="padding:1.5rem;"><div style="font-size:3.6rem;">🚚</div><h4 style="margin:1rem 0 .5rem;">Hızlı kargo</h4><p style="font-size:1.4rem;opacity:.8;">Tüm Türkiye'ye 1-3 iş gününde teslim.</p></div>
    <div class="text-center" style="padding:1.5rem;"><div style="font-size:3.6rem;">🌱</div><h4 style="margin:1rem 0 .5rem;">Doğal içerik</h4><p style="font-size:1.4rem;opacity:.8;">Katkı maddesi yok, sadece saf lezzet.</p></div>
    <div class="text-center" style="padding:1.5rem;"><div style="font-size:3.6rem;">💚</div><h4 style="margin:1rem 0 .5rem;">Güvenli alışveriş</h4><p style="font-size:1.4rem;opacity:.8;">256-bit SSL ile korumalı ödeme.</p></div>
  </div></div>
</section>

<section class="section">
  <div class="page-width">
    <div class="section-header"><span class="section-header__subtitle">EN ÇOK SEVİLENLER</span><h2>Öne çıkan ürünler</h2></div>
    <ul class="product-grid" style="--grid-cols:4;">{''.join(product_card(p) for p in PRODUCTS[:4])}</ul>
    <div class="text-center" style="margin-top:3.5rem;"><a href="#" class="btn btn--secondary">Tümünü gör</a></div>
  </div>
</section>

<section class="section">
  <div class="page-width"><div class="media-text">
    <div class="media-text__media media-text__image" style="aspect-ratio:4/3;background:linear-gradient(135deg,#e0a83c,#caa34a);display:flex;align-items:center;justify-content:center;font-size:7rem;">👩‍🌾</div>
    <div class="media-text__content">
      <span class="section-header__subtitle">HİKÂYEMİZ</span>
      <h2>Neden glutensiz?</h2>
      <div class="rte"><p>Çölyak hastalığı ve gluten hassasiyeti olan binlerce kişi için lezzetten ödün vermeden sağlıklı seçenekler sunuyoruz. Her ürünümüz titizlikle test edilir.</p></div>
      <a href="#" class="btn" style="margin-top:1.5rem;">Hakkımızda</a>
    </div>
  </div></div>
</section>

<section class="section newsletter">
  <div class="page-width">
    <h2>Glutensiz haberlerden ilk sen haberdar ol</h2>
    <p>Yeni ürünler, tarifler ve özel indirimler için abone ol.</p>
    <div class="newsletter__form"><input type="email" placeholder="ornek@eposta.com"><button class="btn btn--accent">Abone ol</button></div>
  </div>
</section>
"""

# ---- Koleksiyon ----
collection_body = f"""
<section class="section">
  <div class="page-width">
    <div class="section-header" style="margin-bottom:2.5rem;"><h1>Glutensiz Ürünler</h1><div class="rte">Sertifikalı tüm glutensiz ürünlerimiz tek sayfada.</div></div>
    <div class="collection-toolbar">
      <span class="product-card__vendor">8 / 24 ürün</span>
      <select><option>Öne çıkanlar</option><option>Fiyat: Artan</option><option>Fiyat: Azalan</option><option>En yeniler</option></select>
    </div>
    <ul class="product-grid" style="--grid-cols:4;">{''.join(product_card(p) for p in PRODUCTS)}</ul>
    <nav class="pagination"><span class="current">1</span><a href="#">2</a><a href="#">3</a><a href="#">&rarr;</a></nav>
  </div>
</section>
"""

# ---- Ürün ----
product_body = """
<section class="section">
  <div class="page-width"><div class="product">
    <div class="product__media" style="aspect-ratio:1;display:flex;align-items:center;justify-content:center;font-size:11rem;background:linear-gradient(135deg,#e7d8b5,#cdb585);">🌾</div>
    <div class="product__info">
      <span class="product__meta">🌾🚫 100% Glutensiz</span>
      <div class="product-card__vendor">Doğal Değirmen</div>
      <h1>Glutensiz Karabuğday Unu</h1>
      <div class="product__price"><div class="price price--on-sale"><span class="price__regular">₺119,90</span><span class="price__sale">₺89,90</span></div></div>
      <div class="product__form">
        <div><label style="display:block;font-weight:600;margin-bottom:.6rem;">Boyut</label><select><option>500 g</option><option>1 kg</option></select></div>
        <div class="product__quantity"><label style="display:block;font-weight:600;margin-bottom:.6rem;">Adet</label>
          <div style="display:flex;align-items:center;gap:.4rem;">
            <button class="btn btn--secondary" style="padding:1rem 1.4rem;">−</button>
            <input type="number" value="1" style="text-align:center;">
            <button class="btn btn--secondary" style="padding:1rem 1.4rem;">+</button>
          </div></div>
        <button class="btn btn--full">Sepete ekle</button>
      </div>
      <div class="product__description rte"><h3>Ürün açıklaması</h3><p>%100 glutensiz karabuğday unu, çölyak hastaları için güvenle kullanılabilir. Ekmek, kek ve gözleme yapımında idealdir. Doğal, katkısız ve sertifikalıdır.</p></div>
    </div>
  </div></div>
</section>
"""

(pathlib.Path(__file__).parent / "home.html").write_text(page("Ana Sayfa", home_body), encoding="utf-8")
(pathlib.Path(__file__).parent / "collection.html").write_text(page("Koleksiyon", collection_body), encoding="utf-8")
(pathlib.Path(__file__).parent / "product.html").write_text(page("Ürün", product_body), encoding="utf-8")
print("Önizleme dosyaları üretildi: home.html, collection.html, product.html")

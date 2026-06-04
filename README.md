# Glutensiz — Shopify Teması

Glutensiz gıda mağazası için **sıfırdan** geliştirilmiş, Online Store 2.0 uyumlu özel bir Shopify temasıdır. Türkçe varsayılan dil, İngilizce yedek dil desteği içerir.

## Özellikler

- **Online Store 2.0** — JSON template'ler ve section group'ları (header/footer) ile tam editör desteği
- **Türkçe (varsayılan) + İngilizce** dil dosyaları
- Theme editor üzerinden özelleştirilebilir renkler, tipografi, logo ve sosyal medya ayarları
- Responsive tasarım (mobil menü, esnek ürün grid'i)
- Bağımlılık yok — saf Liquid + tek bir CSS ve hafif bir JS dosyası

## Klasör yapısı

```
assets/      base.css, global.js
config/      settings_schema.json, settings_data.json
layout/      theme.liquid, password.liquid
locales/     tr.default.json, en.json (+ .schema.json)
sections/    header, footer, hero, featured-collection, ana sayfa & şablon section'ları
snippets/    product-card, price, pagination, ikonlar, meta-tags
templates/   index, product, collection, cart, page, blog, article, search,
             list-collections, 404, password, gift_card
```

## Yerel geliştirme

[Shopify CLI](https://shopify.dev/docs/themes/tools/cli) ile:

```bash
shopify theme dev      # canlı önizleme
shopify theme push     # mağazaya yükle
shopify theme check    # tema doğrulama (linter)
```

## Özelleştirme

Theme editor → **Tema ayarları** üzerinden renkler, yazı tipleri, logo, sosyal
medya bağlantıları ve sepet seçenekleri yönetilir. Ana sayfa bölümleri editörden
sürükle-bırak ile düzenlenebilir.

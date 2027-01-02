# Backnest store (1 Jan 2027)

- Shop: dgpibq-ni.myshopify.com, www.backnestde.shop. Theme: Shrine Pro (live). Store password off (2 Jan 2027).
- Product: /products/backnest-pillow, German at /de/products/backnest-pillow.
- Prices are fixed per market (user, 2 Jan 2027): Germany EUR 59.95, USA USD 59.95, no compare-at price. Malta uses the base price, EUR 64.95, which has a compare-at of EUR 100 (not set by us).
- Shipping: free flat rate in all three markets (Germany, USA, Malta). Checkout uses the market rates, not the delivery profile.
- Gallery: images named `backnest_de_*` show only in German, `backnest_en_*` only in English, all others always (`snippets/media-language-skip.liquid`). Keep that naming for new images.
- Visitors in Germany (any browser language) and German browsers go to /de on their first visit, with the German price. The visitor's own choice is remembered (`snippets/language-redirect.liquid`, live 2 Jan 2027).
- Changing an English text in the theme makes its German translation outdated: register the German again (translationsRegister, locale de).

## Copy (based on Schwartz, Breakthrough Advertising)
- Readers know the problem (pillow pile slides apart), not the product. So: name the moment, show the mechanism (one shaped piece), paint the evening, compare with the pile, answer "I already own pillows".
- Headline EN: "One more chapter. Zero pillow stacking." DE: "Noch ein Kapitel. Ganz ohne Kissenstapel."
- No pain or medical claims, reviews, countdowns or guarantees.

## Not confirmed / missing before selling
- Supplier for this exact pillow (photos are AI), size, materials, color, back use, 7-10 day delivery.
- German withdrawal button (par. 356a BGB, since 19 Jun 2026): turn on self-serve returns and cancellations in Shopify, then mention it in the returns text.
- VAT number in the Impressum, street number, return address (now Malta), German privacy policy. Payment methods in checkout. Native German and legal read.

## Legal and tracking pages (1 Jan 2027, English + German, linked in the footer)
- /pages/impressum, /pages/terms, /pages/returns, /pages/track-order (17TRACK, loads on click).
- Returns: 14 days for everyone, customer pays return shipping, we pay if damaged, faulty or wrong (required by law).
- They are normal pages: the connection has no right to write Shopify's policy fields, so checkout does not show them until pasted under Settings > Policies.

## German visitor walk-through (2 Jan 2027)
- Fixed: cart drawer was partly English, "Auschecken" is now "Zur Kasse", theme's fake cart countdown turned off. The privacy policy is already in German.
- Open: no "inkl. MwSt." next to the price (depends on VAT status), cart page recommends the same pillow again, checkout not tested, Impressum has no house number.

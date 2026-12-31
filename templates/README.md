# Bina Index post templates (approved by Ahmed, 14 Dec 2026)
- A.html  = daily static Instagram post, rebar (ALL steel brands, logos, real photo hero) 1080×1350
- A2.html = same design for cement (ALL cement brands)
- W.html  = WhatsApp channel price card (steel + cement all brands, bricks/ceramics strip) 1080×1350
Build: `python3 gen.py <data.js> [steel_photo] [cement_photo] [whatsapp_photo]` then `python3 shot.py A A2 W` (Playwright Chromium) → A.png, A2.png, W.png.
Logos: logos/*.png must sit next to gen.py (copy from the site's assets/logos/). Photos: real photos only (banners/*.jpg or free Unsplash), change the photo often.
Rules: Arabic + English on every design; Arabic-Indic digits in Arabic, Western digits under them; ▲ green = up, ▼ red = down, grey = unchanged.

LOGO (Ahmed, 31 Dec 2026: every post from 1 Jan 2027 carries the new logo): MARK in gen.py and .mk in building-permits/*.html hold the new bilingual logo as one outlined SVG (ratio 1080:284). Resize it only with that ratio. Do not add the name as text next to it, and never use the old mark (columns with three orange lines) or copy a header from a post made before 2027.

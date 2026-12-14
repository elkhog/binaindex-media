# Article banners (real photos)

Photo banners for the Bina Index website articles, 1200×630 JPEG, no text in the image (one file serves both AR and EN).
Site path: `assets/banners/<slug>.jpg`, referenced from the article page hero + `og:image`, and from `posts[].banner` in `assets/data.js`
(app.js falls back to the old `<slug>-<lang>.png` illustration when `banner` is not set).

| File | Article | Source |
|---|---|---|
| factory-vs-market-steel-price.jpg | ليه سعر الحديد في السوق أغلى من سعر المصنع؟ | Canva AI (generated 14 Dec 2026) |
| red-cement-lightweight-brick.jpg | طوب أحمر ولا أسمنتي ولا خفيف؟ | Canva AI |
| building-materials-prices-dec-week2.jpg | ملخص أسعار الأسبوع التاني من ديسمبر | Canva AI |
| bathroom-kitchen-tiles-guide.jpg | إزاي تختار سيراميك الحمام والمطبخ | Canva AI |

Rule: every article gets a real-looking photo, a different scene/angle/light each time, no text or logos in the photo.

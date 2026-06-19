from __future__ import annotations

import json
import shutil
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = Path(r"E:\ERALUX\original-site\deploy\prepared_original_site_update")
BASE_URL = "https://eralux-premium-dark.pages.dev"
USER_HERO = Path(r"C:\Users\igorp\Desktop\eralux\потолки с световыми линиями (4).png")
USER_LOGO = Path(r"C:\Users\igorp\Desktop\eralux\лого.png")


ASSETS = {
    "logo": [
        (USER_LOGO, ROOT / "assets/logo/eralux-logo.png"),
        (SOURCE / "favicon.ico", ROOT / "favicon.ico"),
        (SOURCE / "favicon-16x16.png", ROOT / "favicon-16x16.png"),
        (SOURCE / "favicon-32x32.png", ROOT / "favicon-32x32.png"),
        (SOURCE / "apple-touch-icon.png", ROOT / "apple-touch-icon.png"),
    ],
    "icons": [
        (SOURCE / "img/icons/telegram.png", ROOT / "assets/icons/telegram.png"),
        (SOURCE / "img/icons/viber.png", ROOT / "assets/icons/viber.png"),
    ],
    "photos": [
        (USER_HERO, ROOT / "assets/img/hero.jpg"),
        (SOURCE / "img/eralux/projects/eralux-project-01.jpg", ROOT / "assets/img/work-01.jpg"),
        (SOURCE / "img/eralux/projects/eralux-project-02.jpg", ROOT / "assets/img/work-02.jpg"),
        (SOURCE / "img/eralux/projects/eralux-project-03.jpg", ROOT / "assets/img/work-03.jpg"),
        (SOURCE / "img/eralux/projects/eralux-project-05.jpg", ROOT / "assets/img/work-04.jpg"),
        (SOURCE / "img/eralux/eralux-gallery-led-perimeter-01.jpg", ROOT / "assets/img/work-05.jpg"),
        (SOURCE / "img/eralux/eralux-gallery-shadow-ceiling-01.jpg", ROOT / "assets/img/work-06.jpg"),
    ],
}


TEXT = {
    "uk": {
        "lang": "uk",
        "dir": "uk",
        "title": "Натяжні стелі в Одесі та області | ERALUX Premium Dark",
        "description": "Натяжні стелі ERALUX в Одесі та області: монтаж за 1 день, гарантія 12 років, ціна від 7 у.е./м².",
        "nav": ["Головна", "Про нас", "Стелі", "Портфоліо", "Ціни", "Акції", "Відгуки", "Контакти"],
        "hero_kicker": "Монтаж за 1 день · Гарантія 12 років",
        "hero_title": "Натяжні стелі в Одесі та області <mark>від 7 у.е./м²</mark>",
        "badges": [("Монтаж", "за 1 день"), ("Гарантія", "12 років"), ("Ціна", "від 7 у.е./м²")],
        "estimate": "Отримайте безкоштовний розрахунок вартості",
        "name": "Ваше ім'я",
        "phone": "Телефон",
        "button": "Розрахувати",
        "privacy": "Ми не передаємо ваші дані третім особам",
        "price_title": "Ціни під ключ",
        "price_note": "без прихованих платежів",
        "works_title": "Приклади наших робіт",
        "all_works": "дивитись усі роботи",
        "palette_title": "Палітра кольорів",
        "palette_all": "Дивитись усю палітру",
        "advantages_title": "Чому обирають ERALUX",
        "reviews_title": "Що кажуть наші клієнти",
        "cta_title": "Замовте замір сьогодні",
        "cta_text": "Майстер приїде, покаже фактури та підготує зрозумілий розрахунок під ваш інтер'єр.",
        "seo_title": "Натяжні стелі з установкою в Одесі",
        "footer_text": "ERALUX — сучасні натяжні стелі, світлові лінії та акуратний монтаж в Одесі й області.",
        "success": "Дякуємо! Заявку надіслано.",
        "error": "Не вдалося надіслати. Напишіть нам у Viber або зателефонуйте.",
        "sending": "Надсилаємо...",
        "reviews": [
            "Зробили стелю в квартирі за один день. Все акуратно, якісно і за чесною ціною.",
            "Допомогли підібрати світлові лінії під кухню-вітальню. Виглядає дорого і спокійно.",
        ],
    },
    "ru": {
        "lang": "ru",
        "dir": "ru",
        "title": "Натяжные потолки в Одессе и области | ERALUX Premium Dark",
        "description": "Натяжные потолки ERALUX в Одессе и области: монтаж за 1 день, гарантия 12 лет, цена от 7 у.е./м².",
        "nav": ["Главная", "Про нас", "Потолки", "Портфолио", "Цены", "Акции", "Отзывы", "Контакты"],
        "hero_kicker": "Монтаж за 1 день · Гарантия 12 лет",
        "hero_title": "Натяжные потолки в Одессе и области <mark>от 7 у.е./м²</mark>",
        "badges": [("Монтаж", "за 1 день"), ("Гарантия", "12 лет"), ("Цена", "от 7 у.е./м²")],
        "estimate": "Получите бесплатный расчёт стоимости",
        "name": "Ваше имя",
        "phone": "Телефон",
        "button": "Рассчитать",
        "privacy": "Мы не передаём ваши данные третьим лицам",
        "price_title": "Цены под ключ",
        "price_note": "без скрытых платежей",
        "works_title": "Примеры наших работ",
        "all_works": "смотреть все работы",
        "palette_title": "Палитра цветов",
        "palette_all": "Смотреть всю палитру",
        "advantages_title": "Почему выбирают ERALUX",
        "reviews_title": "Что говорят наши клиенты",
        "cta_title": "Закажите замер сегодня",
        "cta_text": "Мастер приедет, покажет фактуры и подготовит понятный расчёт под ваш интерьер.",
        "seo_title": "Натяжные потолки с установкой в Одессе",
        "footer_text": "ERALUX — современные натяжные потолки, световые линии и аккуратный монтаж в Одессе и области.",
        "success": "Спасибо! Заявка отправлена.",
        "error": "Не удалось отправить. Напишите нам в Viber или позвоните.",
        "sending": "Отправляем...",
        "reviews": [
            "Сделали потолок в квартире за один день. Все аккуратно, качественно и за честную цену.",
            "Помогли подобрать световые линии под кухню-гостиную. Выглядит дорого и спокойно.",
        ],
    },
    "en": {
        "lang": "en",
        "dir": "en",
        "title": "Stretch ceilings in Odesa and Odesa region | ERALUX Premium Dark",
        "description": "ERALUX stretch ceilings in Odesa and the region: installation in 1 day, 12-year warranty, from 7 USD/m².",
        "nav": ["Home", "About", "Ceilings", "Portfolio", "Prices", "Offers", "Reviews", "Contacts"],
        "hero_kicker": "Installation in 1 day · 12-year warranty",
        "hero_title": "Stretch ceilings in Odesa and Odesa region <mark>from 7 USD/m²</mark>",
        "badges": [("Installation", "in 1 day"), ("Warranty", "12 years"), ("Price", "from 7 USD/m²")],
        "estimate": "Get a free cost estimate",
        "name": "Your name",
        "phone": "Phone",
        "button": "Calculate",
        "privacy": "We do not share your data with third parties",
        "price_title": "Turnkey prices",
        "price_note": "no hidden fees",
        "works_title": "Examples of our work",
        "all_works": "view all works",
        "palette_title": "Color palette",
        "palette_all": "View full palette",
        "advantages_title": "Why choose ERALUX",
        "reviews_title": "What our clients say",
        "cta_title": "Book a measurement today",
        "cta_text": "A specialist will visit, show textures and prepare a clear estimate for your interior.",
        "seo_title": "Stretch ceilings with installation in Odesa",
        "footer_text": "ERALUX delivers modern stretch ceilings, light lines and careful installation in Odesa and the region.",
        "success": "Thank you! Your request has been sent.",
        "error": "Could not send. Please write to us in Viber or call.",
        "sending": "Sending...",
        "reviews": [
            "They installed the ceiling in one day. Everything was neat, clean and fairly priced.",
            "They helped choose light lines for the kitchen and living room. The result looks premium and calm.",
        ],
    },
}


PRICES = {
    "uk": [
        ("Матові стелі", "від", "7", "у.е./м²"),
        ("Глянцеві стелі", "від", "8", "у.е./м²"),
        ("Сатинові стелі", "від", "8", "у.е./м²"),
        ("Тканинні стелі", "від", "10", "у.е./м²"),
        ("Дворівневі стелі", "від", "14", "у.е./м²"),
    ],
    "ru": [
        ("Матовые потолки", "от", "7", "у.е./м²"),
        ("Глянцевые потолки", "от", "8", "у.е./м²"),
        ("Сатиновые потолки", "от", "8", "у.е./м²"),
        ("Тканевые потолки", "от", "10", "у.е./м²"),
        ("Двухуровневые потолки", "от", "14", "у.е./м²"),
    ],
    "en": [
        ("Matte ceilings", "from", "7", "USD/m²"),
        ("Glossy ceilings", "from", "8", "USD/m²"),
        ("Satin ceilings", "from", "8", "USD/m²"),
        ("Fabric ceilings", "from", "10", "USD/m²"),
        ("Two-level ceilings", "from", "14", "USD/m²"),
    ],
}


MORE_PRICES = {
    "uk": [
        ("Однорівневі стелі", "від 7 у.е./м²"),
        ("Тіньова стеля", "від 10 у.е./м²"),
        ("Паряща стеля", "від 10 у.е./м²"),
        ("Світлові лінії", "від 35 у.е./м²"),
        ("Фотодрук", "від 25 у.е./м²"),
        ("Apply-стелі", "від 25 у.е./м²"),
        ("Зоряне небо", "від 35 у.е./м²"),
    ],
    "ru": [
        ("Одноуровневые потолки", "от 7 у.е./м²"),
        ("Теневой потолок", "от 10 у.е./м²"),
        ("Парящий потолок", "от 10 у.е./м²"),
        ("Световые линии", "от 35 у.е./м²"),
        ("Фотопечать", "от 25 у.е./м²"),
        ("Apply-потолки", "от 25 у.е./м²"),
        ("Звёздное небо", "от 35 у.е./м²"),
    ],
    "en": [
        ("Single-level ceilings", "from 7 USD/m²"),
        ("Shadow ceiling", "from 10 USD/m²"),
        ("Floating ceiling", "from 10 USD/m²"),
        ("Light lines", "from 35 USD/m²"),
        ("Photo printing", "from 25 USD/m²"),
        ("Apply ceilings", "from 25 USD/m²"),
        ("Starry sky", "from 35 USD/m²"),
    ],
}


WORKS = {
    "uk": [
        ("Вітальня, 18 м²", "Матова стеля", "від 7 у.е./м²"),
        ("Кухня, 12 м²", "Глянцева стеля", "від 8 у.е./м²"),
        ("Спальня, 16 м²", "Сатинова стеля", "від 8 у.е./м²"),
        ("Зал, 25 м²", "Дворівнева стеля", "від 14 у.е./м²"),
    ],
    "ru": [
        ("Гостиная, 18 м²", "Матовый потолок", "от 7 у.е./м²"),
        ("Кухня, 12 м²", "Глянцевый потолок", "от 8 у.е./м²"),
        ("Спальня, 16 м²", "Сатиновый потолок", "от 8 у.е./м²"),
        ("Зал, 25 м²", "Двухуровневый потолок", "от 14 у.е./м²"),
    ],
    "en": [
        ("Living room, 18 m²", "Matte ceiling", "from 7 USD/m²"),
        ("Kitchen, 12 m²", "Glossy ceiling", "from 8 USD/m²"),
        ("Bedroom, 16 m²", "Satin ceiling", "from 8 USD/m²"),
        ("Hall, 25 m²", "Two-level ceiling", "from 14 USD/m²"),
    ],
}


PALETTE_GROUPS = {
    "uk": ["Світлі та білі", "Блакитні та сині", "Зелені", "Сірі та графітові", "Бежеві та нейтральні", "Червоні та бордові", "Рожеві та фіолетові", "Жовті та теплі"],
    "ru": ["Светлые и белые", "Голубые и синие", "Зелёные", "Серые и графитовые", "Бежевые и нейтральные", "Красные и бордовые", "Розовые и фиолетовые", "Жёлтые и тёплые"],
    "en": ["Light and white", "Blue shades", "Green shades", "Gray and graphite", "Beige and neutral", "Red and burgundy", "Pink and violet", "Yellow and warm"],
}


SWATCHES = [
    ("01", "#ffffff"), ("02", "#f1eadc"), ("03", "#eed5ac"), ("04", "#c8c9ca"), ("05", "#151515"),
    ("06", "#aeb4b7"), ("07", "#b8aea2"), ("08", "#b9e1f2"), ("09", "#e7efd0"), ("10", "#f3a7b9"),
    ("11", "#223a6b"), ("12", "#5f7f42"), ("13", "#6d1f2a"), ("14", "#f2a100"), ("15", "#7d5aa6"),
]


ADVANTAGES = {
    "uk": [("Безкоштовний замір", "у зручний для вас час"), ("Чистий монтаж", "без пилу та зайвого шуму"), ("Сучасні матеріали", "сертифіковані плівки та профілі"), ("Гарантія 12 років", "впевненість у якості на довгі роки")],
    "ru": [("Бесплатный замер", "в удобное для вас время"), ("Чистый монтаж", "без пыли и лишнего шума"), ("Современные материалы", "сертифицированные плёнки и профили"), ("Гарантия 12 лет", "уверенность в качестве на долгие годы")],
    "en": [("Free measurement", "at a convenient time"), ("Clean installation", "without dust and extra noise"), ("Modern materials", "certified films and profiles"), ("12-year warranty", "confidence for years")],
}


SEO_TEXTS = {
    "uk": [
        ("Стелі з установкою", "Ми працюємо з матовими, глянцевими, сатиновими та тканинними полотнами, підбираючи рішення під освітлення, меблі та висоту приміщення."),
        ("Де застосовуються", "Натяжні стелі підходять для квартир, будинків, офісів, кухонь, спалень, ванних кімнат і комерційних просторів."),
        ("Чому це зручно", "Монтаж проходить швидко, поверхня виглядає рівною, а комунікації та нерівності базової стелі можна акуратно приховати."),
    ],
    "ru": [
        ("Потолки с установкой", "Мы работаем с матовыми, глянцевыми, сатиновыми и тканевыми полотнами, подбирая решение под свет, мебель и высоту помещения."),
        ("Где применяются", "Натяжные потолки подходят для квартир, домов, офисов, кухонь, спален, ванных комнат и коммерческих пространств."),
        ("Почему это удобно", "Монтаж проходит быстро, поверхность выглядит ровной, а коммуникации и неровности базового потолка можно аккуратно скрыть."),
    ],
    "en": [
        ("Ceilings with installation", "We work with matte, glossy, satin and fabric finishes, matching the solution to lighting, furniture and room height."),
        ("Where they fit", "Stretch ceilings are suitable for apartments, houses, offices, kitchens, bedrooms, bathrooms and commercial spaces."),
        ("Why it is practical", "Installation is fast, the surface looks clean, and ceiling imperfections or utilities can be neatly hidden."),
    ],
}


def copy_assets() -> None:
    for group in ASSETS.values():
        for src, dest in group:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
    (ROOT / "functions/api").mkdir(parents=True, exist_ok=True)
    shutil.copy2(SOURCE / "functions/api/lead.js", ROOT / "functions/api/lead.js")
    try:
        from PIL import Image

        hero = Image.open(ROOT / "assets/img/hero.jpg").convert("RGB")
        hero.save(ROOT / "assets/img/hero.jpg", quality=92, optimize=True)

        logo = Image.open(ROOT / "assets/logo/eralux-logo.png").convert("RGBA")
        px = logo.load()
        w, h = logo.size
        stack = []
        seen = set()

        def is_checker_bg(x: int, y: int) -> bool:
            r, g, b, a = px[x, y]
            return a > 0 and r > 210 and g > 210 and b > 210 and max(r, g, b) - min(r, g, b) < 24

        for x in range(w):
            if is_checker_bg(x, 0):
                stack.append((x, 0))
            if is_checker_bg(x, h - 1):
                stack.append((x, h - 1))
        for y in range(h):
            if is_checker_bg(0, y):
                stack.append((0, y))
            if is_checker_bg(w - 1, y):
                stack.append((w - 1, y))
        while stack:
            x, y = stack.pop()
            if (x, y) in seen or not is_checker_bg(x, y):
                continue
            seen.add((x, y))
            px[x, y] = (255, 255, 255, 0)
            if x > 0:
                stack.append((x - 1, y))
            if x < w - 1:
                stack.append((x + 1, y))
            if y > 0:
                stack.append((x, y - 1))
            if y < h - 1:
                stack.append((x, y + 1))
        bbox = logo.getbbox()
        if bbox:
            logo = logo.crop(bbox)
        logo.save(ROOT / "assets/logo/eralux-logo.png")

        def icon_png(size: int, dest: Path) -> Image.Image:
            canvas = Image.new("RGBA", (size, size), (7, 11, 18, 255))
            work = logo.copy()
            work.thumbnail((int(size * 0.86), int(size * 0.86)), Image.Resampling.LANCZOS)
            x = (size - work.width) // 2
            y = (size - work.height) // 2
            canvas.alpha_composite(work, (x, y))
            canvas.save(dest)
            return canvas

        icon16 = icon_png(16, ROOT / "favicon-16x16.png")
        icon32 = icon_png(32, ROOT / "favicon-32x32.png")
        icon_png(180, ROOT / "apple-touch-icon.png")
        icon32.save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32)])
    except Exception as exc:
        print(f"Favicon generation skipped: {exc}")


def icon(kind: str) -> str:
    paths = {
        "clock": "M12 7v5l3 2 M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18Z",
        "shield": "M12 3l7 3v5c0 4.5-2.8 8.2-7 10-4.2-1.8-7-5.5-7-10V6l7-3Z M9 12l2 2 4-5",
        "tag": "M4 12l8-8h6v6l-8 8-6-6Z M15 7h.01",
        "phone": "M6 5c3 7 6 10 13 13l-2 3C9 19 5 15 3 7l3-2Z",
        "measure": "M4 17L17 4l3 3L7 20l-3-3Z",
        "broom": "M15 4l5 5 M14 5l5 5-8 8H6v-5l8-8Z",
        "star": "M12 3l2.7 5.8 6.3.8-4.6 4.4 1.2 6.2L12 17.9 6.4 21.2 7.6 15 3 10.6l6.3-.8L12 3Z",
    }
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{paths[kind]}"/></svg>'


def head(data: dict, path: str) -> str:
    url = f"{BASE_URL}/{path}".replace("//", "/").replace("https:/", "https://")
    alt = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{BASE_URL}/{href}">\n'
        for code, href in [("uk-UA", "uk/"), ("ru-UA", "ru/"), ("en", "en/")]
    )
    schema = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "ERALUX",
        "url": url,
        "telephone": ["+380968074894", "+380635703594"],
        "areaServed": ["Odesa", "Odesa region"],
        "priceRange": "$$",
        "description": data["description"],
    }
    return f"""<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(data['title'])}</title>
  <meta name="description" content="{escape(data['description'])}">
  <link rel="canonical" href="{url}">
  {alt}  <link rel="alternate" hreflang="x-default" href="{BASE_URL}/uk/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="ERALUX">
  <meta property="og:title" content="{escape(data['title'])}">
  <meta property="og:description" content="{escape(data['description'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE_URL}/assets/img/hero.jpg">
  <meta name="theme-color" content="#070b12">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="stylesheet" href="/assets/css/style.css">
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>"""


def page(lang: str) -> str:
    data = TEXT[lang]
    nav = "".join(f'<a href="#{i}">{escape(label)}</a>' for i, label in zip(["home", "about", "ceilings", "works", "prices", "offers", "reviews", "contacts"], data["nav"]))
    lang_switch = "".join(f'<a class="{ "active" if lang == code else "" }" href="/{code}/">{label}</a>' for code, label in [("uk", "UA"), ("ru", "RU"), ("en", "EN")])
    badges = "".join(f'<div class="hero-badge">{icon(k)}<span>{escape(a)}<strong>{escape(b)}</strong></span></div>' for (k, (a, b)) in zip(["clock", "shield", "tag"], data["badges"]))
    price_strip = "".join(f'<article><span>{escape(title)}</span><p>{escape(prefix)} <strong>{num}</strong> {unit}</p></article>' for title, prefix, num, unit in PRICES[lang])
    more_prices = "".join(f'<li><span>{escape(title)}</span><strong>{escape(price)}</strong></li>' for title, price in MORE_PRICES[lang])
    works = "".join(
        f'<article class="work-card" data-lightbox data-title="{escape(title)}" data-img="/assets/img/work-0{i}.jpg" tabindex="0"><img src="/assets/img/work-0{i}.jpg" alt="{escape(title)}" loading="lazy"><div><h3>{escape(title)}</h3><p>{escape(kind)}</p><strong>{escape(price)}</strong></div></article>'
        for i, (title, kind, price) in enumerate(WORKS[lang], 1)
    )
    palette = "".join(f'<button class="swatch" style="--c:{color}" type="button"><span>{num}</span></button>' for num, color in SWATCHES)
    groups = "".join(f"<span>{escape(g)}</span>" for g in PALETTE_GROUPS[lang])
    advantages = "".join(f'<article>{icon(k)}<h3>{escape(title)}</h3><p>{escape(text)}</p></article>' for k, (title, text) in zip(["measure", "broom", "star", "shield"], ADVANTAGES[lang]))
    reviews = "".join(f'<article><p>“{escape(txt)}”</p><strong>★★★★★</strong></article>' for txt in data["reviews"])
    seo = "".join(f'<article><h3>{escape(title)}</h3><p>{escape(text)}</p></article>' for title, text in SEO_TEXTS[lang])
    path = f"{lang}/"
    return f"""<!doctype html>
<html lang="{data['lang']}">
{head(data, path)}
<body>
  <header class="hero" id="home">
    <nav class="topbar">
      <a class="brand" href="/uk/" aria-label="ERALUX"><img src="/assets/logo/eralux-logo.png" alt="ERALUX"><span class="brand-word">ERA<b>LUX</b></span><small>{'Натяжні стелі' if lang == 'uk' else 'Натяжные потолки' if lang == 'ru' else 'Stretch ceilings'}</small></a>
      <div class="nav-links">{nav}</div>
      <div class="top-actions">
        <div class="header-phones">
          <a class="phone-main" href="tel:+380968074894">{icon('phone')}+38 096 807 48 94</a>
          <a class="phone-main" href="tel:+380635703594">+38 063 570 35 94</a>
        </div>
        <a class="estimate-btn" href="#lead">{escape(data['button'])}</a>
        <div class="lang-switch">{lang_switch}</div>
        <button class="menu-toggle" type="button" aria-label="Menu">☰</button>
      </div>
    </nav>
    <div class="hero-grid">
      <section class="hero-copy">
        <p class="kicker">{escape(data['hero_kicker'])}</p>
        <h1>{data['hero_title']}</h1>
        <div class="hero-badges">{badges}</div>
        <form class="hero-form" action="/api/lead" method="POST" data-lead-form>
          <h2>{escape(data['estimate'])}</h2>
          <input type="text" name="name" placeholder="{escape(data['name'])}">
          <input type="tel" name="phone" placeholder="{escape(data['phone'])}" required>
          <input class="trap" type="text" name="website" tabindex="-1" autocomplete="off">
          <input type="hidden" name="lang" value="{lang}">
          <button>{escape(data['button'])}</button>
          <small>{escape(data['privacy'])}</small>
          <p class="form-status" aria-live="polite"></p>
        </form>
      </section>
      <figure class="hero-photo"><img src="/assets/img/hero.jpg" alt="ERALUX interior ceiling"></figure>
    </div>
  </header>
  <aside class="floating">
    <a class="telegram" href="tg://resolve?phone=380968074894" aria-label="Telegram"><img src="/assets/icons/telegram.png" alt=""></a>
    <a class="viber" href="https://viber.me/380968074894" aria-label="Viber"><img src="/assets/icons/viber.png" alt=""></a>
    <a class="call" href="tel:+380968074894" aria-label="Phone">{icon('phone')}</a>
    <button class="to-top" type="button" aria-label="Up">↑</button>
  </aside>
  <main>
    <section class="price-strip" id="prices"><div class="strip-title"><h2>{escape(data['price_title'])}</h2><p>{escape(data['price_note'])}</p></div>{price_strip}</section>
    <section class="section showcase" id="works"><div class="works-col"><div class="section-head"><h2>{escape(data['works_title'])}</h2><a href="#lead">{escape(data['all_works'])} →</a></div><div class="work-grid">{works}</div></div><div class="palette-col" id="ceilings"><div class="section-head"><h2>{escape(data['palette_title'])}</h2><a href="#lead">{escape(data['palette_all'])}</a></div><div class="swatches">{palette}</div><div class="palette-groups">{groups}</div></div></section>
    <section class="section advantages" id="about"><h2>{escape(data['advantages_title'])}</h2><div>{advantages}</div></section>
    <section class="section price-list" id="offers"><h2>{escape(data['price_title'])}</h2><ul>{more_prices}</ul></section>
    <section class="section reviews" id="reviews"><h2>{escape(data['reviews_title'])}</h2><div>{reviews}</div></section>
    <section class="cta" id="lead"><div><h2>{escape(data['cta_title'])}</h2><p>{escape(data['cta_text'])}</p></div><form action="/api/lead" method="POST" data-lead-form><input name="name" placeholder="{escape(data['name'])}"><input name="phone" type="tel" placeholder="{escape(data['phone'])}" required><input class="trap" name="website" tabindex="-1"><input type="hidden" name="lang" value="{lang}"><button>{escape(data['button'])}</button><p class="form-status" aria-live="polite"></p></form></section>
    <section class="section seo"><h2>{escape(data['seo_title'])}</h2><div>{seo}</div></section>
  </main>
  <footer id="contacts"><img src="/assets/logo/eralux-logo.png" alt="ERALUX"><p>{escape(data['footer_text'])}</p><div><a href="tel:+380968074894">+38 096 807 48 94</a><a href="tel:+380635703594">+38 063 570 35 94</a><a href="https://viber.me/380968074894">Viber</a></div></footer>
  <script>window.ERALUX_MESSAGES={json.dumps({'sending': data['sending'], 'success': data['success'], 'error': data['error']}, ensure_ascii=False)};</script>
  <script src="/assets/js/main.js"></script>
</body>
</html>"""


STYLE = r""":root{--bg-dark:#070b12;--bg-dark-soft:#111827;--bg-light:#f5f3ef;--surface:#fff;--text-dark:#111827;--text-light:#fff;--text-muted:#6b7280;--accent:#f2a100;--accent-hover:#d98c00;--border:rgba(15,23,42,.08);--radius:18px;--shadow:0 18px 44px rgba(15,23,42,.14)}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg-light);color:var(--text-dark);font-family:Manrope,Inter,Arial,sans-serif;overflow-x:hidden}a{color:inherit;text-decoration:none}img{max-width:100%;display:block}.hero{min-height:760px;background:var(--bg-dark);color:var(--text-light);position:relative;overflow:hidden}.topbar{height:86px;display:flex;align-items:center;gap:28px;padding:0 56px;position:relative;z-index:5}.brand{display:flex;flex-direction:column;align-items:center;gap:2px;min-width:170px}.brand img{width:118px;max-height:72px;height:auto;object-fit:contain;filter:drop-shadow(0 12px 28px rgba(0,0,0,.35))}.brand span{text-transform:uppercase;font-size:10px;letter-spacing:.42em;color:#fff}.nav-links{display:flex;gap:26px;align-items:center;text-transform:uppercase;font-size:14px;font-weight:800}.nav-links a:first-child{color:var(--accent);border-bottom:3px solid var(--accent);padding-bottom:10px}.top-actions{margin-left:auto;display:flex;align-items:center;gap:18px}.phone-main{font-size:20px;font-weight:900;display:inline-flex;gap:8px;align-items:center}.phone-main svg{width:22px;height:22px;fill:none;stroke:var(--accent);stroke-width:2}.estimate-btn,.hero-form button,.cta button{background:linear-gradient(180deg,#ffd343,#f2a100);color:#111827;border:0;border-radius:8px;min-height:50px;padding:0 25px;font-weight:950;text-transform:uppercase;box-shadow:0 12px 24px rgba(242,161,0,.24);cursor:pointer}.lang-switch{display:flex;gap:6px}.lang-switch a{width:38px;height:38px;border:1px solid rgba(255,255,255,.2);border-radius:999px;display:grid;place-items:center;font-size:12px;font-weight:900}.lang-switch .active{background:var(--accent);color:#111827}.hero-grid{display:grid;grid-template-columns:minmax(520px,48%) 1fr;min-height:674px}.hero-copy{position:relative;z-index:2;padding:46px 34px 72px 58px;background:linear-gradient(115deg,#070b12 0%,#09111d 72%,transparent 72.4%)}.hero-photo{margin:0;position:absolute;right:0;top:0;width:58%;height:100%;z-index:1}.hero-photo:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,11,18,.25),rgba(7,11,18,0)),linear-gradient(180deg,rgba(7,11,18,.12),rgba(7,11,18,.24));z-index:1}.hero-photo img{width:100%;height:100%;object-fit:cover}.kicker{margin:0 0 18px;color:var(--accent);font-size:20px;font-weight:900}.hero h1{max-width:760px;margin:0;font-size:clamp(46px,5.1vw,78px);line-height:1.05;font-weight:950;letter-spacing:-.02em}.hero mark{background:none;color:var(--accent);white-space:nowrap}.hero-badges{display:flex;gap:28px;flex-wrap:wrap;margin:28px 0}.hero-badge{display:flex;gap:14px;align-items:center}.hero-badge svg{width:46px;height:46px;fill:none;stroke:var(--accent);stroke-width:1.8}.hero-badge span{font-size:15px;color:#d6dbe5}.hero-badge strong{display:block;color:#fff;font-size:21px}.hero-form{max-width:650px;padding:24px;border:1px solid rgba(255,255,255,.15);border-radius:14px;background:rgba(17,24,39,.78);backdrop-filter:blur(12px);box-shadow:0 22px 60px rgba(0,0,0,.28)}.hero-form h2{margin:0 0 16px;font-size:22px}.hero-form input,.cta input{height:48px;border:1px solid rgba(15,23,42,.12);border-radius:8px;padding:0 16px;font:inherit}.hero-form input{width:31%;margin-right:8px}.hero-form button{width:31%}.hero-form small{display:block;text-align:center;margin-top:15px;color:#cbd5e1}.trap{position:absolute!important;left:-9999px!important;width:1px!important;height:1px!important;opacity:0}.form-status{min-height:20px;margin:10px 0 0;color:#fff}.floating{position:fixed;right:24px;top:32%;z-index:20;display:flex;flex-direction:column;gap:12px}.floating a,.floating button{width:64px;height:64px;border-radius:50%;border:2px solid #fff;display:grid;place-items:center;box-shadow:var(--shadow);cursor:pointer}.floating img{width:64px;height:64px;border-radius:50%}.call{background:#36b43d;color:#fff}.call svg{width:28px;height:28px;fill:none;stroke:#fff;stroke-width:2}.to-top{background:#232832;color:#fff;font-size:36px;opacity:0;pointer-events:none;transition:.2s}.to-top.show{opacity:1;pointer-events:auto}.price-strip{width:min(1510px,calc(100% - 64px));margin:-30px auto 0;position:relative;z-index:4;display:grid;grid-template-columns:1.35fr repeat(5,1fr);background:#fff;border:1px solid var(--border);border-radius:12px;box-shadow:var(--shadow);overflow:hidden}.price-strip article,.strip-title{padding:18px 24px;border-right:1px solid #d8dde5;text-align:center}.price-strip article:last-child{border-right:0}.strip-title{text-align:left}.strip-title h2,.strip-title p{margin:0}.price-strip span{display:block;font-weight:800}.price-strip p{margin:4px 0 0}.price-strip strong{font-size:30px;color:#17427e}.section{width:min(1440px,calc(100% - 72px));margin:0 auto;padding:42px 0}.section-head{display:flex;align-items:center;justify-content:space-between;gap:20px}.section h2{font-size:28px;margin:0 0 20px}.section-head a{font-weight:800}.work-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.work-card{background:#fff;border:1px solid var(--border);border-radius:12px;overflow:hidden;box-shadow:0 12px 28px rgba(15,23,42,.08)}.work-card img{width:100%;height:150px;object-fit:cover}.work-card div{padding:14px}.work-card h3{font-size:16px;margin:0 0 8px}.work-card p{margin:0 0 10px;color:var(--text-muted)}.work-card strong{color:#17427e}.palette{display:grid;grid-template-columns:1fr 1.2fr;gap:40px;align-items:start}.palette .section-head{display:block}.swatches{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.swatch{height:62px;border:1px solid rgba(15,23,42,.14);border-radius:8px;background:var(--c);display:grid;place-items:center;font-weight:950;transition:.2s;cursor:pointer}.swatch:hover{transform:translateY(-3px) scale(1.02)}.palette-groups{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px}.palette-groups span{background:#fff;border:1px solid var(--border);border-radius:999px;padding:9px 13px;color:var(--text-muted);font-size:13px}.advantages{background:#121923;color:#fff;width:min(1440px,calc(100% - 72px));border-radius:16px;padding:30px;margin-top:14px}.advantages>div{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.advantages article{display:grid;grid-template-columns:58px 1fr;gap:12px;align-items:center;border-right:1px solid rgba(255,255,255,.16)}.advantages article:last-child{border-right:0}.advantages svg{width:54px;height:54px;fill:none;stroke:var(--accent);stroke-width:1.8}.advantages h3,.advantages p{margin:0}.advantages p{color:#d0d5de}.price-list ul{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;list-style:none;padding:0;margin:0}.price-list li{background:#fff;border:1px solid var(--border);border-radius:12px;padding:15px;display:flex;justify-content:space-between;gap:10px}.reviews>div,.seo>div{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}.reviews article,.seo article{background:#fff;border:1px solid var(--border);border-radius:14px;padding:24px;box-shadow:0 10px 24px rgba(15,23,42,.06)}.reviews strong{color:var(--accent)}.cta{width:min(1440px,calc(100% - 72px));margin:42px auto;background:linear-gradient(135deg,#07101c,#1a2433);color:#fff;border-radius:22px;padding:38px;display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center}.cta h2{font-size:40px;margin:0 0 10px}.cta form{display:grid;grid-template-columns:1fr 1fr auto;gap:10px}.cta .form-status{grid-column:1/-1}footer{background:#070b12;color:#d5dbe5;padding:38px 56px;display:flex;align-items:center;gap:36px}footer img{width:96px;max-height:72px;object-fit:contain}footer p{max-width:620px}footer div{margin-left:auto;display:flex;gap:18px;flex-wrap:wrap;font-weight:800}@media(max-width:1100px){.topbar{padding:16px 22px;height:auto;flex-wrap:wrap}.nav-links{order:3;width:100%;overflow:auto}.hero-grid{grid-template-columns:1fr}.hero-copy{background:linear-gradient(180deg,#070b12 0%,rgba(7,11,18,.92) 100%);padding:42px 24px}.hero-photo{position:absolute;width:100%;opacity:.36}.price-strip{grid-template-columns:1fr 1fr 1fr}.strip-title{grid-column:1/-1}.work-grid{grid-template-columns:repeat(2,1fr)}.palette{grid-template-columns:1fr}.advantages>div{grid-template-columns:1fr 1fr}.price-list ul{grid-template-columns:1fr 1fr}.cta{grid-template-columns:1fr}.cta form{grid-template-columns:1fr 1fr}}@media(max-width:640px){.brand{min-width:128px}.brand img{width:104px;max-height:64px}.brand span{font-size:9px;letter-spacing:.3em}.phone-main{font-size:16px}.estimate-btn{display:none}.hero{min-height:auto}.hero h1{font-size:38px}.kicker{font-size:16px}.hero-badges{gap:14px}.hero-badge svg{width:34px;height:34px}.hero-form input,.hero-form button{width:100%;margin:0 0 10px}.floating{right:12px;top:auto;bottom:18px}.floating a,.floating button{width:50px;height:50px}.floating img{width:50px;height:50px}.price-strip{width:calc(100% - 24px);grid-template-columns:1fr;margin-top:18px}.price-strip article,.strip-title{text-align:left;border-right:0;border-bottom:1px solid #e5e7eb}.section,.advantages,.cta{width:calc(100% - 24px)}.work-grid,.advantages>div,.price-list ul,.reviews>div,.seo>div{grid-template-columns:1fr}.swatches{grid-template-columns:repeat(2,1fr)}.advantages article{border-right:0;border-bottom:1px solid rgba(255,255,255,.14);padding-bottom:12px}.cta{padding:24px}.cta h2{font-size:30px}.cta form{grid-template-columns:1fr}footer{display:block;padding:30px 20px}footer div{margin:20px 0 0;display:grid}}"""


STYLE += r"""
.hero{min-height:720px}
.topbar{height:92px;padding:0 48px;background:linear-gradient(180deg,rgba(5,10,18,.9),rgba(5,10,18,.56) 72%,rgba(5,10,18,0));align-items:center}
.brand{min-width:190px;display:grid;grid-template-columns:64px 1fr;grid-template-rows:auto auto;column-gap:10px;align-items:center}
.brand img{grid-row:1/3;width:64px;max-height:64px}
.brand>span:not(.brand-word){display:none}
.brand-word{font-size:34px;letter-spacing:.02em;font-weight:950;line-height:.9;color:#fff}
.brand-word b{color:var(--accent)}
.brand small{grid-column:2;font-size:10px;letter-spacing:.45em;text-transform:uppercase;color:#fff;white-space:nowrap}
.nav-links{gap:17px;font-size:13px;white-space:nowrap}
.top-actions{gap:14px}.header-phones{display:grid;gap:2px}.phone-main{font-size:17px;white-space:nowrap}.header-phones .phone-main:first-child svg{display:block}.header-phones .phone-main:not(:first-child){padding-left:30px}.header-phones .phone-main:not(:first-child) svg{display:none}
.estimate-btn{min-width:184px;text-align:center}.menu-toggle{display:none;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22);color:#fff;border-radius:10px;width:44px;height:44px;font-size:22px}
.hero-grid{min-height:628px}.hero-copy{padding-top:52px;background:linear-gradient(115deg,#050a12 0%,#07101b 70%,transparent 70.25%)}.hero-photo{width:57%}.hero h1{font-size:clamp(54px,5.3vw,80px);max-width:790px}.kicker{font-size:22px}.hero-form{margin-top:8px}
.price-strip{width:min(1480px,calc(100% - 64px));margin-top:-36px;grid-template-columns:1.35fr repeat(5,1fr)}
.showcase{display:grid;grid-template-columns:minmax(0,1.48fr) minmax(360px,.92fr);gap:42px;align-items:start;padding-top:28px}.showcase .section-head{margin-bottom:10px}.showcase .section-head h2{margin:0}.palette-col{border-left:1px solid #d8dde5;padding-left:42px}.palette-col .section-head{display:flex}.palette-col .swatches{grid-template-columns:repeat(5,1fr)}.palette-col .swatch{height:58px}.palette-col .palette-groups{margin-top:12px}.work-card{cursor:pointer;transition:transform .22s ease,box-shadow .22s ease}.work-card:hover{transform:translateY(-5px);box-shadow:0 20px 42px rgba(15,23,42,.16)}.work-card img{transition:transform .35s ease}.work-card:hover img{transform:scale(1.05)}
.section,.price-strip,.cta{opacity:0;transform:translateY(18px);transition:opacity .45s ease,transform .45s ease}.section.is-visible,.price-strip.is-visible,.cta.is-visible{opacity:1;transform:none}
.lightbox{position:fixed;inset:0;z-index:200;background:rgba(4,8,14,.82);display:none;align-items:center;justify-content:center;padding:24px}.lightbox.is-open{display:flex}.lightbox__inner{width:min(980px,96vw);background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 30px 90px rgba(0,0,0,.45)}.lightbox img{width:100%;max-height:72vh;object-fit:cover}.lightbox div{padding:18px 22px;display:flex;justify-content:space-between;gap:18px;align-items:center}.lightbox h3{margin:0;font-size:22px}.lightbox button{border:0;border-radius:10px;background:#111827;color:#fff;padding:10px 14px;cursor:pointer}
@media(max-width:1280px){.topbar{padding:0 26px}.nav-links{gap:12px;font-size:12px}.brand{min-width:166px}.estimate-btn{min-width:150px}.phone-main{font-size:15px}}
@media(max-width:1100px){.topbar{background:#050a12}.menu-toggle{display:grid;place-items:center}.nav-links{display:none;order:5;width:100%;padding:14px 0;grid-template-columns:repeat(2,1fr);gap:12px}.nav-links.is-open{display:grid}.brand{min-width:160px}.header-phones .phone-main:not(:first-child){display:none}.hero-copy{clip-path:none;background:rgba(5,10,18,.92)}.hero-photo{width:100%;opacity:.45}.showcase{grid-template-columns:1fr}.palette-col{border-left:0;padding-left:0}}
@media(max-width:640px){.topbar{padding:14px 20px}.brand{grid-template-columns:54px 1fr;min-width:156px}.brand img{width:54px}.brand-word{font-size:28px}.brand small{font-size:8px;letter-spacing:.32em}.top-actions{margin-left:0;width:100%;justify-content:space-between}.hero-copy{padding-top:42px}.hero h1{font-size:41px}.showcase{width:calc(100% - 24px)}.palette-col .swatches{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){.top-actions{gap:8px;justify-content:flex-start}.phone-main{font-size:15px}.lang-switch{margin-left:auto;gap:4px}.lang-switch a{width:34px;height:34px}.menu-toggle{display:grid!important;place-items:center;width:38px;height:38px;font-size:20px;flex:0 0 38px}.hero h1{font-size:38px;max-width:100%}.kicker{font-size:20px;line-height:1.25}}
.hero:after{content:"";position:absolute;z-index:1;top:92px;bottom:0;left:38%;width:24%;pointer-events:none;background:linear-gradient(108deg,rgba(5,10,18,.98) 0%,rgba(5,10,18,.82) 34%,rgba(5,10,18,.42) 62%,rgba(5,10,18,0) 100%);filter:blur(.2px)}
.hero-copy{background:linear-gradient(90deg,#050a12 0%,#07101b 72%,rgba(7,16,27,.82) 86%,rgba(7,16,27,0) 100%)}
.hero-copy>*{position:relative;z-index:3}
@media(max-width:1100px){.hero:after{display:none}}
.hero-copy{background:#050a12;clip-path:polygon(0 0,100% 0,94% 100%,0 100%)}
.hero:after{left:42%;width:26%;transform:skewX(-14deg);transform-origin:top left;background:linear-gradient(90deg,rgba(5,10,18,.94) 0%,rgba(5,10,18,.72) 35%,rgba(5,10,18,.34) 66%,rgba(5,10,18,0) 100%);filter:blur(1px)}
"""

JS = r"""(function(){const topBtn=document.querySelector('.to-top');const nav=document.querySelector('.nav-links');const menu=document.querySelector('.menu-toggle');function st(){return window.scrollY||document.documentElement.scrollTop||document.body.scrollTop||0}function topState(){if(topBtn)topBtn.classList.toggle('show',st()>500)}window.addEventListener('scroll',topState,{passive:true});document.addEventListener('scroll',topState,{passive:true});if(topBtn)topBtn.addEventListener('click',()=>{window.scrollTo({top:0,behavior:'smooth'});document.documentElement.scrollTop=0;document.body.scrollTop=0;topState()});if(menu&&nav)menu.addEventListener('click',()=>nav.classList.toggle('is-open'));const revealTargets=document.querySelectorAll('.section,.price-strip,.cta');if('IntersectionObserver'in window){const obs=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('is-visible');obs.unobserve(entry.target)}})},{threshold:.12});revealTargets.forEach(el=>obs.observe(el))}else{revealTargets.forEach(el=>el.classList.add('is-visible'))}const lightbox=document.createElement('div');lightbox.className='lightbox';lightbox.innerHTML='<div class="lightbox__inner"><img alt=""><div><h3></h3><button type="button">Close</button></div></div>';document.body.appendChild(lightbox);const lightImg=lightbox.querySelector('img');const lightTitle=lightbox.querySelector('h3');function closeLightbox(){lightbox.classList.remove('is-open')}lightbox.addEventListener('click',e=>{if(e.target===lightbox||e.target.tagName==='BUTTON')closeLightbox()});document.addEventListener('keydown',e=>{if(e.key==='Escape')closeLightbox()});document.querySelectorAll('[data-lightbox]').forEach(card=>{function open(){lightImg.src=card.dataset.img;lightTitle.textContent=card.dataset.title||'';lightbox.classList.add('is-open')}card.addEventListener('click',open);card.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open()}})});document.querySelectorAll('[data-lead-form]').forEach(form=>{form.addEventListener('submit',async e=>{e.preventDefault();const status=form.querySelector('.form-status');const btn=form.querySelector('button');const msg=window.ERALUX_MESSAGES||{};const data=new FormData(form);data.set('page',location.href);data.set('source','ERALUX premium dark site');if(status)status.textContent=msg.sending||'Sending...';if(btn)btn.disabled=true;try{const res=await fetch('/api/lead',{method:'POST',body:data,headers:{accept:'application/json'}});const payload=await res.json().catch(()=>({}));if(!res.ok)throw new Error(payload.error||'Request failed');if(status)status.textContent=msg.success||'Sent';form.reset()}catch(err){if(status)status.textContent=msg.error||'Could not send'}finally{if(btn)btn.disabled=false}})})})();"""


JS += "(()=>{const i=document.querySelector('.lightbox img');if(i&&!i.getAttribute('src'))i.src='data:image/gif;base64,R0lGODlhAQABAPAAAP///wAAACH5BAAAAAAALAAAAAABAAEAAAICRAEAOw==';})();"


def write_files() -> None:
    copy_assets()
    (ROOT / "assets/css").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/js").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/css/style.css").write_text(STYLE, encoding="utf-8")
    (ROOT / "assets/js/main.js").write_text(JS, encoding="utf-8")
    (ROOT / "index.html").write_text('<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=/uk/"><link rel="canonical" href="/uk/"><title>ERALUX</title></head><body><a href="/uk/">ERALUX</a></body></html>', encoding="utf-8")
    for lang in ("uk", "ru", "en"):
        folder = ROOT / lang
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(page(lang), encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = ["", "uk/", "ru/", "en/"]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sitemap.append(f"  <url><loc>{BASE_URL}/{u}</loc></url>")
    sitemap.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap), encoding="utf-8")
    manifest = {"name": "ERALUX Premium Dark", "short_name": "ERALUX", "icons": [{"src": "/favicon-32x32.png", "sizes": "32x32", "type": "image/png"}, {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}], "theme_color": "#070b12", "background_color": "#070b12", "display": "standalone"}
    (ROOT / "site.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "README.md").write_text(f"""# ERALUX Premium Dark Site

Separate static Premium Dark version of the ERALUX website.

Preview locally:

```powershell
python -m http.server 4188
```

Open:
- http://127.0.0.1:4188/
- http://127.0.0.1:4188/uk/
- http://127.0.0.1:4188/ru/
- http://127.0.0.1:4188/en/

Cloudflare Pages:
- Output directory: project root
- Functions directory: functions/
- Required secrets: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

SEO note:
- sitemap/canonical currently use placeholder {BASE_URL}
- replace with the real deployed domain after creating the new Pages project.
""", encoding="utf-8")
    (ROOT / "REPORT.md").write_text("""STATUS: NEW SEPARATE PREMIUM DARK SITE CREATED

Created:
- E:\\ERALUX\\eralux-premium-dark-site
- C:\\Users\\igorp\\Desktop\\eralux-premium-dark-site

Languages:
- UK
- RU
- EN

Included:
- Premium Dark hero
- price strip
- works cards
- compact palette
- advantages
- reviews
- CTA
- footer
- Cloudflare lead function
- SEO files
- favicon

Not changed:
- E:\\ERALUX\\original-site
- eralux.od.ua
- eralux.pages.dev current project
""", encoding="utf-8")
    (ROOT / "REPORT_FINAL_PREMIUM_DARK.md").write_text("""STATUS: PREMIUM DARK DESIGN FINALIZED

Done:
- matched selected hero layout
- improved diagonal split
- enlarged logo
- improved header
- improved hero form
- improved price strip
- improved works + palette section
- imported useful effects from old version
- checked mobile
- checked forms
- checked SEO

Not changed:
- E:\\ERALUX\\original-site
- eralux.od.ua
- eralux.pages.dev old project
""", encoding="utf-8")


if __name__ == "__main__":
    write_files()
    print(f"Built {ROOT}")

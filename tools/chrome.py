# -*- coding: utf-8 -*-
"""Шапка, підвал, банер cookies та іконки: одні на весь сайт і на всі мови.
Використовують build_pages.py (внутрішні сторінки й українська головна) та build_i18n.py (EN/FR головні)."""
from i18n_home import SLUGS, BRAND as _B

BRAND = {"uk": "Кислі пички", **_B}
HOME = {"uk": "/", "en": "/en/", "fr": "/fr/"}
MAIL = "kyslipychki@gmail.com"
ALT = {uk: {"uk": uk, "en": SLUGS["en"][uk], "fr": SLUGS["fr"][uk]} for uk in SLUGS["en"]}
V = "20261226b"  # міняти, коли змінюються page.css або site.js

# Lucide, ліцензія ISC
ICONS = {
    "brush": '<path d="m11 10 3 3"/><path d="M6.5 21A3.5 3.5 0 1 0 3 17.5a2.62 2.62 0 0 1-.708 1.792A1 1 0 0 0 3 21z"/><path d="M9.969 17.031 21.378 5.624a1 1 0 0 0-3.002-3.002L6.967 14.031"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "wallet": '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
    "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
    "mail": '<path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"/><rect x="2" y="4" width="20" height="16" rx="2"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "zoom": '<circle cx="11" cy="11" r="8"/><line x1="21" x2="16.65" y1="21" y2="16.65"/><line x1="11" x2="11" y1="8" y2="14"/><line x1="8" x2="14" y1="11" y2="11"/>',
}


def icon(n):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'


def loc(key, lang):
    return ALT[key][lang] if key in ALT else key


L = {
    "uk": dict(portraits="Портрети", items=[("/portret-po-foto/", "Портрет по фото"), ("/sharzh-po-foto/", "Шарж по фото"), ("/portret-dlia-sebe/", "Для себе"),
                                             ("/portret-pary-po-foto/", "Портрет пари"), ("/simeinyi-portret-po-foto/", "Портрет родини"), ("/portret-tvaryny-po-foto/", "Портрет тварини"),
                                             ("/portret-maslom-po-foto/", "Портрет олією"), ("/smishnyi-podarunok/", "Смішний подарунок")],
               works="Роботи", prices="Ціни", ship="Доставка й оплата", about="Про нас", blog="Блог", contact="Контакти", faq="Питання й відповіді",
               privacy="Конфіденційність", order="Замовити", menu="Меню", main="Головне меню", buyer="Покупцям", us="Кислі пички",
               tag="Сумне фото стає смішним портретом. Художник малює його фарбами на полотні.", made="Сайт розробив", write="Питання до замовлення? Пиши:",
               cookie="Ми використовуємо Google Analytics, щоб розуміти, звідки приходять люди і що їм цікаво. Без твоєї згоди аналітика не вмикається.",
               more="Детальніше", yes="Дозволити", no="Лише необхідні"),
    "en": dict(portraits="Portraits", items=[("/portret-po-foto/", "Portrait from photo"), ("/sharzh-po-foto/", "Caricature from photo")],
               works="Our work", prices="Prices", ship="Shipping & payment", about="About us", blog="Blog", contact="Contact", faq="FAQ",
               privacy="Privacy", order="Order", menu="Menu", main="Main menu", buyer="Ordering", us="Sour Mugs",
               tag="A sad photo becomes a funny portrait, painted by an artist on real canvas.", made="Website by", write="A question before you order? Write to",
               cookie="We use Google Analytics to understand where visitors come from and what they find useful. It stays off unless you agree.",
               more="Learn more", yes="Allow", no="Essential only"),
    "fr": dict(portraits="Portraits", items=[("/portret-po-foto/", "Portrait d'après photo"), ("/sharzh-po-foto/", "Caricature d'après photo")],
               works="Nos tableaux", prices="Prix", ship="Livraison et paiement", about="À propos", blog="Blog", contact="Contact", faq="Questions fréquentes",
               privacy="Confidentialité", order="Commander", menu="Menu", main="Menu principal", buyer="Commander", us="Mines Boudeuses",
               tag="Une photo triste devient un portrait drôle, peint par un artiste sur une vraie toile.", made="Site réalisé par", write="Une question avant de commander ? Écrivez à",
               cookie="Nous utilisons Google Analytics pour comprendre d'où viennent les visiteurs et ce qui les intéresse. Rien n'est activé sans votre accord.",
               more="En savoir plus", yes="Accepter", no="Refuser"),
}
WORKS, SHIP, ABOUT, CONTACT, PRIV, BLOG = "/roboty/", "/dostavka-i-oplata/", "/pro-nas/", "/kontakty/", "/konfidentsiinist/", "/blog/"


def logo(lang):
    return "/logo-white.svg" if lang == "uk" else f"/assets/logo-{lang}-white.svg"


def menu_list(lang):
    t, h = L[lang], HOME[lang]
    return ([(loc(k, lang), n) for k, n in t["items"]]
            + [(loc(WORKS, lang), t["works"]), (h + "#prices", t["prices"]), (loc(SHIP, lang), t["ship"]), (loc(ABOUT, lang), t["about"]),
               (loc(BLOG, lang), t["blog"]), (loc(CONTACT, lang), t["contact"])])


def _langs(lang, key, mobile=False):
    alts = ALT.get(key, HOME)
    names = {"uk": ("UA", "Українська"), "en": ("EN", "English"), "fr": ("FR", "Français")}
    out = ""
    for l in ("uk", "en", "fr"):
        cur = ' aria-current="true"' if l == lang else ""
        out += f'<a href="{alts[l]}" lang="{l}" hreflang="{l}"{cur}>{names[l][1 if mobile else 0]}</a>'
    return f'<span class="{"mlangs" if mobile else "langs"}">{out}</span>'


def nav(lang, key):
    t, h = L[lang], HOME[lang]
    a = lambda u, n, c="": f'<a{c} href="{u}"{" aria-current=\"page\"" if u == loc(key, lang) and key != "/" else ""}>{n}</a>'
    items = "".join(a(loc(k, lang), n) for k, n in t["items"])
    top = "".join("\n    " + a(u, n, ' class="l"') for u, n in [(loc(WORKS, lang), t["works"]), (h + "#prices", t["prices"]), (loc(SHIP, lang), t["ship"]),
                                                              (loc(ABOUT, lang), t["about"]), (loc(BLOG, lang), t["blog"])])
    rest = "".join(a(u, n) for u, n in menu_list(lang)[len(t["items"]):])
    return f"""<nav aria-label="{t['main']}">
  <div class="navin">
    <a class="logo" href="{h}" aria-label="{BRAND[lang]}"><img src="{logo(lang)}" alt="{BRAND[lang]}" width="160" height="48"></a>
    <details class="navdrop"><summary>{t['portraits']}{icon('down')}</summary><div class="dropbox">{items}</div></details>{top}
    {_langs(lang, key)}
    <a class="btn" href="{h}#order">{t['order']}</a>
    <button class="burger" type="button" aria-label="{t['menu']}" aria-expanded="false" aria-controls="menu"><span></span></button>
  </div>
  <div class="menu" id="menu"><div class="mcol"><b>{t['portraits']}</b>{items}</div><div class="mcol"><b>{t['us']}</b>{rest}</div>{_langs(lang, key, True)}</div>
</nav>"""


def footer(lang):
    t, h = L[lang], HOME[lang]
    li = lambda L_: "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in L_)
    return f"""<footer>
  <div class="footin">
    <div class="fbrand">
      <a class="logo" href="{h}" aria-label="{BRAND[lang]}"><img src="{logo(lang)}" alt="{BRAND[lang]}" width="200" height="60" loading="lazy"></a>
      <p>{t['tag']}</p>
      <p>{t['write']} <a href="mailto:{MAIL}">{MAIL}</a></p>
    </div>
    <div><b>{t['portraits']}</b><ul>{li([(loc(k, lang), n) for k, n in t['items']])}</ul></div>
    <div><b>{t['buyer']}</b><ul>{li([(h + '#order', t['order']), (h + '#prices', t['prices']), (loc(SHIP, lang), t['ship']), (h + '#faq', t['faq']), (loc(PRIV, lang), t['privacy'])])}</ul></div>
    <div><b>{t['us']}</b><ul>{li([(loc(ABOUT, lang), t['about']), (loc(WORKS, lang), t['works']), (loc(BLOG, lang), t['blog']), (loc(CONTACT, lang), t['contact'])])}</ul></div>
  </div>
  <p class="fend">© 2026 {BRAND[lang]}. {t['made']} <a href="https://webrarium.com" target="_blank" rel="noopener">Webrarium</a></p>
</footer>
<div class="cc" id="cc" hidden role="region" aria-label="Cookies">
  <p>{t['cookie']} <a href="{loc(PRIV, lang)}">{t['more']}</a></p>
  <div class="row"><button class="btn small" type="button" id="ccY">{t['yes']}</button><button class="btn ghost small" type="button" id="ccN">{t['no']}</button></div>
</div>"""


HEAD = f"""<link rel="preload" href="/assets/fonts/caveat-cyrillic-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/page.css?v={V}">
<script type="module" src="/assets/ui/site.js?v={V}"></script>"""
HEAD_LATIN = HEAD.replace("caveat-cyrillic-700", "caveat-latin-700")


def head(lang):
    return HEAD if lang == "uk" else HEAD_LATIN

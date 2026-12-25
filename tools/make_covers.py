#!/usr/bin/env python3
"""Обкладинки для нових сторінок: 1200×630 (-wide) і 600×450. Запуск з кореня репо: python3 tools/make_covers.py"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
F = "tools/fonts/Caveat-Bold.ttf"
SUN, RAIN, POP, INK, LILAC = "#ffd23f", "#8aa3ee", "#ff8a8d", "#1b1d2a", "#c9b3e6"
C = [  # назва, текст, фото, (зсув кропа по вертикалі), тло
    ("maslom", "Портрет олією\nпо фото", "after.jpg", .1, RAIN), ("podarunok", "Смішний\nподарунок", "laugh.jpg", .6, SUN),
    ("pyshut", "Пишуть\nчи малюють?", "hands.jpg", .3, LILAC), ("karykatura", "Шарж\nчи карикатура?", "gift.jpg", .45, RAIN),
    ("slova", "Що сказати,\nколи другу погано", "before.jpg", .5, LILAC), ("nastrii", "Як підняти\nнастрій", "laugh.jpg", .6, POP),
    ("rozstavannia", "Після\nрозставання", "before.jpg", .5, RAIN), ("vse-ye", "Людині,\nв якої все є", "gift.jpg", .45, POP),
    ("tsina", "Скільки коштує\nпортрет з фото", "after.jpg", .1, SUN), ("povisyty", "Як повісити\nкартину", "after.jpg", .3, POP),
    ("valentyn", "14 лютого\nз гумором", "smile.jpg", .3, SUN),
    ("sumno", "Сумно?\nМаленькі кроки", "before.jpg", .5, SUN), ("dlia-sebe", "Портрет\nдля себе", "after.jpg", .1, POP),
    ("kroky", "Що робити,\nколи сумно", "before.jpg", .5, POP), ("syly", "Немає сил\nні на що", "gift.jpg", .45, LILAC),
    ("depresiia", "Допомогти собі\nпри депресії", "gift.jpg", .45, RAIN), ("samoironiia", "Самоіронія", "laugh.jpg", .6, RAIN),
    ("smikh", "Користь сміху", "smile.jpg", .3, LILAC), ("foto", "Чому я погано\nвиходжу на фото", "before.jpg", .5, SUN),
    ("shchodennyk", "Щоденник\nемоцій", "hands.jpg", .3, SUN)]


def frame(src, w, h, y, angle):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(.5, y))
    p = Image.new("RGBA", (w + 36, h + 80), "white"); p.paste(im, (18, 18))
    ImageDraw.Draw(p).rectangle([0, 0, p.width - 1, p.height - 1], outline=INK, width=4)
    s = Image.new("RGBA", (p.width + 14, p.height + 14)); s.paste(INK, [14, 14, s.width, s.height]); s.paste(p, (0, 0))
    return s.rotate(angle, expand=True, resample=Image.BICUBIC)


def fit(d, text, size, maxw):
    while max(d.textlength(l, font=ImageFont.truetype(F, size)) for l in text.split("\n")) > maxw: size -= 2
    return ImageFont.truetype(F, size)


for i, (n, t, src, y, bg) in enumerate(C):
    a = 4 if i % 2 else -4
    W = Image.new("RGB", (1200, 630), bg); d = ImageDraw.Draw(W)
    f = frame(src, 370, 430, y, a); W.paste(f, (1200 - f.width - 60, (630 - f.height) // 2), f)
    d.multiline_text((70, 300), t, font=fit(d, t, 124, 590), fill=INK, anchor="lm", spacing=4)
    d.text((72, 560), "Кислі пички", font=ImageFont.truetype(F, 40), fill=INK, anchor="lm")
    W.save(f"assets/covers/{n}-wide.jpg", quality=84, progressive=True)
    S = Image.new("RGB", (600, 450), bg)
    f = frame(src, 300, 330, y, a); S.paste(f, ((600 - f.width) // 2, (450 - f.height) // 2 + 14), f)
    S.save(f"assets/covers/{n}.jpg", quality=82, progressive=True)

"""Grafiki do postów FB 02 (ciekawostka o jeżu) i 03 (Timo mówi głosem), 1080×1350."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from PIL import Image, ImageDraw, ImageFilter
from kit import ROOT, UI, font, draw_lines, backdrop, animal_art, load_data, animal_by_id

W, H = 1080, 1350


def pill(d, x, y, text, fill, color="white", size=30):
    f = font(size, "bold")
    w = f.getlength(text) + 60
    d.rounded_rectangle((x, y, x + w, y + 60), 30, fill=fill)
    d.text((x + 30, y + 13), text, font=f, fill=color)
    return w


def shadowed(img, layer, pos, blur=24, alpha=0.3, off=(0, 18)):
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.putalpha(layer.split()[3].point(lambda a: a * alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    img.paste((0, 0, 0), (pos[0] + off[0], pos[1] + off[1]), sh)
    img.paste(layer, pos, layer)


# ── 02: ciekawostka ────────────────────────────────────────────────
img = backdrop("exp-forest-kids", (W, H)).convert("RGB")
d = ImageDraw.Draw(img)
# Krążek jak na karcie zwierzęcia w grze.
R = 300
disc = Image.new("RGBA", (2 * R * 2, 2 * R * 2), (0, 0, 0, 0))
dd = ImageDraw.Draw(disc)
dd.ellipse((0, 0, 4 * R - 1, 4 * R - 1), fill=UI["page"])
dd.ellipse((36, 36, 4 * R - 37, 4 * R - 37), outline="#a8774a", width=12)
disc = disc.resize((2 * R, 2 * R), Image.LANCZOS)
hog = animal_art(animal_by_id(load_data(), "hedgehog"), 400)
disc.paste(hog, (R - hog.width // 2, R - hog.height // 2 + 10), hog)
shadowed(img, disc, (W // 2 - R, 90))

# Panel z tekstem.
panel = Image.new("RGBA", (W - 96, 560), (0, 0, 0, 0))
ImageDraw.Draw(panel).rounded_rectangle((0, 0, W - 97, 559), 48, fill=UI["page"])
shadowed(img, panel, (48, 740))
d = ImageDraw.Draw(img)
f1 = font(78, "head")
draw_lines(img, ["Jeż ma", "do 7000 kolców."], f1, 88, (48, 790, W - 48, 970), UI["foxDeep"])
f2 = font(48, "head")
draw_lines(img, ["Twoje dziecko już to wie?"], f2, 60, (48, 985, W - 48, 1045), UI["text"])
f3 = font(32, "body")
draw_lines(img, ["Każde z 715 zwierząt w grze Timo", "ma swoją kartę z ciekawostkami."], f3, 44,
           (48, 1070, W - 48, 1160), UI["textSoft"])
pw = font(30, "bold").getlength("Timo — lisek, który zgaduje zwierzęta") + 60
pill(d, (W - pw) // 2, 1200, "Timo — lisek, który zgaduje zwierzęta", UI["panel"])
img.save(ROOT / "marketing/out/fb-02/fb-02.png")

# ── 03: mówi głosem ────────────────────────────────────────────────
img = Image.new("RGB", (W, H), UI["page"])
hero = Image.open(ROOT / "marketing/promo/stills/3-safari.png").convert("RGB")
HH = 820
k = HH / hero.height * 1.05
hero = hero.resize((round(hero.width * k), round(hero.height * k)), Image.LANCZOS)
cx = round(hero.width * 0.36)
hero = hero.crop((cx - W // 2, 0, cx + W // 2, HH))
img.paste(hero, (0, 0))
fade = Image.new("L", (W, 160))
for y in range(160):
    ImageDraw.Draw(fade).line([(0, y), (W, y)], fill=round(255 * (y / 159) ** 1.6))
img.paste(Image.new("RGB", (W, 160), UI["page"]), (0, HH - 160), fade)

# Dymek „Timo mówi” nad sceną.
bub = Image.new("RGBA", (560, 190), (0, 0, 0, 0))
bd = ImageDraw.Draw(bub)
bd.rounded_rectangle((0, 0, 559, 160), 40, fill="white")
bd.polygon([(70, 150), (130, 150), (80, 189)], fill="white")
bd.text((40, 28), "TIMO PYTA", font=font(24, "bold"), fill=UI["textSoft"])
bd.text((40, 66), "Czy twoje zwierzę", font=font(36, "bold"), fill=UI["text"])
bd.text((40, 108), "żyje w Afryce?", font=font(36, "bold"), fill=UI["text"])
shadowed(img, bub, (470, 60), alpha=0.25)

d = ImageDraw.Draw(img)
x0 = 64
f1 = font(66, "head")
draw_lines(img, ["Nie umie jeszcze czytać?", "Nie szkodzi."], f1, 82, (x0, 840, W - 64, 1015), UI["text"], align="left")
f3 = font(36, "body")
draw_lines(img, ["Timo zadaje pytania na głos.", "Dziecko odpowiada: tak, nie, nie wiem."], f3, 50,
           (x0, 1035, W - 64, 1140), UI["textSoft"], align="left")
w = pill(d, x0, 1190, "dla dzieci 4+", UI["fox"])
pill(d, x0 + w + 16, 1190, "3 gry dziennie za darmo", UI["panel"])
img.save(ROOT / "marketing/out/fb-03/fb-03.png")
print("ok")

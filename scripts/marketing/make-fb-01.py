"""Grafika do posta na Facebooku (1080×1350): Timo z lupą + zrzut gry."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from PIL import Image, ImageDraw, ImageFilter
from kit import ROOT, UI, font, fit, draw_lines

W, H = 1080, 1350
img = Image.new("RGB", (W, H), UI["page"])

# Górne ~58%: Timo z lupą, przycięty na pysk.
hero = Image.open(ROOT / "marketing/promo/stills/1-hero.png").convert("RGB")
HH = 790
k = HH / 1000
hero = hero.resize((round(hero.width * k * 1.0), round(hero.height * k * 1.0)), Image.LANCZOS)
cx = round(hero.width * 0.42)
hero = hero.crop((cx - W // 2, 0, cx + W // 2, HH))
img.paste(hero, (0, 0))

# Miękkie przejście w kremowy dół.
fade = Image.new("L", (W, 140))
for y in range(140):
    ImageDraw.Draw(fade).line([(0, y), (W, y)], fill=round(255 * (y / 139) ** 1.6))
img.paste(Image.new("RGB", (W, 140), UI["page"]), (0, HH - 140), fade)

# Zrzut gry w ramce telefonu, przechylony, z prawej strony.
shot = Image.open(ROOT / "marketing/store/raw2/iphone-game.png").convert("RGB")
pw = 330
shot = shot.resize((pw, round(shot.height * pw / shot.width)), Image.LANCZOS)
ph = shot.height
frame = Image.new("RGBA", (pw + 24, ph + 24), (0, 0, 0, 0))
mask = Image.new("L", (pw, ph), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw - 1, ph - 1), 46, fill=255)
ImageDraw.Draw(frame).rounded_rectangle((0, 0, pw + 23, ph + 23), 56, fill="#1e2a26")
frame.paste(shot, (12, 12), mask)
frame = frame.rotate(-6, resample=Image.BICUBIC, expand=True)
shadow = Image.new("RGBA", frame.size, (0, 0, 0, 0))
shadow.putalpha(frame.split()[3].point(lambda a: a * 0.35))
shadow = shadow.filter(ImageFilter.GaussianBlur(22))
px, py = W - frame.width + 40, 640
img.paste((0, 0, 0), (px + 14, py + 22), shadow)
img.paste(frame, (px, py), frame)

# Tekst po lewej.
d = ImageDraw.Draw(img)
x0, x1 = 64, 690
fnt = font(70, "head"); lh = 80
lines = ["Dziecko myśli", "o zwierzęciu.", "Timo zgaduje."]
draw_lines(img, lines, fnt, lh, (x0, 820, x1, 1090), UI["text"], align="left")
sub, sl, slh = fit("Zadaje pytania i mówi głosem — nie trzeba umieć czytać.", "body", x1 - x0, 110, 36)
draw_lines(img, sl, sub, slh, (x0, 1090, x1, 1200), UI["textSoft"], align="left")

# Pastylka na dole.
pill = "715 zwierząt  ·  dla dzieci 4+"
pf = font(30, "bold")
pwid = pf.getlength(pill) + 60
d.rounded_rectangle((x0, 1230, x0 + pwid, 1290), 30, fill=UI["fox"])
d.text((x0 + 30, 1243), pill, font=pf, fill="white")

out = ROOT / "marketing/out/fb-01/fb-01.png"
img.save(out)
print(out)

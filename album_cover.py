"""Album-Cover für den Song-Feed: album.jpg (3000 px)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/truetype/dejavu/"; N = 3000
SYM = ["∞?", "▮▯▮", "λ", "C[ ]", "P≟NP", "{I}", "f(f())", "⊬", "∅", "AI?", "_", "⊢"]
img = Image.new("RGB", (N, N), (8, 8, 8))
rot = Image.new("RGBA", (N, N), (0, 0, 0, 0)); r = ImageDraw.Draw(rot)
for i, s in enumerate(SYM):
    x = 375 + (i % 4) * 750; y = 330 + (i // 4) * 520
    f = ImageFont.truetype(F + "DejaVuSans.ttf", 300 if len(s) <= 2 else 210 if len(s) <= 4 else 160)
    r.text((x, y), s, font=f, fill=(225, 30, 30, 255 if i in (0, 2, 7) else 140), anchor="mm")
g = rot.filter(ImageFilter.GaussianBlur(30)); img.paste(g, (0, 0), g); img.paste(rot, (0, 0), rot)
d = ImageDraw.Draw(img)
d.rectangle((0, 1820, N, N), fill=(8, 8, 8))
d.line((300, 1900, N - 300, 1900), fill=(225, 30, 30), width=12)
d.text((N / 2, 2230), "COROLLARY", font=ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 330), fill=(245, 245, 245), anchor="mm")
d.text((N / 2, 2580), "Minimum Viable Album", font=ImageFont.truetype(F + "DejaVuSans.ttf", 190), fill=(225, 30, 30), anchor="mm")
d.text((N / 2, 2820), "die Songs zu „Computable Songs – Vertonte Informatik“", font=ImageFont.truetype(F + "DejaVuSans.ttf", 85), fill=(150, 150, 150), anchor="mm")
img.save("album.jpg", quality=90)

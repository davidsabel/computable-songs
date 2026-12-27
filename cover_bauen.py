"""Cover 3000x3000: großes CS, LEMMA singt, Untertitel."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, os
N=3000; F=os.path.expanduser("~/lang/python/dsrun/assets/schrift/")
img=Image.new("RGB",(N,N)); d=ImageDraw.Draw(img)
for y in range(N):                                   # Verlauf Nachtblau -> Violett
    t=y/N; d.line([(0,y),(N,y)],fill=(int(12+40*t),int(18+8*t),int(40+50*t)))
random.seed(7); mono=ImageFont.truetype(F+"DejaVuSansMono.ttf",46)
for k in range(5):                                   # Notenlinien als Wellen aus Bits
    y0=1850+k*90
    for x in range(0,N,60):
        y=y0+80*math.sin(x/380+k*0.4)
        d.text((x,y),random.choice("01λ"),font=mono,fill=(60+k*20,140+k*15,220))
gross=ImageFont.truetype(F+"FredokaOne.ttf",1250)
glow=Image.new("RGBA",(N,N),(0,0,0,0)); g=ImageDraw.Draw(glow)
g.text((N*0.06,N*0.04),"CS",font=gross,fill=(60,190,255,255)); glow=glow.filter(ImageFilter.GaussianBlur(40))
img.paste(glow,(0,0),glow); d=ImageDraw.Draw(img)
d.text((N*0.06,N*0.04),"CS",font=gross,fill=(235,245,255))
s=Image.open(os.path.expanduser("~/lang/python/ressourcen/skins/droiden/figuren/singen_4x2.png"))
w,h=s.size; f=s.crop((2*w//4,0,3*w//4,h//2)).resize((1500,1500),Image.LANCZOS)
img.paste(f,(1450,500),f)
d.text((N/2,2480),"Computable Songs",font=ImageFont.truetype(F+"FredokaOne.ttf",260),fill=(255,255,255),anchor="mm")
d.text((N/2,2760),"Vertonte Informatik",font=ImageFont.truetype(F+"DejaVuSans.ttf",150),fill=(150,210,255),anchor="mm")
img.save("cover.png"); img.save("cover.jpg",quality=85); img.resize((512,512)).save("favicon.png")

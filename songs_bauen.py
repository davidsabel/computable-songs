"""Song-Feed (nur Musik): songs/*.mp3, songs/*.jpg (Cover je Song), songs.xml, songs_liste.json für die Webseite.
Aufruf: python3 songs_bauen.py"""
import os, json, re, subprocess, html, glob
from datetime import datetime, timezone, timedelta
from email.utils import format_datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter
BASIS = "https://davidsabel.github.io/computable-songs/"
M = os.path.expanduser("~/Musik/informatik-songs/")
F = os.path.expanduser("~/lang/python/dsrun/assets/schrift/")
SYM = os.path.expanduser("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
SONGS = [  # Ordner, Titel, Symbol auf dem Cover
    ("06_the-halting-song", "The Halting Song", "∞?"),
    ("07_turing-complete", "Turing Complete", "▯▮▯▮"),
    ("03_lambda-calculus", "Lambda Calculus", "λ"),
    ("02_contextual-equivalence", "Contextual Equivalence", "C[ ]"),
    ("04_functional-programming-ballade", "Functional Programming Ballad", "f ∘ g"),
    ("05_p-versus-np", "P versus NP", "P≟NP"),
    ("08_invariant", "Invariant", "{I}"),
    ("09_recursion-base-case", "Recursion (Base Case)", "f(f(f()))"),
    ("10_undecidable-heart", "Undecidable Heart", "⊬"),
    ("11_garbage-collector", "Garbage Collector", "∅"),
    ("01_did-we-code-ourselves-away", "Did We Code Ourselves Away?", "AI?"),
    ("12_hello-world-reprise", "Hello, World (Reprise)", "_"),
]
os.makedirs("songs", exist_ok=True)
def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
def cover(titel, sym, pfad):
    N = 1400; img = Image.new("RGB", (N, N), (8, 8, 8)); d = ImageDraw.Draw(img)
    for y in range(N):                                    # leichter Lichtkegel von oben
        for x0 in (0,):
            pass
    glow = Image.new("L", (N, N), 0); g = ImageDraw.Draw(glow); g.ellipse((N*0.15, -N*0.3, N*0.85, N*0.75), fill=60)
    glow = glow.filter(ImageFilter.GaussianBlur(180)); img = Image.composite(Image.new("RGB", (N, N), (70, 70, 70)), img, glow)
    d = ImageDraw.Draw(img)
    gr = 520 if len(sym) <= 2 else 380 if len(sym) <= 4 else 230
    fs = ImageFont.truetype(SYM, gr)
    rot = Image.new("RGBA", (N, N), (0, 0, 0, 0)); r = ImageDraw.Draw(rot)
    r.text((N/2, N*0.43), sym, font=fs, fill=(230, 30, 30, 255), anchor="mm"); rot2 = rot.filter(ImageFilter.GaussianBlur(25))
    img.paste(rot2, (0, 0), rot2); img.paste(rot, (0, 0), rot); d = ImageDraw.Draw(img)
    ft = ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 92 if len(titel) < 20 else 70)
    d.text((N/2, N*0.80), titel, font=ft, fill=(245, 245, 245), anchor="mm")
    d.text((N/2, N*0.88), "Corollary · Minimum Viable Album", font=ImageFont.truetype(F + "DejaVuSans.ttf", 48), fill=(170, 170, 170), anchor="mm")
    d.text((70, 60), "CS", font=ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 110), fill=(220, 30, 30))
    img.save(pfad, quality=88)
liste = []; start = datetime(2026, 12, 28, 8, 0, tzinfo=timezone.utc)
for i, (ordner, titel, sym) in enumerate(SONGS):
    wav = glob.glob(M + ordner + "/AUSGEWAEHLT_*.wav")[0]; s = slug(titel)
    mp3, jpg = f"songs/{s}.mp3", f"songs/{s}.jpg"
    if not os.path.exists(mp3) or os.path.getmtime(mp3) < os.path.getmtime(wav):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-af", "highpass=f=30,lowshelf=f=90:g=-5,loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "192k", "-metadata", f"title={titel}",
                        "-metadata", "artist=Corollary", "-metadata", "album=Minimum Viable Album", "-metadata", f"track={i+1}", mp3], check=True)
    cover(titel, sym, jpg)
    text = open(M + ordner + "/text.txt", encoding="utf8").read().strip()
    dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True).stdout)
    liste.append(dict(nr=i+1, titel=titel, mp3=mp3, jpg=jpg, text=text, groesse=os.path.getsize(mp3), dauer=f"{int(dauer//60)}:{int(dauer%60):02d}",
                      datum=format_datetime(start - timedelta(minutes=i))))
json.dump(liste, open("songs_liste.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
e = html.escape
items = "".join(f"""
  <item>
    <title>{e(f"{x['nr']:02d}. {x['titel']}")}</title>
    <description>{e(x['text'])}</description>
    <content:encoded><![CDATA[<p>{x['text'].replace(chr(10), '<br>')}</p>]]></content:encoded>
    <enclosure url="{BASIS}{x['mp3']}" length="{x['groesse']}" type="audio/mpeg"/>
    <guid isPermaLink="false">computable-songs-song-{slug(x['titel'])}</guid>
    <pubDate>{x['datum']}</pubDate>
    <itunes:image href="{BASIS}{x['jpg']}"/>
    <itunes:episode>{x['nr']}</itunes:episode>
    <itunes:duration>{x['dauer']}</itunes:duration>
    <itunes:explicit>false</itunes:explicit>
  </item>""" for x in liste)
open("songs.xml", "w", encoding="utf8").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Corollary – Minimum Viable Album (die Songs zu Computable Songs)</title>
  <link>{BASIS}</link>
  <atom:link href="{BASIS}songs.xml" rel="self" type="application/rss+xml"/>
  <language>en</language>
  <description>„Minimum Viable Album“, das erste Album von Corollary: nur die Musik zum Podcast „Computable Songs – Vertonte Informatik“: Songs über Informatik von der fiktiven Band Corollary, musikalisch vom Britpop angehaucht. Musik KI-generiert mit ACE-Step (Apache 2.0); Idee, Texte und Arrangement: David Sabel mit Claude.</description>
  <itunes:author>Corollary</itunes:author>
  <itunes:type>serial</itunes:type>
  <itunes:image href="{BASIS}album.jpg"/>
  <image><url>{BASIS}album.jpg</url><title>Corollary – Minimum Viable Album</title><link>{BASIS}</link></image>
  <itunes:category text="Music"/>
  <itunes:explicit>false</itunes:explicit>{items}
</channel>
</rss>
""")
print(len(liste), "Songs")

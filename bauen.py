"""Erzeugt feed.xml (Podcast-RSS) und index.html aus FOLGEN. Aufruf: python3 bauen.py"""
import os, subprocess, html
from email.utils import format_datetime
from datetime import datetime, timezone
BASIS = "https://davidsabel.github.io/computable-songs/"
TITEL = "Computable Songs – Vertonte Informatik"
BESCHR = ("Informatik zum Hören: LEMMA, der Droide aus dem Droid Examiner, bespricht mit Studis je ein Thema "
          "der Informatik – vom Halteproblem bis zum Lambda-Kalkül. Am Ende jeder Folge läuft der passende Song.")
HINWEIS = ("Stimmen und Musik sind KI-generiert: Sprache mit Chatterbox (Resemble AI, MIT), Stimmvorlagen aus "
           "Multilingual LibriSpeech (CC-BY 4.0), Musik mit ACE-Step (Apache 2.0). Idee, Texte und Arrangement: "
           "David Sabel mit Claude.")
FOLGEN = [  # (Datei, Titel, Beschreibung, Datum)
    ("folge_01_halting.mp3", "Folge 1: The Halting Song",
     "LEMMA und Elif sprechen über das Halteproblem: Warum es kein Programm geben kann, das für jedes Programm "
     "entscheidet, ob es anhält – mit Diagonalargument Schritt für Schritt. Danach: „The Halting Song“.",
     datetime(2026, 12, 27, 20, 0, tzinfo=timezone.utc)),
]
def dauer(p):
    s = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                             capture_output=True, text=True).stdout); return f"{int(s//60)}:{int(s%60):02d}"
e = html.escape
items = "".join(f"""
  <item>
    <title>{e(t)}</title>
    <description>{e(b)}</description>
    <enclosure url="{BASIS}{f}" length="{os.path.getsize(f)}" type="audio/mpeg"/>
    <guid isPermaLink="false">computable-songs-{f}</guid>
    <pubDate>{format_datetime(d)}</pubDate>
    <itunes:duration>{dauer(f)}</itunes:duration>
    <itunes:explicit>false</itunes:explicit>
  </item>""" for f, t, b, d in reversed(FOLGEN))
open("feed.xml", "w").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{e(TITEL)}</title>
  <link>{BASIS}</link>
  <atom:link href="{BASIS}feed.xml" rel="self" type="application/rss+xml"/>
  <language>de</language>
  <description>{e(BESCHR + " " + HINWEIS)}</description>
  <itunes:author>David Sabel</itunes:author>
  <itunes:image href="{BASIS}cover.jpg"/>
  <image><url>{BASIS}cover.jpg</url><title>{e(TITEL)}</title><link>{BASIS}</link></image>
  <itunes:category text="Education"/>
  <itunes:explicit>false</itunes:explicit>{items}
</channel>
</rss>
""")
liste = "".join(f"""<article><h2>{e(t)}</h2><p>{e(b)}</p><audio controls preload="none" src="{f}"></audio></article>"""
                for f, t, b, d in reversed(FOLGEN))
open("index.html", "w").write(f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TITEL)}</title><link rel="icon" href="favicon.png"><link rel="alternate" type="application/rss+xml" href="feed.xml">
<style>
body{{margin:0;font-family:system-ui,sans-serif;background:linear-gradient(#0c1228,#341a5a);color:#eef;min-height:100vh}}
main{{max-width:760px;margin:auto;padding:24px}} header{{display:flex;gap:24px;align-items:center;flex-wrap:wrap}}
header img{{width:220px;border-radius:16px;box-shadow:0 8px 30px #0008}} h1{{margin:0 0 8px}} a{{color:#8cf}}
article{{background:#ffffff12;border-radius:14px;padding:16px 20px;margin:20px 0}} audio{{width:100%}}
.feed{{background:#ffffff1a;padding:10px 14px;border-radius:10px;font-family:monospace;word-break:break-all}}
small{{color:#aab}}
</style></head><body><main>
<header><img src="cover.jpg" alt="Cover: CS – Computable Songs"><div><h1>Computable Songs</h1><p>Vertonte Informatik</p></div></header>
<p>{e(BESCHR)}</p>
<p><b>Abonnieren:</b> In einer Podcast-App (z.&nbsp;B. AntennaPod, Pocket Casts, Apple Podcasts) „Podcast per URL hinzufügen“ wählen und diese Adresse eintragen:</p>
<p class="feed">{BASIS}feed.xml</p>
{liste}
<p><small>{e(HINWEIS)}</small></p>
</main></body></html>
""")
print("feed.xml und index.html gebaut,", len(FOLGEN), "Folge(n)")

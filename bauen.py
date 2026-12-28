"""Erzeugt feed.xml (Podcast-RSS) und index.html aus FOLGEN. Aufruf: python3 bauen.py"""
import os, subprocess, html
from email.utils import format_datetime
from datetime import datetime, timezone
BASIS = "https://davidsabel.github.io/computable-songs/"
TITEL = "Computable Songs – Vertonte Informatik"
BESCHR = ("Informatik zum Hören: LEMMA bespricht mit Gästen je ein Thema "
          "der Informatik – vom Halteproblem bis zum Lambda-Kalkül. Am Ende jeder Folge läuft der passende Song, gespielt von LEMMAs Band Corollary, musikalisch vom Britpop angehaucht.")
HINWEIS = ("Stimmen und Musik sind KI-generiert: Sprache mit Qwen3-TTS (Alibaba, Apache 2.0), die Stimmen von LEMMA "
           "und den Gästen sind aus Textbeschreibungen entworfen und gehören keiner echten Person. Musik mit ACE-Step "
           "(Apache 2.0), gespielt von der fiktiven Band Corollary. Idee, Texte und Arrangement: David Sabel mit Claude.")
D = lambda tag, h: datetime(2026, 12, tag, h, 0, tzinfo=timezone.utc)
FOLGEN = [  # (Datei, Titel, Beschreibung, Datum)
    ("folge_01_halting_v6.mp3", "Folge 1: The Halting Song",
     "Die erste Folge: LEMMA stellt den Podcast vor und spricht mit Elif über das Halteproblem – von Hilberts "
     "Entscheidungsproblem und Turings Aufsatz von 1936 über das Diagonalargument bis zu Praxis, Semi-Entscheidbarkeit, "
     "KI und Quantencomputern. Danach: „The Halting Song“.", D(27, 20)),
    ("folge_02_turing_v2.mp3", "Folge 2: Turing Complete",
     "LEMMA und Kofi über die Turingmaschine, die universelle Maschine, die Church-Turing-These und warum fast jede "
     "Programmiersprache – und manches Spiel – Turing-mächtig ist. Danach: „Turing Complete“.", D(28, 12)),
    ("folge_03_lambda_v2.mp3", "Folge 3: Lambda Calculus",
     "LEMMA und Mei über Alonzo Church, den Lambda-Kalkül, Beta-Reduktion und warum Funktionen allein schon "
     "alles berechnen können. Danach: „Lambda Calculus“.", D(28, 13)),
    ("folge_04_kontext_v2.mp3", "Folge 4: Contextual Equivalence",
     "LEMMA und Robin über die Frage, wann zwei Programme wirklich gleich sind: Kontexte, Beobachtungen, "
     "Nichtdeterminismus und Compiler. Danach: „Contextual Equivalence“.", D(28, 14)),
    ("folge_05_fp_v2.mp3", "Folge 5: Functional Programming Ballad",
     "LEMMA und Ben über funktionale Programmierung: reine Funktionen, Haskell, Rekursion statt "
     "Schleifen und warum das heute überall auftaucht. Danach: die Ballade.", D(28, 15)),
    ("folge_06_pnp_v2.mp3", "Folge 6: P versus NP",
     "LEMMA und Sam über das berühmteste offene Problem der Informatik: P, NP, NP-Vollständigkeit, "
     "und was man in der Praxis mit schweren Problemen macht. Danach: „P versus NP“.", D(28, 16)),
    ("folge_07_invariant_v3.mp3", "Folge 7: Invariant",
     "LEMMA und Lea über Schleifeninvarianten, Hoare-Logik, partielle und totale Korrektheit und warum Testen "
     "allein nicht reicht. Danach das Liebeslied „Invariant“.", D(28, 17)),
    ("folge_08_recursion_v2.mp3", "Folge 8: Recursion (Base Case)",
     "LEMMA und Kim über Rekursion, Basisfall, Stack Overflow, vollständige Induktion, die Türme von Hanoi und "
     "dynamische Programmierung. Danach: „Recursion“.", D(28, 18)),
    ("folge_09_goedel_v2.mp3", "Folge 9: Undecidable Heart",
     "LEMMA und Alex über Kurt Gödel, die Unvollständigkeitssätze, wahre aber unbeweisbare Aussagen und den "
     "Zusammenhang mit dem Halteproblem. Danach: „Undecidable Heart“.", D(28, 19)),
    ("folge_10_garbage.mp3", "Folge 10: Garbage Collector",
     "LEMMA und Mia über Speicherverwaltung: Speicherlecks, Mark and Sweep, Referenzzählen, Generationen und "
     "Speichersicherheit. Danach das Trennungslied „Garbage Collector“.", D(28, 20)),
    ("folge_11_ki_v2.mp3", "Folge 11: Did We Code Ourselves Away?",
     "LEMMA mit Elif, Kofi und Mei über künstliche Intelligenz: vom Turing-Test über ELIZA bis zu heutigen "
     "Sprachmodellen, den Grenzen des Berechenbaren und der Zukunft der Informatik. Danach: „Did We Code Ourselves Away?“.", D(28, 21)),
    ("folge_12_hello_v2.mp3", "Folge 12: Hello, World (Reprise)",
     "Das Staffelfinale: LEMMA und Elif blicken auf alle Folgen zurück – und auf das allererste Programm. "
     "Danach: „Hello, World“.", D(28, 22)),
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
import json
SONGS = json.load(open("songs_liste.json", encoding="utf8")) if os.path.exists("songs_liste.json") else []
songliste = "".join(f"""<div class="song"><img src="{x['jpg']}" alt=""><div class="sd"><b>{x['nr']:02d}. {e(x['titel'])}</b> <small>{x['dauer']}</small>
<audio controls preload="none" src="{x['mp3']}"></audio><details><summary>Liedtext</summary><pre>{e(x['text'])}</pre></details></div></div>""" for x in SONGS)
liste = "".join(f"""<article><h2>{e(t)}</h2><p>{e(b)}</p><audio controls preload="none" src="{f}"></audio><div class="tempo">Tempo: <button data-r="1" class="an">1×</button><button data-r="1.25">1,25×</button><button data-r="1.5">1,5×</button><button data-r="2">2×</button></div></article>"""
                for f, t, b, d in reversed(FOLGEN))
open("index.html", "w").write(f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TITEL)}</title><link rel="icon" href="favicon.png"><link rel="alternate" type="application/rss+xml" href="feed.xml">
<style>
body{{margin:0;font-family:system-ui,sans-serif;background:#0b0b0b;color:#eef;min-height:100vh}}
main{{max-width:760px;margin:auto;padding:24px}} header{{display:flex;gap:24px;align-items:center;flex-wrap:wrap}}
header img{{width:220px;border-radius:16px;box-shadow:0 8px 30px #0008}} h1{{margin:0 0 8px}} a{{color:#ff4b4b}}
article{{background:#ffffff12;border-radius:14px;padding:16px 20px;margin:20px 0}} audio{{width:100%}}
.feed{{background:#ffffff1a;padding:10px 14px;border-radius:10px;font-family:monospace;word-break:break-all}}
small{{color:#aab}}
.qr{{display:flex;gap:14px;align-items:center;flex-wrap:wrap}} .qr img{{width:110px;border-radius:6px}} .qr .feed{{flex:1}}
.song{{display:flex;gap:16px;align-items:flex-start;background:#ffffff0d;border-radius:12px;padding:12px;margin:12px 0}} .song img{{width:110px;border-radius:8px}} .sd{{flex:1}} .sd audio{{margin:6px 0}} pre{{white-space:pre-wrap;font-family:inherit;color:#ccc;font-size:.92em}} summary{{cursor:pointer;color:#ff6b6b}} h2#songs{{margin-top:40px}}
.tempo{{margin-top:8px;color:#bbb;font-size:.9em}} .tempo button{{margin-left:6px;background:#2a2a2a;color:#eee;border:1px solid #555;border-radius:8px;padding:4px 10px;cursor:pointer}} .tempo button.an{{background:#c62828;border-color:#e53935}}
</style></head><body><main>
<header><img src="cover.jpg" alt="Cover: CS – Computable Songs"><div><h1>Computable Songs</h1><p>Vertonte Informatik</p></div></header>
<p>{e(BESCHR)}</p>
<p><b>Abonnieren:</b> In einer Podcast-App (z.&nbsp;B. AntennaPod, Pocket Casts, Apple Podcasts) „Podcast per URL hinzufügen“ wählen und diese Adresse eintragen:</p>
<div class="qr"><img src="qr_feed.png" alt="QR-Code Podcast-Feed"><p class="feed">{BASIS}feed.xml</p></div>
{liste}
<h2 id="songs">Die Songs: Corollary – „Minimum Viable Album“</h2>
<p>Alle Songs aus dem Podcast ohne Gespräch, als eigener Feed zum Abonnieren:</p>
<div class="qr"><img src="qr_songs.png" alt="QR-Code Song-Feed"><p class="feed">{BASIS}songs.xml</p></div>
{songliste}
<p><small>{e(HINWEIS)}</small></p>
<div class="qr"><img src="qr_seite.png" alt="QR-Code Webseite"><p><small>Diese Seite auf dem Handy öffnen</small></p></div>
<p><small><a href="https://davidsabel.de">Impressum &amp; Datenschutz: davidsabel.de</a></small></p>
</main><script>
document.querySelectorAll("article").forEach(a=>{{const au=a.querySelector("audio");
a.querySelectorAll(".tempo button").forEach(b=>b.onclick=()=>{{au.playbackRate=+b.dataset.r;au.defaultPlaybackRate=+b.dataset.r;
a.querySelectorAll(".tempo button").forEach(x=>x.classList.toggle("an",x===b));}});}});
</script></body></html>
""")
print("feed.xml und index.html gebaut,", len(FOLGEN), "Folge(n)")

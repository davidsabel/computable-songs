"""Schreibt songs.xml aus songs_liste.json: nur Songs, deren Folge schon erschienen ist, mit deren Datum."""
import html, re
from email.utils import format_datetime
from termine import jetzt, song_termin, hole
BASIS = "https://davidsabel.github.io/computable-songs/"
def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
def schreibe(alle):
    liste = [dict(x, datum=format_datetime(song_termin(x["titel"]))) for x in alle if song_termin(x["titel"]) <= jetzt()]
    liste.sort(key=lambda x: song_termin(x["titel"]), reverse=True)
    for x in liste: hole(x["mp3"])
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
    return liste

"""Veröffentlichungsplan: jeden Samstag um 0 Uhr (Berliner Zeit) eine Folge und ihr Song.
Sichtbar ist nur, was schon erschienen ist. Zum Testen: Umgebungsvariable JETZT=2027-01-16T00:00."""
import os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
BERLIN = ZoneInfo("Europe/Berlin")
START = datetime(2027, 1, 2, 0, 0, tzinfo=BERLIN)
# Reihenfolge der Folgen (Schlüssel im Dateinamen) und der Song, der mit ihr erscheint
REIHE = [("halting", "The Halting Song"), ("turing", "Turing Complete"), ("lambda", "Lambda Calculus"),
         ("ki", "Did We Code Ourselves Away?"), ("fp", "Functional Programming Ballad"), ("recursion", "Recursion (Base Case)"),
         ("invariant", "Invariant"), ("kontext", "Contextual Equivalence"), ("pnp", "P versus NP"),
         ("goedel", "Undecidable Heart"), ("garbage", "Garbage Collector"), ("hello", "Hello, World (Reprise)")]
def termin(i: int) -> datetime:
    """Erscheinungszeit der i-ten Folge (0-basiert); Wochen in Berliner Ortszeit, also auch über die Zeitumstellung um 0 Uhr."""
    d = START.date() + timedelta(weeks=i); return datetime(d.year, d.month, d.day, 0, 0, tzinfo=BERLIN)
def jetzt() -> datetime:
    j = os.environ.get("JETZT"); return datetime.fromisoformat(j).replace(tzinfo=BERLIN) if j else datetime.now(BERLIN)
def song_termin(titel: str) -> datetime:
    return termin([s for _, s in REIHE].index(titel))


def hole(datei):
    """Erschienene Datei aus dem privaten Dateien-Repo (Ordner dateien/) ins öffentliche Repo kopieren."""
    import os, shutil
    if not os.path.exists(datei):
        os.makedirs(os.path.dirname(datei) or ".", exist_ok=True)
        shutil.copy2(os.path.join("dateien", datei), datei)

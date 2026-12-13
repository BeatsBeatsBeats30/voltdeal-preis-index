#!/usr/bin/env python3
"""Rechnet die Kennzahlen des VoltDeal Preis-Index aus einer Angebotsliste nach.

  python3 preisindex.py                                     # aktuelle Liste von voltdeal.de
  python3 preisindex.py daten/preis-index-cyber-monday-2026.csv

Nur Standardbibliothek. Format der CSV: UTF-8 mit BOM, Semikolon, Dezimalkomma.
"""
import csv
import io
import sys
import urllib.request
from collections import defaultdict

URL = "https://www.voltdeal.de/preis-index.csv"
TOLERANZ = 0.01       # +/- 1 % gilt als "gleich wie das 30-Tage-Tief"
MIN_KATEGORIE = 15    # darunter keine Werte je Kategorie


def lade(quelle):
    if quelle.startswith("https://"):
        anfrage = urllib.request.Request(quelle, headers={"User-Agent": "voltdeal-preis-index"})
        with urllib.request.urlopen(anfrage, timeout=60) as antwort:
            text = antwort.read().decode("utf-8-sig")
    else:
        with open(quelle, encoding="utf-8-sig", newline="") as datei:
            text = datei.read()
    zeilen = list(csv.DictReader(io.StringIO(text), delimiter=";"))
    if not zeilen or "tief_30_tage_eur" not in zeilen[0]:
        sys.exit("Keine Angebotsliste: Diese Datei enthält schon fertige Kennzahlen je Kategorie.")
    return zeilen


def zahl(wert):
    return float(wert.replace(",", "."))


def kennzahlen(angebote):
    n = len(angebote)
    guenstiger = teurer = 0
    beworben = ersparnis = 0.0
    for a in angebote:
        preis, tief = zahl(a["preis_eur"]), zahl(a["tief_30_tage_eur"])
        guenstiger += preis < tief * (1 - TOLERANZ)
        teurer += preis > tief * (1 + TOLERANZ)
        beworben += zahl(a["beworbener_rabatt_prozent"])
        ersparnis += max(0.0, (tief - preis) / tief * 100)
    return n, beworben / n, ersparnis / n, guenstiger / n * 100, (n - guenstiger - teurer) / n * 100, teurer / n * 100


def main():
    angebote = lade(sys.argv[1] if len(sys.argv) > 1 else URL)
    gruppen = defaultdict(list)
    for a in angebote:
        gruppen[a["kategorie"]].append(a)
    print(f"Stand: {angebote[0]['stand']}")
    print(f"{'Bereich':<16}{'Angebote':>9}{'beworben':>10}{'Ersparnis':>11}{'darunter':>10}{'gleich':>8}{'vorher niedriger':>18}")
    for name, liste in [("Gesamt", angebote)] + sorted(gruppen.items(), key=lambda g: -len(g[1])):
        if name != "Gesamt" and len(liste) < MIN_KATEGORIE:
            continue
        n, b, e, g, s, t = kennzahlen(liste)
        print(f"{name:<16}{n:>9}{b:>9.1f}%{e:>10.1f}%{g:>9.0f}%{s:>7.0f}%{t:>17.0f}%")


if __name__ == "__main__":
    main()

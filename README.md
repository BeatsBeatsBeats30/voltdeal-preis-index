# VoltDeal Preis-Index

Wie viel ist ein Streichpreis wert? Der [VoltDeal Preis-Index](https://www.voltdeal.de/preis-index) vergleicht beworbene Rabatte auf Technik mit dem niedrigsten Preis, den VoltDeal für dasselbe Angebot in den bis zu 30 Tagen davor selbst erfasst hat.

Hier liegen die eingefrorenen Berichte als CSV und ein kleines Skript, mit dem sich die Kennzahlen aus einer Angebotsliste nachrechnen lassen.

**English:** Frozen reports of the VoltDeal Price Index (tech offers from selected German online shops, strike-through price compared with the lowest price we recorded for the same offer in up to 30 days before) plus a small script to recompute the figures. Column names are German. [English page](https://www.voltdeal.de/en/price-index)

## Berichte

| Bericht | Angebote | Beworbener Rabatt (Ø) | Ersparnis ggü. 30-Tage-Tief (Ø) | Günstiger als in den 30 Tagen davor | Datei |
|---|---|---|---|---|---|
| [Oktober 2026](https://www.voltdeal.de/preis-index/2026-10) | 152 | 22,68 % | 0,04 % | 1 % | [CSV](daten/preis-index-2026-10.csv) |
| [November 2026](https://www.voltdeal.de/preis-index/2026-11) | 457 | 28,49 % | 0,26 % | 2 % | [CSV](daten/preis-index-2026-11.csv) |
| [Black Friday 2026](https://www.voltdeal.de/preis-index/black-friday-2026) | 1062 | 31,68 % | 0,14 % | 2 % | [CSV](daten/preis-index-black-friday-2026.csv) |
| [Cyber Monday 2026](https://www.voltdeal.de/preis-index/cyber-monday-2026) | 416 | 28,9 % | 0,3 % | 3 % | [CSV](daten/preis-index-cyber-monday-2026.csv), ohne eBay |

Beide Monatsdateien und der Black-Friday-Bericht enthalten Kennzahlen je Kategorie. Der Cyber-Monday-Bericht enthält die einzelnen Angebote.

## Nachrechnen

Python 3, keine weiteren Pakete:

```
python3 preisindex.py                                            # aktuelle Angebotsliste von voltdeal.de
python3 preisindex.py daten/preis-index-cyber-monday-2026.csv    # eingefrorene Angebotsliste
```

Je Angebot rechnet das Skript so:

1. **Ersparnis** = (30-Tage-Tief − Preis) ÷ 30-Tage-Tief, mindestens 0.
2. **Einordnung:** mehr als 1 % unter dem Tief = günstiger, mehr als 1 % darüber = vorher schon niedriger, sonst gleich.
3. **Kennzahl** = Durchschnitt über alle Angebote, je Kategorie erst ab 15 Angeboten.

Welche Angebote in den Index kommen und wie das 30-Tage-Tief entsteht, steht in der [Methodik](https://www.voltdeal.de/methodik).

## Grenzen

- Ausschnitt der Partnershops von VoltDeal, keine Marktgesamtheit und keine Aussage über einzelne Händler. Notebooksbilliger ist ausgenommen, weil der Feed keine verlässlichen Streichpreise liefert.
- Der Preisverlauf beginnt im September 2026. Je Angebot liegen mindestens 7 erfasste Tage vor (Spalte `erfasste_tage`), Abgleich etwa alle 3 Stunden, nicht lückenlos.
- Ein Streichpreis kann eine UVP sein (Spalte `streichpreis_art`). Eine UVP ist keine Preissenkung.
- Seit 02.12.2026 zählt je Vortag der niedrigste in mindestens zwei Abgleichen gesehene Preis, vorher der zuletzt erfasste. Werte vor und nach diesem Datum sind nur eingeschränkt vergleichbar.
- Der Cyber-Monday-Bericht wurde erst am Morgen des 01.12.2026 eingefroren. Einige Aktionen waren da schon beendet.
- In der Cyber-Monday-Datei fehlen eBay-Angebote. Die Werte auf der Webseite weichen deshalb etwas ab.

## Daten anderswo

[Zenodo (DOI 10.5281/zenodo.24235230)](https://doi.org/10.5281/zenodo.24235230) · [Hugging Face](https://huggingface.co/datasets/voltdeal/voltdeal-preis-index) · [Kaggle](https://www.kaggle.com/datasets/voltdeal/voltdeal-preis-index-technik-rabatte-de)

## Lizenz und Herausgeber

Daten: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), Quellenangabe „VoltDeal Preis-Index“ mit Link auf https://www.voltdeal.de/preis-index. Skript: [MIT](LICENSE-CODE).

Herausgeber ist [VoltDeal](https://www.voltdeal.de), ein Preis-Check für Technik aus Deutschland. VoltDeal finanziert sich über Partnerlinks zu Shops, in diesem Repo gibt es keine. [Impressum](https://www.voltdeal.de/impressum.html)

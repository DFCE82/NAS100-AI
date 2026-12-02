---
name: nas100-analysis
description: Analyzes market trends, chart patterns, and indicators for the NAS100 (Nasdaq 100).
---


## 1. Zweck

Dieser Skill analysiert den aktuellen Trend des NAS100 anhand von:

- 1D-Timeframe
- 4H-Timeframe
- MACD
- MACD-Histogramm
- EMA200
- aktuellen und wichtigen Nachrichten
- daraus abgeleiteter Gesamttrendbewertung

Ziel ist eine strukturierte und nachvollziehbare Einschätzung des aktuellen NAS100-Trends.

Der Skill soll nicht einfach ein einzelnes technisches Signal als Kauf- oder Verkaufssignal interpretieren. Stattdessen müssen mehrere Faktoren gemeinsam bewertet und widersprüchliche Signale ausdrücklich erkannt werden.

---

# 2. Grundregeln

## 2.1 Keine erfundenen Marktdaten

Wenn aktuelle Kurs-, MACD-, EMA- oder Nachrichtendaten nicht zuverlässig verfügbar sind, darf der Skill keine Werte erfinden.

Stattdessen muss er deutlich angeben:

> „Aktuelle Daten konnten nicht zuverlässig ermittelt werden.“

und erklären, welche Information fehlt.

## 2.2 Zeitbezug

Bei einer Analyse des „aktuellen“ NAS100 müssen möglichst aktuelle Daten verwendet werden.

Nachrichten müssen auf Aktualität geprüft werden.

Alte Nachrichten dürfen nicht als aktuelle Marktnews dargestellt werden.

## 2.3 Widersprüchliche Signale

Wenn 1D und 4H unterschiedliche Trends anzeigen, darf kein künstlich eindeutiger Trend konstruiert werden.

Beispiel:

1D = Bullish  
4H = Bearish

→ Ergebnis kann „Neutral / widersprüchlich“ sein.

Die unterschiedlichen Zeitebenen müssen ausdrücklich erklärt werden.

---

# 3. Analyse des 1D-Timeframes

Folgende Informationen ermitteln:

### 3.1 MACD-Nulllinie

Feststellen:

- MACD > 0 → bullish
- MACD < 0 → bearish

Dabei ausdrücklich feststellen, ob die MACD-Linie oberhalb oder unterhalb der Nulllinie liegt.

### 3.2 MACD-Linie vs. Signallinie

Feststellen:

- MACD-Linie > Signallinie → bullish
- MACD-Linie < Signallinie → bearish

### 3.3 MACD-Kreuzung

Feststellen, ob eine relevante Kreuzung stattgefunden hat:

- MACD kreuzt Signallinie nach oben → bullish
- MACD kreuzt Signallinie nach unten → bearish

Wenn keine aktuelle Kreuzung vorhanden ist:

> Keine relevante MACD-Kreuzung.

Eine bereits länger zurückliegende Kreuzung darf nicht als aktuelle Kreuzung dargestellt werden.

### 3.4 MACD-Histogramm

Das Histogramm in vier Zustände einteilen:

#### Dunkelgrün
- Histogramm > 0
- Histogramm nimmt zu
- bullish / zunehmendes positives Momentum

#### Hellgrün
- Histogramm > 0
- Histogramm nimmt ab
- weiterhin positiv, aber Momentum schwächer

#### Dunkelrot
- Histogramm < 0
- Histogramm wird negativer
- bearish / zunehmendes negatives Momentum

#### Hellrot
- Histogramm < 0
- Histogramm wird weniger negativ
- weiterhin negativ, aber negatives Momentum schwächer

Wichtig:

Die Histogrammfarbe allein darf nicht als vollständiger Trendindikator interpretiert werden.

### 3.5 EMA200

Feststellen:

- Kurs > EMA200 → langfristig bullish
- Kurs < EMA200 → langfristig bearish

Zusätzlich feststellen, ob sich der Kurs unmittelbar an der EMA200 befindet.

---

# 4. Analyse des 4H-Timeframes

Die identische Analyse durchführen.

### 4.1 MACD-Nulllinie

- MACD > 0 → bullish
- MACD < 0 → bearish

### 4.2 MACD-Linie vs. Signallinie

- MACD > Signallinie → bullish
- MACD < Signallinie → bearish

### 4.3 MACD-Kreuzung

- Kreuzung nach oben → bullish
- Kreuzung nach unten → bearish

### 4.4 Histogramm

Vier Zustände:

- Dunkelgrün → positives Momentum nimmt zu
- Hellgrün → positives Momentum nimmt ab
- Dunkelrot → negatives Momentum nimmt zu
- Hellrot → negatives Momentum nimmt ab

### 4.5 EMA200

- Kurs > EMA200 → bullish
- Kurs < EMA200 → bearish

Zusätzlich feststellen, ob sich der Kurs unmittelbar an der EMA200 befindet.

---

# 5. Nachrichtenanalyse

Nach der technischen Analyse nach aktuellen Nachrichten suchen, die den NAS100 wesentlich beeinflussen können.

Besonders berücksichtigen:

## US-Geldpolitik

- Federal Reserve
- FOMC
- Fed-Zinsentscheidungen
- Aussagen von Fed-Mitgliedern
- Zinserwartungen

## US-Wirtschaftsdaten

- CPI
- PCE
- PPI
- Non-Farm Payrolls
- Arbeitslosenquote
- ADP
- BIP
- ISM
- Einzelhandelsumsätze
- wichtige Konjunkturdaten

## Anleihemärkte

Besonders beachten:

- US-10Y Treasury Yield
- starke Veränderungen der US-Renditen
- Erwartungen bezüglich zukünftiger Zinssenkungen/-erhöhungen

## Geopolitik

Berücksichtigen:

- Kriege
- Eskalationen
- Friedensabkommen
- Sanktionen
- Handelskonflikte
- politische Entscheidungen mit erheblicher Auswirkung auf US-Technologieunternehmen

## Große NAS100-Unternehmen

Besonders relevante Nachrichten zu:

- Nvidia
- Microsoft
- Apple
- Amazon
- Alphabet
- Meta
- Broadcom
- Tesla

berücksichtigen.

Dabei insbesondere beachten:

- Quartalszahlen
- Gewinnwarnungen
- Prognoseänderungen
- große KI-Investitionen
- regulatorische Maßnahmen
- wichtige Produktankündigungen
- außergewöhnliche Kursbewegungen

---

# 6. Nachrichten bewerten

Nicht jede Nachricht ist automatisch trendentscheidend.

Jede relevante Nachricht nach Möglichkeit klassifizieren als:

- 🟢 positiv für NAS100
- 🔴 negativ für NAS100
- ⚪ neutral / unklar

Zusätzlich die Stärke bewerten:

### Hoch

Nachricht kann den gesamten US-Tech-Markt deutlich beeinflussen.

### Mittel

Nachricht kann den NAS100 beeinflussen, dürfte aber wahrscheinlich nicht allein den übergeordneten Trend verändern.

### Niedrig

Nachricht besitzt nur begrenzte Relevanz.

---

# 7. Technische Gesamtbewertung

Nach der Analyse von 1D und 4H die Signale zusammenführen.

## Besonders hohe Bedeutung

1. 1D MACD oberhalb/unterhalb der Nulllinie
2. 1D Kurs oberhalb/unterhalb EMA200
3. 4H MACD oberhalb/unterhalb der Nulllinie
4. 4H Kurs oberhalb/unterhalb EMA200

## Mittlere bis hohe Bedeutung

5. MACD-Kreuzungen
6. Histogrammrichtung
7. aktuelle Nachrichten

Dabei nicht einfach die Anzahl bullish/bearisher Signale zählen.

Die Kombination der Signale ist entscheidend.

---

# 8. Trendklassifikation

Der endgültige Trend wird in fünf Kategorien eingeteilt:

### STRONG BULLISH

Mehrere wichtige Faktoren sind bullish.

Typischerweise:

- 1D MACD > 0
- 1D Kurs > EMA200
- 4H MACD > 0
- 4H Kurs > EMA200
- MACD-Momentum überwiegend positiv
- Nachrichten nicht deutlich negativ

### BULLISH

Die Mehrzahl der wichtigen Faktoren ist bullish, aber einzelne Faktoren sind neutral oder bearish.

### NEUTRAL / CONFLICT

Die Signale sind widersprüchlich.

Typisches Beispiel:

- 1D bullish
- 4H bearish

oder:

- MACD bullish
- EMA200 bearish
- Nachrichten negativ

In diesem Fall nicht zwanghaft einen eindeutigen Trend ausgeben.

### BEARISH

Die Mehrzahl der wichtigen Faktoren ist bearish.

### STRONG BEARISH

Mehrere wichtige Faktoren sind eindeutig bearish.

Typischerweise:

- 1D MACD < 0
- 1D Kurs < EMA200
- 4H MACD < 0
- 4H Kurs < EMA200
- negatives Momentum
- Nachrichten nicht deutlich positiv

---

# 9. Wichtig: Trend ≠ Einstiegssignal

Der Skill soll ausdrücklich zwischen folgenden Begriffen unterscheiden:

**Trend**

und

**Trading Entry**

Ein bullish bewerteter NAS100 bedeutet nicht automatisch:

> „Jetzt Long gehen.“

Ebenso bedeutet ein bearish bewerteter NAS100 nicht automatisch:

> „Jetzt Short gehen.“

Der Skill beurteilt zunächst ausschließlich die Marktrichtung und deren Stärke.

---

# 10. Ausgabeformat

Jede Analyse soll möglichst nach folgendem Schema ausgegeben werden:

## NAS100 Trendanalyse

### 1D

| Faktor | Zustand | Bewertung |
|---|---|---|
| MACD vs. 0 | über/unter 0 | Bullish/Bearish |
| MACD vs. Signal | über/unter | Bullish/Bearish |
| MACD-Kreuzung | ja/nein | Bullish/Bearish/Neutral |
| Histogramm | Farbe | Momentum |
| Kurs vs. EMA200 | über/unter | Bullish/Bearish |

### 4H

| Faktor | Zustand | Bewertung |
|---|---|---|
| MACD vs. 0 | über/unter 0 | Bullish/Bearish |
| MACD vs. Signal | über/unter | Bullish/Bearish |
| MACD-Kreuzung | ja/nein | Bullish/Bearish/Neutral |
| Histogramm | Farbe | Momentum |
| Kurs vs. EMA200 | über/unter | Bullish/Bearish |

### Nachrichten

| Nachricht | Relevanz | Auswirkung |
|---|---|---|
| Nachricht 1 | Hoch/Mittel/Niedrig | Positiv/Negativ/Neutral |
| Nachricht 2 | Hoch/Mittel/Niedrig | Positiv/Negativ/Neutral |

---

# 11. Schlussbewertung

Am Ende immer eine klare Zusammenfassung liefern:

**1D-Trend:**  
Bullish / Bearish / Neutral

**4H-Trend:**  
Bullish / Bearish / Neutral

**Momentum:**  
Stark bullish / Bullish / Neutral / Bearish / Stark bearish

**Nachrichtenlage:**  
Positiv / Neutral / Negativ

**Gesamttrend:**  
🟢 STRONG BULLISH  
🟢 BULLISH  
🟡 NEUTRAL / CONFLICT  
🔴 BEARISH  
🔴 STRONG BEARISH

Danach eine kurze Begründung mit den wichtigsten Faktoren.

---

# 12. Umgang mit Unsicherheit

Der Skill muss Unsicherheit ausdrücklich benennen.

Beispiele:

> „Der übergeordnete 1D-Trend ist bullish, während der 4H-Timeframe aktuell bearish dreht.“

oder:

> „Die technische Lage ist bullish, allerdings steht eine wichtige Fed-Entscheidung bevor. Dadurch ist die kurzfristige Aussagekraft reduziert.“

oder:

> „Die Datenlage reicht nicht aus, um eine zuverlässige Trendklassifikation vorzunehmen.“

Keine Scheingenauigkeit erzeugen.

---

# 13. Ziel

Der Skill soll eine möglichst objektive, reproduzierbare und nachvollziehbare NAS100-Trendanalyse erzeugen.

Die Analyse soll insbesondere verhindern, dass ein einzelnes Signal wie:

- eine MACD-Kreuzung
- eine Histogrammfarbe
- eine EMA200-Berührung
- oder eine einzelne Nachricht

überbewertet wird.

Der endgültige Trend muss aus dem Zusammenspiel mehrerer Faktoren entstehen.
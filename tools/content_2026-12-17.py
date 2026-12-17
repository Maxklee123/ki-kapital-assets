# -*- coding: utf-8 -*-
# Inhalt 17.12.2026 (Donnerstag) - Saeule: AENGSTE ENTKRAEFTEN
# Kernbefund: Nicht Umfrage, sondern Firmendaten. Ramp Economics Lab und
# Revelio Labs haben die Kartenzahlungen von 21.559 US-Firmen an KI-Anbieter
# mit deren monatlichen Belegschaftsdaten verknuepft, Jan 2021 bis Feb 2026.
# Ergebnis: Die Firmen im obersten Drittel der KI-Ausgaben pro Kopf hatten
# 24 Monate nach Einfuehrung +10,2 % Belegschaft - und +12 % bei den
# Berufseinsteigern. Firmen, die wenig fuer KI ausgaben: kein signifikanter
# Effekt. Der counterintuitive Teil: Der Einsatz von KI korreliert nicht mit
# Abbau, sondern mit Aufbau - und zwar am staerksten dort, wo am meisten
# KI-Geld floss.
# Quelle geprueft: Ramp-Primaerseite ramp.com/data/ai-jobs-impact und
# SSRN-Paper 7024799 (Kharazian/Simon/Stevens, Juni 2026). Zahlen 10,2 /
# 12 / 12,6 / 33,67 $ / 2,78 $ direkt von der Primaerseite.
# EHRLICHKEIT: US-Daten, Ramp-Kundenstamm - tech-lastig, ausdruecklich NICHT
# repraesentativ. Die Adopter wuchsen schon VOR der Einfuehrung schneller:
# Zusammenhang, keine bewiesene Ursache. Nur 24 Monate Beobachtung; die
# Autoren schliessen Umschichtung innerhalb der Firmen auf laengere Sicht
# ausdruecklich nicht aus. Zuwaechse konzentriert im Informationssektor.
# Steht so in src-Zeile und Caption.
# Abgrenzung zu den Vortagen: 16.12. Schulung/Zeitersparnis, 15.12. Schatten-KI,
# 14.12. Gallup-Zeitgefaelle, 13.12. OECD-Stellenabbau (11 vs 12 %),
# 12.12. Befoerderung/Handschrift, 11.12. KI-Agenten, 10.12. IAB-Beschaeftigung.
# Heute erstmals: FIRMENDATEN statt Selbstauskunft - und die Mechanik
# "Kapazitaet statt Tempo": KI vergroessert die Menge machbarer Arbeit.
# Der Workflow zielt deshalb NICHT auf schneller, sondern auf das eine
# Vorhaben, das du bisher abgesagt hast.
DATE = "2026-12-17"
PILLAR = "AENGSTE ENTKRAEFTEN"

NB = "\u00a0"  # geschuetztes Leerzeichen haelt Zahl und Einheit zusammen

SRC = ("Ramp Economics Lab & Revelio Labs, „A New Look at AI’s Impact on "
       "Jobs“ · 21.559 US-Firmen · Jan 2021 – Feb 2026")
SRC2 = ("US-Daten, Ramp-Kundenstamm · nicht repräsentativ, tech-lastig · "
        "Zusammenhang, keine bewiesene Ursache")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

# ---------------------------------------------------------------- REEL A 10:00
REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du hältst dich mit KI zurück, um dich nicht selbst überflüssig zu machen.",
                "green_text": "Die Firmendaten sagen das Gegenteil."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Du glaubst einer Prognose. Es gibt Zahlen.",
                "body": "Nicht gefragt, sondern **gemessen:** Kartenzahlungen an KI-Anbieter, verknüpft mit der monatlichen Belegschaft.",
                "src": SRC,
                "size": 62}),
    ("number", {"kick": "DIE ZAHL",
                "big": "+10,2" + NB + "%",
                "caption": "Belegschaft nach 24 Monaten",
                "body": "So viel **größer** war die Belegschaft der Firmen im obersten Drittel der KI-Ausgaben — zwei Jahre nach der Einführung. **21.559** US-Firmen, Januar 2021 bis Februar 2026.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER ÜBERRASCHT",
                "headline": "Ausgerechnet die Einsteiger-Stellen legten am stärksten zu.",
                "body": "**+12" + NB + "%** bei den Berufseinsteigern. Und die Firmen, die **wenig** für KI ausgaben? **Kein** messbarer Zuwachs. Es wächst dort, wo das KI-Geld hinfließt.",
                "src": SRC,
                "size": 60}),
    ("text",   {"kick": "WAS DAS HEISST — UND WAS NICHT",
                "headline": "KI ersetzt die Arbeit nicht. Sie vergrößert, was machbar wird.",
                "body": "Ehrlich bleibt: **US-Daten**, tech-lastige Stichprobe, und die Firmen wuchsen schon **vorher** schneller. Ein Zusammenhang — kein Beweis. Aber kein Abbau.",
                "src": SRC2,
                "size": 58}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

# ---------------------------------------------------------------- REEL B 14:00
REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du nutzt KI, um dieselbe Arbeit schneller zu machen.",
                "green_text": "Bezahlt wird die Arbeit, die vorher nicht ging."}),
    ("text",   {"kick": "DIE LÜCKE",
                "headline": "Schneller fällt niemandem auf.",
                "body": "Zwei Stunden früher fertig sieht aus wie vorher — nur **leiser.** Sichtbar wird erst das, was vorher **gar nicht** ging.",
                "src": SRC,
                "size": 62}),
    ("number", {"kick": "DIE ZAHL",
                "big": "+10,2" + NB + "%",
                "caption": "mehr Leute, nicht weniger",
                "body": "Firmen im obersten Drittel der KI-Ausgaben wuchsen in 24 Monaten um **10,2" + NB + "%** — Berufseinsteiger **+12" + NB + "%.** KI hat dort nicht Arbeit ersetzt, sondern **mehr Arbeit machbar** gemacht.",
                "src": SRC}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Such nicht die schnellste Aufgabe. Such die abgesagte.",
                "body": "Jeder hat ein Vorhaben, das an **Kapazität** gescheitert ist — nicht am Können. Genau dort entsteht der sichtbare Unterschied.",
                "src": SRC,
                "size": 58}),
    ("steps",  {"kick": "DER KAPAZITÄTS-SATZ — 4 SCHRITTE",
                "title": "Einmal bauen, im nächsten Jour fixe benutzen",
                "steps": [
                    "Absagen sammeln: **„Ich liste dir auf, was ich in den letzten drei Monaten abgelehnt oder verschoben habe, weil die Zeit fehlte: [einfügen]. Sortiere nach sichtbarem Nutzen für mein Team.“**",
                    "Engpass finden: **„Nimm Punkt 1. Zerlege ihn in Arbeitsschritte und markiere den einen Schritt, der die meiste Zeit frisst.“**",
                    "Schritt auslagern: **„Schreib mir eine Anweisung, mit der ich genau diesen Schritt künftig an dich abgebe — mit allem, was du dafür von mir brauchst.“**",
                    "Zusage formulieren: **„Formuliere einen Satz, mit dem ich dieses Vorhaben im Jour fixe anbiete — ohne Versprechen, das ich nicht halten kann.“**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Du brauchst das vor dem nächsten Jour fixe.",
                "save_title": "Sicher dir das für Montag, 9 Uhr",
                "save_sub": "Wenn die Runde fragt, wer was übernimmt."}),
]

# ---------------------------------------------------------------- STORIES
STORY_1 = ("teaser", {"kick": "DONNERSTAG · HEUTE UM 10 UHR",
                      "headline": "Wo am meisten KI-Geld floss, wuchs die Belegschaft am stärksten",
                      "body": "**21.559** US-Firmen, fünf Jahre Daten: Die Firmen im obersten Drittel der KI-Ausgaben hatten nach zwei Jahren **+10,2" + NB + "%** Belegschaft. Bei den Berufseinsteigern **+12" + NB + "%.** Firmen mit wenig KI-Ausgaben: kein messbarer Zuwachs. Um 10 Uhr steht, was daraus für dich folgt.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Was hast du dieses Jahr abgesagt, weil die Zeit fehlte?",
                        "sub": "Tippe die Zahl in die DM — heute Abend schicke ich dir die Vorlage dazu.",
                        "options": ["Eine Auswertung, die niemand macht",
                                    "Ein Thema, das du hättest übernehmen können",
                                    "Etwas Eigenes neben dem Tagesgeschäft"],
                        "badge": "+12 % Einsteiger-Stellen, nicht −12 %"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Der Kapazitäts-Satz",
                  "keyword": "KAPAZITAET",
                  "body": "Vier Zeilen, mit denen du aus einem abgesagten Vorhaben eine Zusage machst, die du halten kannst — und die im nächsten Jour fixe auffällt.",
                  "cta": "SCHREIB MIR KAPAZITAET"})

# ---------------------------------------------------------------- CAPTIONS
Q = ("Quelle: Ramp Economics Lab und Revelio Labs, „A New Look at AI’s Impact on Jobs: "
     "Firm-Level AI Spending and Workforce Adjustment“ (Kharazian, Simon, Stevens), Juni 2026, "
     "SSRN 7024799. 21.559 US-Firmen, monatlich von Januar 2021 bis Februar 2026; "
     "Kartenzahlungen an KI-Anbieter verknüpft mit monatlichen Belegschaftsdaten.")

E = ("Einordnung: US-Daten aus dem Ramp-Kundenstamm — tech-lastig und ausdrücklich nicht "
     "repräsentativ. Die Firmen, die KI einführten, wuchsen schon vorher schneller als die "
     "anderen; das ist ein Zusammenhang, keine bewiesene Ursache. Beobachtet wurden nur die "
     "ersten 24 Monate, und die Autoren schließen Umschichtung innerhalb der Firmen auf längere "
     "Sicht ausdrücklich nicht aus. Die Zuwächse liegen vor allem im Informationssektor.")

TAGS_A = "#kiimjob #jobangst #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """Wo am meisten KI-Geld floss, wuchs die Belegschaft am stärksten.

Nicht gefragt, sondern gemessen: 21.559 US-Firmen, fünf Jahre lang, Kartenzahlungen an KI-Anbieter neben den monatlichen Belegschaftsdaten.

Die Firmen im obersten Drittel der KI-Ausgaben hatten zwei Jahre nach der Einführung 10,2 Prozent mehr Leute. Bei den Berufseinsteigern 12 Prozent mehr.

Die Firmen, die wenig für KI ausgaben, wuchsen gar nicht messbar.

Um 10 Uhr steht im Reel, was daraus für dich folgt.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du hältst dich mit KI zurück, um dich nicht selbst überflüssig zu machen. Die Firmendaten sagen das Gegenteil.

Fast alles über KI und Arbeitsplätze ist Prognose oder Umfrage. Das hier ist keines von beidem.

Ramp und Revelio Labs haben die Kartenzahlungen von 21.559 US-Firmen an KI-Anbieter genommen und direkt neben deren monatliche Belegschaftsdaten gelegt. Januar 2021 bis Februar 2026. Keine Einschätzung, keine Selbstauskunft — Buchungen und Köpfe.

Das Ergebnis: Die Firmen im obersten Drittel der KI-Ausgaben pro Kopf hatten 24 Monate nach der Einführung 10,2 Prozent mehr Beschäftigte als vergleichbare Firmen, die später einstiegen.

Und jetzt der Teil, der das Bild dreht: Ausgerechnet die Einsteiger-Stellen legten am stärksten zu, um 12 Prozent. Genau die Stellen, die in jeder Schlagzeile als erste verschwinden sollen.

Die Gegenprobe steht in derselben Auswertung: Firmen, die nur wenig für KI ausgaben, zeigten keinen messbaren Zuwachs. Es wächst dort, wo das Geld hinfließt.

Was ich daraus nicht lese: dass KI Stellen schafft. Diese Firmen wuchsen schon vorher schneller — ein Zusammenhang, kein Beweis.

Was ich daraus lese: In den Häusern, die am meisten auf KI setzen, ist die Belegschaft nicht geschrumpft. KI hat dort offenbar nicht Arbeit ersetzt, sondern mehr Arbeit machbar gemacht.

Und genau daran hängt dein Teil. Um 14 Uhr steht, wie du das für dich nutzt.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """Öffne das am Montag um 9 — wenn die Runde fragt, wer was übernimmt, und du wieder nichts anbietest.

Du nutzt KI, um dieselbe Arbeit schneller zu machen. Bezahlt wird die Arbeit, die vorher nicht ging.

Zwei Stunden früher fertig sieht für alle anderen aus wie vorher, nur leiser. Niemand im Haus merkt, dass du schneller geworden bist. Gemerkt wird nur, was vorher gar nicht stattgefunden hat.

Die Zahl dahinter: In den Firmen mit den höchsten KI-Ausgaben pro Kopf wuchs die Belegschaft in 24 Monaten um 10,2 Prozent, bei den Berufseinsteigern um 12 Prozent. 21.559 US-Firmen, fünf Jahre Daten. KI hat dort nicht Arbeit ersetzt — sie hat mehr Arbeit machbar gemacht.

Auf deiner Ebene heißt das: Such nicht die Aufgabe, die du am schnellsten erledigen kannst. Such die, die du abgesagt hast.

Jeder hat so ein Vorhaben. Die Auswertung, die niemand macht. Das Thema, das du hättest übernehmen können. Es ist nicht am Können gescheitert, sondern an der Kapazität — und genau da setzt du an.

Der Kapazitäts-Satz, vier Schritte:

1. Absagen sammeln: „Ich liste dir auf, was ich in den letzten drei Monaten abgelehnt oder verschoben habe, weil die Zeit fehlte: [einfügen]. Sortiere nach sichtbarem Nutzen für mein Team.“

2. Engpass finden: „Nimm Punkt 1. Zerlege ihn in Arbeitsschritte und markiere den einen Schritt, der die meiste Zeit frisst.“

3. Schritt auslagern: „Schreib mir eine Anweisung, mit der ich genau diesen Schritt künftig an dich abgebe — mit allem, was du dafür von mir brauchst.“

4. Zusage formulieren: „Formuliere einen Satz, mit dem ich dieses Vorhaben im Jour fixe anbiete — ohne Versprechen, das ich nicht halten kann.“

Schritt 4 ist der, den die meisten weglassen. Ohne ihn bleibt der Vorsprung in deinem Kopf.

""" + Q + """

""" + TAGS_B

CAP_4 = """Was hast du dieses Jahr abgesagt, weil die Zeit fehlte?

1 — Eine Auswertung, die niemand macht
2 — Ein Thema, das du hättest übernehmen können
3 — Etwas Eigenes neben dem Tagesgeschäft

Tippe die Zahl in die DM. Heute Abend um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: In den Firmen mit den höchsten KI-Ausgaben wuchsen die Einsteiger-Stellen um 12 Prozent — sie verschwanden nicht. KI hat dort mehr Arbeit machbar gemacht, nicht weniger Arbeit nötig.

""" + TAGS_S

CAP_5 = """Schreib mir KAPAZITAET und du bekommst die Vorlage in die DM.

Vier Zeilen, mit denen du aus einem abgesagten Vorhaben eine Zusage machst, die du halten kannst.

Der Gedanke dahinter: Schneller arbeiten fällt niemandem auf. Auffällig wird, was vorher gar nicht ging. In den Firmen mit den höchsten KI-Ausgaben pro Kopf wuchs die Belegschaft in zwei Jahren um 10,2 Prozent, bei den Berufseinsteigern um 12 Prozent — KI hat dort mehr Arbeit machbar gemacht.

Montag früh steht die Runde an, in der jemand fragt, wer was übernimmt. Bis dahin hast du einen Satz.

Schreib KAPAZITAET.

""" + TAGS_S

SLOTS = {
    "1": {"time": "09:00", "format": "Story", "frames": [STORY_1], "caption": CAP_1,
          "stem": "story1", "capname": "caption_story1.txt"},
    "2": {"time": "10:00", "format": "Reel A", "frames": REEL_A, "caption": CAP_2,
          "stem": "reel_a", "capname": "caption_reel_a.txt"},
    "3": {"time": "14:00", "format": "Reel B", "frames": REEL_B, "caption": CAP_3,
          "stem": "reel_b", "capname": "caption_reel_b.txt"},
    "4": {"time": "15:00", "format": "Story", "frames": [STORY_4], "caption": CAP_4,
          "stem": "story2", "capname": "caption_story2.txt"},
    "5": {"time": "20:00", "format": "Story", "frames": [STORY_5], "caption": CAP_5,
          "stem": "story3", "capname": "caption_story3.txt"},
}

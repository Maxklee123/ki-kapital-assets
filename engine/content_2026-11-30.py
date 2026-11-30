# -*- coding: utf-8 -*-
# Inhalt 30.11.2026 (Montag) - Saeule: JOB-WORKFLOWS
# Kernbefund: Die Zeit verschwindet nicht in der Aufgabe, sondern auf dem Weg
# zwischen zwei Programmen. 22 % der Beschaeftigten in Deutschland verschieben
# oder formatieren mindestens SIEBEN STUNDEN pro Woche Informationen zwischen
# Systemen um - fast ein ganzer Arbeitstag. Der counterintuitive Teil: 74 %
# sagen, KI verbessert ihre taegliche Arbeit, aber nur 49 % brauchen dadurch
# weniger Zeit (global 61 %). Tief in die Kernsysteme eingebaut ist KI bei
# nur 21 %. Der Zeitgewinn verdampft also NICHT im Modell, sondern in der
# Zwischenablage.
# Quelle geprueft: Workday / Harris Poll, "The Copy/Paste Economy - Why
# task-oriented AI is failing the enterprise", Feldzeit 02.-24.03.2026,
# n = 6.100 Beschaeftigte weltweit (Finanzen, HR, IT, Operations), alle aktiv
# mit KI, Betriebe ab 500 Beschaeftigten; davon n = 200 Deutschland.
# Zwei unabhaengige deutsche Quellen gegengeprueft: IAVCworld 29.06.2026
# ("Deutschland hinkt bei Effizienzgewinnen durch KI hinterher") und
# BigData-Insider 02.07.2026 / 31.08.2026 (Vogel Communications). Alle hier
# verwendeten Werte (22 / 74 / 49 / 61 / 21) in beiden Texten gleich.
# EHRLICHKEIT: Anbieterstudie - Workday verkauft genau die Kernsysteme, deren
# Fehlen die Studie beklagt. n = 200 fuer Deutschland (Fehlerspanne grob
# +/- 7 Prozentpunkte), Selbstauskunft, keine Systemdaten, Querschnitt ohne
# Wirkrichtung. Befragt wurden nur KI-Nutzende in Betrieben ab 500
# Beschaeftigten - kein Abbild aller Angestellten. Steht so in src-Zeile
# und Caption.
# Abgrenzung zu den Vortagen: 29.11. Eingaberegel/Platzhalter (was rein darf),
# 28.11. HiBob-Befoerderungsraster, 27.11. Beschluss-Zeile nach dem Meeting,
# 26.11. Aufgaben-Sortierer, 25.11. Kontext-zuerst-Prompt (Botsitting),
# 23.11. Statusmail-Geruest Freitag, 22.11. Stoppuhr-Probe.
# Heute erstmals: der WEG ZWISCHEN ZWEI PROGRAMMEN - eine wiederkehrende
# Kopier-Strecke einmal als Umbau-Regel festschreiben.
DATE = "2026-11-30"
PILLAR = "JOB-WORKFLOWS"

NB = " "  # geschuetztes Leerzeichen haelt Zahl und Einheit zusammen

SRC = ("Workday/Harris Poll, „The Copy/Paste Economy“ · Feld 2.–24.03.2026 · "
       "n" + NB + "=" + NB + "200 Beschäftigte in Deutschland")
SRC2 = ("Anbieterstudie (Workday) · nur KI-Nutzende in Betrieben ab 500 "
        "Beschäftigten · Selbstauskunft, keine Systemdaten")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

# ---------------------------------------------------------------- REEL A 10:00
REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du denkst, die KI spart dir zu wenig Zeit.",
                "green_text": "Die Zeit geht woanders verloren."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Nicht die Aufgabe kostet dich die Stunden.",
                "body": "Sondern der **Weg dazwischen.** Exportieren, umbenennen, einfügen, nachformatieren. Dafür hast du kein Werkzeug — nur deine Hände.",
                "src": SRC}),
    ("number", {"kick": "DIE ZAHL",
                "big": "7" + NB + "Std.",
                "caption": "pro Woche nur Umformatieren",
                "body": "**22" + NB + "%** der Beschäftigten in Deutschland verschieben oder formatieren **mindestens sieben Stunden pro Woche** Informationen zwischen Systemen um. Fast ein ganzer Arbeitstag.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER ÜBERRASCHT",
                "headline": "Dieselben Leute sagen, KI hilft ihnen.",
                "body": "**74" + NB + "%** finden, KI verbessert ihre tägliche Arbeit. Aber nur **49" + NB + "%** brauchen dadurch weniger **Zeit.** Weltweit sind es 61" + NB + "%. Deutschland hängt genau an dieser Lücke.",
                "src": SRC}),
    ("text",   {"kick": "WORAN ES LIEGT",
                "headline": "Die KI sitzt neben deinen Programmen. Nicht darin.",
                "body": "Tief in die Kernsysteme eingebaut ist sie bei **21" + NB + "%.** Bei allen anderen endet auch das beste Ergebnis erst mal in der **Zwischenablage** — und du baust es von Hand weiter.",
                "src": SRC2}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

# ---------------------------------------------------------------- REEL B 14:00
REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du kopierst jede Woche dieselben Daten von Hand um.",
                "green_text": "Einmal beschreiben reicht."}),
    ("text",   {"kick": "DIE LÜCKE",
                "headline": "Diesen Weg hat nie jemand aufgeschrieben.",
                "body": "Du kennst ihn im Kopf: diese Spalte raus, jene Felder umbenennen, Text drumherum. Jede Woche fällt dir dasselbe **wieder neu** ein.",
                "src": SRC}),
    ("number", {"kick": "DIE ZAHL",
                "big": "7" + NB + "Std.",
                "caption": "pro Woche zwischen zwei Systemen",
                "body": "So viel verbringen **22" + NB + "%** der Beschäftigten in Deutschland mindestens damit, Informationen zu verschieben und umzuformatieren. Nur **21" + NB + "%** haben KI tief in ihren Systemen.",
                "src": SRC}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Du brauchst keine Schnittstelle. Du brauchst eine Umbau-Regel.",
                "body": "Beschreib der KI **einmal**, was wo hingehört — mit einem Beispiel vorher und einem nachher. Danach gibst du nur noch die Rohdaten rein.",
                "src": SRC}),
    ("steps",  {"kick": "DIE ÜBERGABE-VORLAGE — 4 SCHRITTE",
                "title": "Einmal bauen, danach jeden Montag benutzen",
                "steps": [
                    "Regel ableiten: **„Ich übertrage regelmäßig Daten aus [System A] nach [System B]. Hier die Rohausgabe: [einfügen]. Hier das fertige Ergebnis, so wie es aussehen muss: [einfügen]. Beschreibe die Umbau-Regel dazwischen in einzelnen Schritten.“**",
                    "Bruchstellen holen: **„Nenne die Fälle, in denen diese Regel scheitert — leere Felder, geänderte Spaltennamen, Sonderzeichen, Datumsformate — und woran ich jeden Fall erkenne.“**",
                    "Benutzen: **„Hier ist die Rohausgabe von heute. Wende die Umbau-Regel an und gib ausschließlich das fertige Ergebnis zurück.“**",
                    "Haltbar machen: **„Fasse die Regel in einer Anweisung zusammen, die ich künftig jeder neuen Rohausgabe voranstellen kann.“**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Du brauchst das am Montag, nicht jetzt.",
                "save_title": "Sicher dir das für Montag, 9 Uhr",
                "save_sub": "Wenn der Export wieder vor dir liegt."}),
]

# ---------------------------------------------------------------- STORIES
STORY_1 = ("teaser", {"kick": "MONTAG · HEUTE UM 10 UHR",
                      "headline": "Fast ein Arbeitstag pro Woche geht fürs Umformatieren drauf",
                      "body": "**22" + NB + "%** der Beschäftigten in Deutschland verschieben mindestens **sieben Stunden pro Woche** Informationen zwischen Systemen. Die unbequeme zweite Zahl: 74" + NB + "% sagen, KI verbessere ihre Arbeit — aber nur 49" + NB + "% brauchen weniger Zeit. Um 10 Uhr steht, woran das liegt.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Welche Strecke kostet dich die meiste Kopierzeit?",
                        "sub": "Tippe die Zahl in die DM — heute Abend schicke ich dir die Vorlage dazu.",
                        "options": ["Export aus einem Tool in eine Tabelle",
                                    "Angaben aus Mails in ein System",
                                    "Texte zwischen zwei Programmen hin und her"],
                        "badge": "22 % verlieren 7+ Std. pro Woche"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Übergabe-Vorlage",
                  "keyword": "BRUECKE",
                  "body": "Vier Zeilen, mit denen du eine wiederkehrende Kopier-Strecke einmal als Umbau-Regel festschreibst — und danach nur noch die Rohdaten einfügst.",
                  "cta": "SCHREIB MIR BRUECKE"})

# ---------------------------------------------------------------- CAPTIONS
Q = """Quelle: Workday / Harris Poll, „The Copy/Paste Economy – Why task-oriented AI is failing the enterprise“. Feldzeit 2. bis 24. März 2026, n = 6.100 Beschäftigte weltweit aus Finanzen, HR, IT und Operations, alle aktiv mit KI, in Betrieben ab 500 Beschäftigten; davon n = 200 aus Deutschland. Gegengeprüft bei IAVCworld (29.06.2026) und BigData-Insider (02.07.2026)."""

E = """Einordnung: Anbieterstudie — Workday verkauft genau die Kernsysteme, deren Fehlen die Studie beklagt. Alles Selbstauskunft, keine Systemdaten. n = 200 für Deutschland, Fehlerspanne grob plus/minus 7 Prozentpunkte. Befragt wurden nur KI-Nutzende in größeren Betrieben — kein Abbild aller Angestellten. Und es ist ein Querschnitt, keine Wirkrichtung."""

TAGS_A = "#kiimjob #zeitmanagement #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"

CAP_1 = """Fast ein Arbeitstag pro Woche geht fürs Umformatieren drauf.

22 Prozent der Beschäftigten in Deutschland verschieben oder formatieren mindestens sieben Stunden pro Woche Informationen zwischen Systemen um.

Die unbequemere Zahl ist die zweite: 74 Prozent sagen, KI verbessere ihre tägliche Arbeit — aber nur 49 Prozent brauchen dadurch weniger Zeit.

Um 10 Uhr steht im Reel, woran das liegt.

""" + Q + """

""" + TAGS_A

CAP_2 = """Du denkst, die KI spart dir zu wenig Zeit. Die Zeit geht woanders verloren.

Harris Poll hat im März 2026 für Workday 6.100 Beschäftigte befragt, die aktiv mit KI arbeiten — 200 davon in Deutschland. Ein Wert sticht heraus: 22 Prozent verbringen mindestens sieben Stunden pro Woche damit, Informationen zwischen Systemen zu verschieben und umzuformatieren.

Sieben Stunden. Fast ein ganzer Arbeitstag, nur fürs Weiterreichen.

Und jetzt der Teil, der das Bild dreht: Dieselben Leute finden KI gut. 74 Prozent sagen, sie verbessere ihre tägliche Arbeit. Aber nur 49 Prozent sagen, sie brauchten dadurch weniger Zeit. Weltweit sind es 61 Prozent. Genau in dieser Lücke hängt Deutschland.

Der Grund steht in derselben Erhebung: Tief in die Kernsysteme eingebaut ist KI bei 21 Prozent. Bei allen anderen sitzt sie daneben — in einem Browser-Tab. Das Ergebnis ist gut, landet aber erst einmal in der Zwischenablage, und von da an arbeitest du wieder von Hand.

Deshalb fühlt sich der Zeitgewinn kleiner an, als er in jeder Demo aussieht. Er verdampft nicht im Modell. Er verdampft auf dem Weg zurück in deine Programme.

Die gute Nachricht: Diesen Weg kannst du selbst beschreiben, ohne IT und ohne Schnittstelle. Um 14 Uhr steht, wie.

""" + Q + """

""" + E + """

Folgen für einen Workflow pro Tag.

""" + TAGS_A

CAP_3 = """Öffne das am Montag um 9, wenn der Export wieder vor dir liegt — dann brauchst du genau diese vier Zeilen.

Du kopierst jede Woche dieselben Daten von Hand um. Einmal beschreiben reicht.

22 Prozent der Beschäftigten in Deutschland verbringen mindestens sieben Stunden pro Woche damit, Informationen zwischen Systemen zu verschieben und umzuformatieren. Tief in die Kernsysteme eingebaut ist KI nur bei 21 Prozent — der Rest macht es mit der Hand.

Das Tückische daran: Diesen Weg hat nie jemand aufgeschrieben. Du kennst ihn im Kopf — diese Spalte raus, jene Felder umbenennen, Text drumherum — und jede Woche fällt dir dasselbe wieder neu ein.

Also schreibst du ihn einmal auf. Nicht als Anleitung für dich, sondern als Regel für die KI:

1. "Ich übertrage regelmäßig Daten aus [System A] nach [System B]. Hier die Rohausgabe: [einfügen]. Hier das fertige Ergebnis, so wie es aussehen muss: [einfügen]. Beschreibe die Umbau-Regel dazwischen in einzelnen Schritten."
2. "Nenne die Fälle, in denen diese Regel scheitert — leere Felder, geänderte Spaltennamen, Sonderzeichen, Datumsformate — und woran ich jeden Fall erkenne."
3. "Hier ist die Rohausgabe von heute. Wende die Umbau-Regel an und gib ausschließlich das fertige Ergebnis zurück."
4. "Fasse die Regel in einer Anweisung zusammen, die ich künftig jeder neuen Rohausgabe voranstellen kann."

Zeile 1 ist der Kern: ein Beispiel vorher, ein Beispiel nachher. Daraus liest die KI die Regel ab, die du selbst nie formuliert hast.

Zeile 2 ist der Grund, warum es nächste Woche noch funktioniert. Eine Regel ohne Bruchstellen fällt beim ersten geänderten Spaltennamen auseinander.

Einmal gebaut, gilt sie für jeden Export, der danach kommt.

Quelle: Workday / Harris Poll, „The Copy/Paste Economy“, Feldzeit 2. bis 24. März 2026, n = 6.100 KI-Nutzende weltweit, davon n = 200 in Deutschland.

Einordnung: Anbieterstudie, Selbstauskunft, n = 200 für Deutschland. Ersetzt keine Freigabe deines Betriebs — kläre vorher, welche Daten du eingeben darfst.

""" + TAGS_B

CAP_4 = """Welche Strecke kostet dich die meiste Kopierzeit?

1 Export aus einem Tool in eine Tabelle
2 Angaben aus Mails in ein System
3 Texte zwischen zwei Programmen hin und her

Tippe die Zahl in die DM — heute Abend schicke ich dir die Vorlage dazu.

22 Prozent der Beschäftigten in Deutschland verlieren mindestens sieben Stunden pro Woche mit genau diesen Wegen. Fast ein ganzer Arbeitstag.

""" + TAGS_A

CAP_5 = """Die Übergabe-Vorlage als fertige Vorlage.

Vier Zeilen, mit denen du eine wiederkehrende Kopier-Strecke einmal als Umbau-Regel festschreibst — und danach nur noch die Rohdaten einfügst.

Ein Beispiel vorher, ein Beispiel nachher, die Bruchstellen dazu. Das ist alles.

Dauert einmal eine Viertelstunde und gilt danach für jeden Export, der kommt.

Schreib mir BRUECKE als DM, dann schicke ich sie dir.

""" + TAGS_B

SLOTS = {
    "1": {"time": "09:00", "format": "Story",  "frames": [STORY_1], "caption": CAP_1},
    "2": {"time": "10:00", "format": "Reel A", "frames": REEL_A,    "caption": CAP_2},
    "3": {"time": "14:00", "format": "Reel B", "frames": REEL_B,    "caption": CAP_3},
    "4": {"time": "15:00", "format": "Story",  "frames": [STORY_4], "caption": CAP_4},
    "5": {"time": "20:00", "format": "Story",  "frames": [STORY_5], "caption": CAP_5},
}

for _s, _v in SLOTS.items():
    assert len(_v["caption"]) <= 2200, ("Caption slot-%s zu lang: %d" % (_s, len(_v["caption"])))

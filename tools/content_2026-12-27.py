# -*- coding: utf-8 -*-
# Inhalt 27.12.2026 (Sonntag) - Saeule: AENGSTE ENTKRAEFTEN
# Kernbefund: Die Angst "wenn ich KI benutze, verlerne ich mein Fach" ist in
# einem randomisierten Experiment erstmals gemessen worden - und sie trifft zu,
# aber nur fuer eine bestimmte ART der Nutzung. Die KI-Gruppe schnitt in der
# anschliessenden Pruefung 15,4 % schlechter ab (4,15 von 27 Punkten,
# Cohen's d = 0,738, p = 0,010), am deutlichsten bei der Fehlersuche, OHNE
# dabei statistisch signifikant schneller zu sein. Der counterintuitive und
# nutzbare Teil: die Autoren unterscheiden sechs Interaktionsmuster. Die drei
# Muster mit gedanklicher Beteiligung (Begriffsfragen, Erklaerung zusaetzlich
# zum Ergebnis) kamen auf 65-86 % Pruefungsergebnis, die drei Delegationsmuster
# auf 24-39 %. Gleiches Werkzeug, gleiche Aufgabe - der Unterschied steckt in
# der Art der Frage. Daraus der Workflow "Die Erklaer-Zeile".
#
# Quelle geprueft an der Primaerquelle: Judy Hanwen Shen / Alex Tamkin,
# "How AI Impacts Skill Formation", arXiv:2601.20245, eingereicht 28.01.2026,
# Fassung v3 vom 23.11.2026 ("Corrected numerical issues" - es wurden
# ausschliesslich die Zahlen der v3 verwendet). Randomisiertes Experiment:
# gut 50 ausgewertete Teilnehmende (25 mit KI, 26 ohne), erfahrene
# Python-Entwickelnde (ueberwiegend 7+ Jahre, 25-35 Jahre), die eine ihnen
# unbekannte Bibliothek (Trio) lernen sollten; anschliessend dieselbe Pruefung
# mit 27 Punkten. Ergebnis: -15,4 % in der KI-Gruppe (d = 0,738, p = 0,010;
# mit Kontrolle fuer Aufwaermzeit d = 0,725, p = 0,016), groesster Abstand bei
# Debugging-Fragen, Zeitvorteil nicht signifikant (einzelne bis zu 11 Minuten
# allein fuer das Formulieren der Anfrage). Rund 20 % der KI-Gruppe liessen
# allen Code ohne Rueckfrage erzeugen: 19,5 statt 23 Minuten, schlechtestes
# Ergebnis. Muster-Spannen: hoch 65-86 %, niedrig 24-39 %.
#
# EHRLICHKEIT (Frame 5 von Reel A, dazu Einordnung in jeder laengeren Caption):
# (1) Laborversuch: eine Stunde, eine Aufgabe, ein Chat-Interface, kein
# Laengsschnitt - ueber dauerhaften Kompetenzaufbau sagt das nichts.
# (2) Gut 50 Teilnehmende und: es sind SOFTWAREENTWICKELNDE, nicht die
# Zielgruppe dieses Kontos. Uebertragen wird die MECHANIK (Erklaerung statt
# Abgabe), nicht die Zahl. (3) Einziges Mass war ein Quiz; es gab keine
# Vergleichsgruppe mit menschlicher Hilfe, und den Teilnehmenden fehlte der
# berufliche Anreiz, die Bibliothek wirklich zu lernen. (4) Die Muster-Spannen
# 65-86 % und 24-39 % stammen aus einer nachtraeglichen Einteilung des
# Verhaltens, nicht aus einer zweiten Randomisierung - sie zeigen einen
# Zusammenhang, keinen Beweis. (5) Die Studie stammt von Anthropic, einem
# KI-Hersteller - hier ausdruecklich gegen das eigene Interesse.
#
# QUELLEN-ABGRENZUNG: Shen/Tamkin und arXiv kommen erstmals vor. Anthropic war
# am 20.12. nur Zweitquelle (Economic Index "Undercurrents", Arbeitsmarktdaten)
# - anderer Datensatz, andere Autoren, anderer Gegenstand. Zuletzt verwendet
# und hier nicht wiederholt: The Leadership Quarterly (26.12.), Stepstone
# (25.12.), IAB (24.12.), AKAD/Buero-Kaizen (23.12.), PwC/HiBob/Randstad
# (22.12.), ActivTrak (21.12.), New York Fed (20.12.), Bain (19.12.),
# Workday/Hanover (18.12.), Ramp/Revelio (17.12.). KI-Monitor/TU Darmstadt
# wurde geprueft und VERWORFEN: bereits am 05.11.2026 verwendet.
#
# WINKEL-ABGRENZUNG: Erstmals geht es um den eigenen KOMPETENZVERLUST, nicht um
# Arbeitsmarkt oder Bewertung. Getrennt vom 20.12. (New York Fed - Angst vor
# dem Arbeitsmarkt), vom 24.12. (IAB - Beschaeftigung nach Alter), vom 26.12.
# (Leadership Quarterly - Urteil des Vorgesetzten ueber eine Abgabe) und vom
# 18.12. (Workday - Nacharbeit an KI-Ergebnissen; dort Zeit, hier Koennen).
# Neu ist ausserdem die Stellgroesse: die Reihenfolge und Art der Frage.
DATE = "2026-12-27"
PILLAR = "AENGSTE ENTKRAEFTEN"

NB = "\u00a0"

SRC = ("Shen / Tamkin, \u201eHow AI Impacts Skill Formation\u201c, arXiv:2601.20245, "
       "v3 vom 23.11.2026 \u00b7 randomisiert, 25" + NB + "mit / 26" + NB + "ohne KI")
SRC2 = ("arXiv:2601.20245 (v3) \u00b7 sechs Interaktionsmuster \u00b7 "
        "nachtr\u00e4gliche Einteilung, kein zweiter Zufallsversuch")
SRC3 = ("Laborversuch \u00b7 eine Stunde, eine Aufgabe \u00b7 Entwickelnde, nicht "
        "B\u00fcroberufe \u00b7 Studie von einem KI-Hersteller")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du l\u00e4sst die KI genau das machen, was du eigentlich selbst k\u00f6nnen willst.",
                "green_text": "Dein ungutes Gef\u00fchl dabei stimmt \u2014 nur nicht aus dem Grund, den du vermutest."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Nicht die KI nimmt dir dein K\u00f6nnen. Die Art, wie du sie fragst, tut es.",
                "body": "Erfahrene Entwickelnde sollten eine ihnen **unbekannte** Bibliothek lernen \u2014 per Zufall die eine H\u00e4lfte mit KI, die andere ohne. Danach dieselbe Pr\u00fcfung mit **27 Punkten.**",
                "src": SRC,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "15,4" + NB + "%",
                "caption": "schlechter schnitt die KI-Gruppe ab",
                "body": "**4,15 von 27 Punkten,** rund zwei Noten (d" + NB + "=" + NB + "0,74, p" + NB + "=" + NB + "0,01). Am gr\u00f6\u00dften war der Abstand bei der **Fehlersuche** \u2014 also genau dort, wo du merken musst, dass etwas nicht stimmt.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Schneller war die KI-Gruppe dabei nicht.",
                "body": "Der Zeitvorsprung war **statistisch nicht nachweisbar** \u2014 einzelne sa\u00dfen bis zu **11 Minuten** allein am Formulieren der Anfrage. Wer alles abgab, war in **19,5** statt 23 Minuten fertig \u2014 und konnte danach am wenigsten.",
                "src": SRC,
                "size": 52}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Das ist ein Laborversuch, keine Belegschaft.",
                "body": "Gut **50** Teilnehmende, **eine Stunde**, eine Aufgabe, ein Quiz als einziges Ma\u00df \u2014 und es sind **Entwickelnde**, keine B\u00fcroberufe. \u00dcbertragbar ist die Mechanik, nicht die Zahl. Die Studie stammt von einem **KI-Hersteller.**",
                "src": SRC3,
                "size": 50}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du nimmst das Ergebnis, nickst es ab und schickst es weiter. Verteidigen k\u00f6nntest du es nicht.",
                "green_text": "Genau hier trennt sich, wer dabei etwas lernt \u2014 und wer es verlernt."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "In derselben Studie gab es KI-Nutzer, die nichts verloren haben.",
                "body": "Die Autoren haben **sechs Muster** unterschieden, wie die Teilnehmenden mit der KI umgingen. **Drei kosteten K\u00f6nnen, drei nicht.** Das Werkzeug war in allen sechs F\u00e4llen dasselbe.",
                "src": SRC2,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "65\u201386" + NB + "%",
                "caption": "Pr\u00fcfungsergebnis der Nachfragenden",
                "body": "Die \u00fcbrigen Muster: **24 bis 39" + NB + "%.** Derselbe Auftrag, dieselbe KI, dieselbe Stunde. Der Unterschied steckt **allein in der Art der Frage.**",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Die drei guten Muster verlangen alle dasselbe: eine Erkl\u00e4rung.",
                "body": "Wer Begriffe kl\u00e4ren lie\u00df oder sich die L\u00f6sung **zus\u00e4tzlich** erkl\u00e4ren lie\u00df, behielt sein Niveau. Wer das Ergebnis nur entgegennahm, nicht. Unterschied im Aufwand: **ein Satz** pro Anfrage.",
                "src": SRC2,
                "size": 52}),
    ("steps",  {"kick": "DIE ERKL\u00c4R-ZEILE \u2014 4 SCHRITTE",
                "title": "Ein Satz mehr pro Anfrage \u2014 und die Arbeit bleibt deine",
                "steps": [
                    "Reihenfolge umdrehen: **\u201eNenn mir zuerst in drei S\u00e4tzen die Logik, nach der du das aufbaust \u2014 dann erst das Ergebnis.\u201c**",
                    "Erkl\u00e4rung einfordern: **\u201eErkl\u00e4r mir [die Stelle] so, dass ich sie ohne dich im Meeting verteidigen kann \u2014 und nenn die Stelle, an der sie falsch sein k\u00f6nnte.\u201c**",
                    "Pr\u00fcfen lassen, nicht beantworten: **\u201eStell mir drei R\u00fcckfragen, die ein kritischer Kollege stellen w\u00fcrde. Beantworte sie nicht.\u201c** Deine Antworten sind der Test.",
                    "Schlusssatz selbst schreiben: ein Satz, was daraus folgt, in deinen Worten. Kommt er nicht, hast du das Muster mit **24 bis 39" + NB + "%.**",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am Montag um 9 sitzt du wieder vor dem leeren Prompt.",
                "save_title": "Sicher dir das f\u00fcr Montag, 9 Uhr",
                "save_sub": "Vier Zeilen, die du vor die n\u00e4chste Anfrage setzt."}),
]

STORY_1 = ("teaser", {"kick": "SONNTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "15,4 % weniger gewusst \u2014 nach einer Stunde mit KI",
                      "body": "Erfahrene Fachleute lernten etwas Neues, per Zufall mit oder ohne KI. Danach dieselbe Pr\u00fcfung: die KI-Gruppe lag **15,4" + NB + "%** zur\u00fcck, am deutlichsten bei der **Fehlersuche** \u2014 und war dabei **nicht schneller.** Um 10 Uhr steht die ganze Zahl, um 14 Uhr der eine Satz, der den Verlust verhindert.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Was machst du mit einem KI-Ergebnis, das gut aussieht?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["\u00dcbernehmen und weiterschicken",
                                    "\u00dcberfliegen, dann weiterschicken",
                                    "Erkl\u00e4ren lassen, bis ich es selbst h\u00e4tte sagen k\u00f6nnen"],
                        "badge": "Nachgefragt: 65\u201386 %. Nur \u00fcbernommen: 24\u201339 %"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Erkl\u00e4r-Zeile",
                  "keyword": "VERSTEHEN",
                  "body": "Vier Zeilen f\u00fcr die n\u00e4chste Anfrage: die Logik vor dem Ergebnis, die Erkl\u00e4rung, die du im Meeting verteidigen kannst, die drei R\u00fcckfragen, die du selbst beantwortest, und der Schlusssatz in deinen Worten.",
                  "cta": "SCHREIB MIR VERSTEHEN"})

Q = ("Quelle: Judy Hanwen Shen, Alex Tamkin, \u201eHow AI Impacts Skill Formation\u201c, arXiv:2601.20245, "
     "eingereicht am 28.01.2026, verwendete Fassung v3 vom 23.11.2026. Randomisiertes Experiment mit "
     "gut 50 erfahrenen Entwickelnden (25 mit KI, 26 ohne), anschlie\u00dfend dieselbe Pr\u00fcfung mit "
     "27 Punkten: 15,4 % weniger in der KI-Gruppe (4,15 Punkte, d = 0,738, p = 0,010).")

E = ("Einordnung: Laborversuch \u00fcber eine Stunde, eine Aufgabe, ein Quiz als einziges Ma\u00df, keine "
     "Vergleichsgruppe mit menschlicher Hilfe \u2014 \u00fcber langfristigen Kompetenzaufbau sagt das nichts. "
     "Die Teilnehmenden sind Entwickelnde, nicht B\u00fcroberufe; \u00fcbertragbar ist die Mechanik, nicht die "
     "Zahl. Die Spannen 65\u201386 % und 24\u201339 % stammen aus einer nachtr\u00e4glichen Einteilung des "
     "Verhaltens, zeigen also einen Zusammenhang und keinen Beweis. Und die Studie stammt von einem "
     "KI-Hersteller \u2014 hier gegen das eigene Interesse.")

TAGS_A = "#kiimjob #karriere #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """15,4 Prozent weniger gewusst \u2014 nach einer einzigen Stunde mit KI.

Erfahrene Fachleute sollten etwas Neues lernen. Per Zufall bekam die eine H\u00e4lfte KI dazu, die andere nicht. Danach dieselbe Pr\u00fcfung.

Die KI-Gruppe lag 15,4 Prozent zur\u00fcck. Am gr\u00f6\u00dften war der Abstand bei der Fehlersuche \u2014 also genau dort, wo man merken muss, dass etwas nicht stimmt.

Und schneller war sie dabei nicht.

Um 10 Uhr steht die ganze Zahl. Um 14 Uhr der eine Satz, mit dem dieser Verlust nicht eintritt.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du l\u00e4sst die KI genau das machen, was du eigentlich selbst k\u00f6nnen willst. Dein ungutes Gef\u00fchl dabei stimmt.

Nur nicht aus dem Grund, den du vermutest.

Erfahrene Entwickelnde sollten eine ihnen unbekannte Bibliothek lernen. Per Zufall arbeitete die eine H\u00e4lfte mit KI, die andere ohne. Danach dieselbe Pr\u00fcfung mit 27 Punkten.

Die KI-Gruppe lag 15,4 Prozent zur\u00fcck: 4,15 Punkte, rund zwei Noten. Am deutlichsten bei der Fehlersuche.

Der Teil, der \u00fcberrascht: Der Zeitvorsprung war statistisch nicht nachweisbar. Einzelne sa\u00dfen bis zu 11 Minuten allein am Formulieren der Anfrage. Wer die ganze Arbeit abgab, war in 19,5 statt 23 Minuten fertig \u2014 und konnte danach am wenigsten.

Es ist also nicht die KI, die dir das K\u00f6nnen nimmt. Es ist eine bestimmte Art, sie zu benutzen. Welche das ist, steht um 14 Uhr \u2014 samt dem Satz, der sie umdreht.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag um 9, bevor du die erste Anfrage an die KI schickst.

Du nimmst das Ergebnis, nickst es ab und schickst es weiter. Verteidigen k\u00f6nntest du es nicht. Genau hier trennt sich, wer dabei etwas lernt \u2014 und wer es verlernt.

In derselben Studie gab es KI-Nutzer, die nichts verloren haben. Die Autoren haben sechs Muster unterschieden, wie die Teilnehmenden mit der KI umgingen. Drei kosteten K\u00f6nnen, drei nicht: 65 bis 86 Prozent Pr\u00fcfungsergebnis gegen 24 bis 39. Gleiches Werkzeug, gleiche Aufgabe, gleiche Stunde.

Gemeinsam haben die drei guten Muster nur eines: Sie verlangen eine Erkl\u00e4rung.

Die Erkl\u00e4r-Zeile, vier Schritte:

1. Reihenfolge umdrehen: \u201eNenn mir zuerst in drei S\u00e4tzen die Logik, nach der du das aufbaust \u2014 dann erst das Ergebnis.\u201c

2. Erkl\u00e4rung einfordern: \u201eErkl\u00e4r mir [die Stelle] so, dass ich sie ohne dich im Meeting verteidigen kann \u2014 und nenn die Stelle, an der sie falsch sein k\u00f6nnte.\u201c

3. Pr\u00fcfen lassen, nicht beantworten: \u201eStell mir drei R\u00fcckfragen, die ein kritischer Kollege stellen w\u00fcrde. Beantworte sie nicht.\u201c Deine Antworten sind der Test.

4. Schlusssatz selbst schreiben: ein Satz, was daraus folgt, in deinen Worten. Kommt er nicht, hast du das Muster mit 24 bis 39 Prozent.

Mehraufwand: ein Satz pro Anfrage. Das Ergebnis bleibt dasselbe \u2014 du beh\u00e4ltst nur, was du dabei gelernt h\u00e4ttest.

""" + Q + """

""" + TAGS_B

CAP_4 = """Was machst du mit einem KI-Ergebnis, das gut aussieht?

1 \u2014 \u00dcbernehmen und weiterschicken
2 \u2014 \u00dcberfliegen, dann weiterschicken
3 \u2014 Erkl\u00e4ren lassen, bis ich es selbst h\u00e4tte sagen k\u00f6nnen

Tippe die Zahl in die DM. Heute um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: In einem randomisierten Experiment lag die KI-Gruppe nach einer Stunde 15,4 Prozent hinter der Gruppe ohne KI. Sortiert nach Umgang mit der KI kamen die nachfragenden Muster auf 65 bis 86 Prozent, die reinen \u00dcbernahme-Muster auf 24 bis 39.

Wer bei 1 oder 2 steht, verliert nichts an die KI \u2014 sondern an die Reihenfolge.

""" + TAGS_S

CAP_5 = """Schreib mir VERSTEHEN und du bekommst die Vorlage in die DM.

Vier Zeilen f\u00fcr die n\u00e4chste Anfrage: die Logik vor dem Ergebnis. Die Erkl\u00e4rung, die du im Meeting verteidigen kannst. Die drei R\u00fcckfragen, die du selbst beantwortest. Und der Schlusssatz in deinen Worten.

Der Gedanke dahinter: Nach einer Stunde mit KI lag die KI-Gruppe 15,4 Prozent hinter der Gruppe ohne. Aber nicht alle \u2014 wer nachfragte und sich erkl\u00e4ren lie\u00df, kam auf 65 bis 86 Prozent, wer nur \u00fcbernahm, auf 24 bis 39.

Du musst die KI also nicht weniger benutzen. Du musst sie in einer anderen Reihenfolge fragen.

Am Montag um 9 hast du 15 Minuten daf\u00fcr. Bis dahin hast du die vier Zeilen.

Schreib VERSTEHEN.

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

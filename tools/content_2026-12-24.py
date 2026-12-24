# -*- coding: utf-8 -*-
# Inhalt 24.12.2026 (Donnerstag) - Saeule: AENGSTE ENTKRAEFTEN
# Kernbefund: In Deutschland sind die KI-nahen Berufe NICHT die Verlierer -
# jedenfalls nicht in der Altersgruppe dieses Kontos. Seit 2022 hat sich die
# Vollzeitbeschaeftigung in stark KI-exponierten Berufen bei den 30- bis
# 39-Jaehrigen um knapp SECHS Prozentpunkte BESSER entwickelt als in wenig
# exponierten Berufen; bei den 40- bis 64-Jaehrigen um rund fuenf. Negativ ist
# der Zusammenhang allein bei den 20- bis 29-Jaehrigen (-1,2 Punkte) - und dort
# nicht statistisch signifikant.
#
# Quelle 1 (die Hauptzahl): Melanie Arntz, Michele Dinelli, Oliver Schlenker
# (alle IAB), "KI als Jobkiller fuer Berufseinsteiger? Entwarnung mit
# Vorbehalt", IAB-Forum, veroeffentlicht 13.10.2026, dazu die
# IAB-Pressemitteilung vom selben Tag. Datenbasis: monatliche Administrativ-
# daten der Bundesagentur fuer Arbeit, Januar 2021 bis Dezember 2025, rund
# 22,3 Mio. sozialversicherungspflichtig Vollzeitbeschaeftigte von 20 bis 64
# Jahren (ohne Beamte, Selbststaendige, ausschliesslich geringfuegig
# Beschaeftigte, Auszubildende, Soldaten). KI-Exposition nach Eloundou et al.
# (2024) - Anteil der Berufsaufgaben, die LLMs deutlich schneller erledigen
# koennten - auf KldB-2010-Berufsgruppen gespiegelt. Modell: Poisson-
# Regression auf Quartalsbestaende je Altersgruppe, Dreisteller-Beruf und
# Branche, mit Fixed Effects, Zeittrends und Saisonmuster, Referenz Q4 2022.
# Punktdifferenzen 2025: 20-29 = -1,2 Pp (exponiert -3,8 % gegen -2,6 %),
# 30-39 = knapp +6 Pp, 40-64 = rund +5 Pp, ueber alle Altersgruppen rund +4 Pp.
#
# Quelle 2 (liefert die Mechanik fuer Reel B): IAB-Betriebspanel,
# repraesentative jaehrliche Wiederholungsbefragung von rund 15.000 Betrieben,
# IAB-Kurzbericht 08/2026, Pressemitteilung "Jeder vierte Betrieb in
# Deutschland nutzt generative KI" vom 05.05.2026. Knapp 25 % der Betriebe
# nutzten 2025 generative KI (2023: 5 %), weitere 9 % planen den Einsatz.
# Nach Groesse: 48 % ab 200 Beschaeftigten gegen 21 % unter 10. Nach Branche:
# Information und Kommunikation 59 %, Finanz und Versicherung 50 %,
# Unternehmensdienstleistungen 37 %, Bildung 34 %; Bau, Gastgewerbe, Verkehr
# und Lagerei unter 15 %.
#
# EHRLICHKEIT (Frame 5 von Reel A, dazu Einordnung in jeder Caption): Die
# Befunde sind DESKRIPTIV, die Autoren weisen eine Ursache ausdruecklich nicht
# nach. Zweitens, und das ist die wichtigste Einschraenkung: ALLE Altersgruppen
# liegen unter dem Stand von 2022 (20-29 rund -3 %, 30-39 rund -1,3 %, 40-64
# unter -1 %). Die knapp sechs Punkte sind ein RELATIVER Vorsprung der
# KI-nahen gegen die KI-fernen Berufe, kein Wachstum. Drittens sind die
# Schaetzer fuer 30+ zwar positiv, aber ebenfalls nicht statistisch
# signifikant. Viertens misst die Exposition nur das POTENZIAL von LLMs, nicht
# ob ein Arbeitgeber KI tatsaechlich einsetzt. Fuenftens nennen die Autoren
# Homeoffice-Eignung und Konjunkturbetroffenheit als plausible Alternativ-
# erklaerungen - der Rezessionseffekt bei den Jungen ist mehr als doppelt so
# gross wie der KI-Schaetzer.
#
# Abgrenzung zu den Vortagen: 23.12. AKAD / Beschluesse aus Besprechungen
# (JOB), 22.12. (UNERSETZBAR), 21.12. ActivTrak / Fokuszeit und Fensterwechsel
# (JOB), 20.12. New York Fed / Angst der Exponierten gegen ihre Lage
# (AENGSTE), 19.12. Bain / fehlendes Messgeraet (UNERSETZBAR), 18.12. Workday
# / Nacharbeit (JOB), 17.12. Ramp-Firmendaten / KI-Ausgaben gegen Belegschaft
# (AENGSTE).
# Der Unterschied zum 20.12.: dort war die ANGST der Exponierten die Zahl,
# die Lage blieb Erwartung. Hier ist die LAGE die Zahl - deutsche
# Administrativdaten, nachgezaehlte Beschaeftigung, nach Altersgruppen
# getrennt. Der Unterschied zum 17.12.: dort US-Firmendaten auf Firmenebene,
# hier deutsche Berufsebene und zum ersten Mal die Altersgruppe des Lesers
# selbst als Schnitt.
DATE = "2026-12-24"
PILLAR = "AENGSTE ENTKRAEFTEN"

NB = "\u00a0"

SRC = ("IAB-Forum 13.10.2026 \u00b7 Arntz / Dinelli / Schlenker \u00b7 "
       "22,3 Mio. Vollzeitbesch\u00e4ftigte, 2021\u20132025")
SRC2 = ("IAB-Betriebspanel \u00b7 IAB-Kurzbericht 08/2026 \u00b7 "
        "rund 15.000 Betriebe, Stand 2025")
SRC3 = ("Deskriptiv, keine Ursache \u00b7 alle Altersgruppen unter dem Stand 2022 \u00b7 "
        "Sch\u00e4tzer f\u00fcr 30+ nicht signifikant")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du rechnest damit, dass es deinen Beruf zuerst trifft \u2014 weil KI darin am meisten kann.",
                "green_text": "In deiner Altersgruppe ist das Gegenteil passiert."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Gez\u00e4hlt wird nicht, was KI k\u00f6nnte. Gez\u00e4hlt werden Stellen.",
                "body": "Jede Liste der \u201egef\u00e4hrdeten Berufe\u201c misst, was ein Programm \u00fcbernehmen **k\u00f6nnte.** Das IAB hat stattdessen nachgez\u00e4hlt, wer vier Jahre sp\u00e4ter **tats\u00e4chlich** besch\u00e4ftigt war.",
                "src": SRC,
                "size": 58}),
    ("number", {"kick": "DIE ZAHL",
                "big": "+6" + NB + "Pkt.",
                "caption": "30 bis 39 Jahre, KI-nah gegen KI-fern",
                "body": "22,3 Mio. Vollzeitbesch\u00e4ftigte, Behördendaten statt Umfrage. Die stark KI-exponierten Berufe liefen bei den 30- bis 39-J\u00e4hrigen **knapp 6 Punkte besser** als die wenig exponierten. 40 bis 64: **rund 5 Punkte.**",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Minus steht nur bei einer Gruppe \u2014 und es sind nicht die Erfahrenen.",
                "body": "Negativ ist der Zusammenhang allein bei den **20- bis 29-J\u00e4hrigen:** minus 1,2 Punkte. Nicht die Jahre im Beruf sind das Risiko. Das Risiko ist, noch **nichts** zu haben, was die KI nicht kann.",
                "src": SRC,
                "size": 54}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Das ist ein Vorsprung, kein Wachstum. Der Unterschied z\u00e4hlt.",
                "body": "Ehrlich bleibt: **Alle** Altersgruppen liegen unter 2022, auch deine. Die 6 Punkte sind ein **relativer** Abstand, die Autoren weisen keine Ursache nach, und die Sch\u00e4tzer sind nicht signifikant.",
                "src": SRC3,
                "size": 52}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Dein Beruf gilt als KI-nah. Du selbst hast es nie nachgerechnet.",
                "green_text": "Genau diese L\u00fccke geh\u00f6rt im Januar dir."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Dein Beruf z\u00e4hlt als exponiert. Dein Arbeitgeber nutzt wahrscheinlich nichts.",
                "body": "Die Exposition misst, was LLMs **k\u00f6nnten** \u2014 nicht, was bei euch l\u00e4uft. Zwischen diesen beiden Zahlen sitzt der ganze Vorsprung, und er ist heute noch **unbesetzt.**",
                "src": SRC2,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "25" + NB + "%",
                "caption": "der Betriebe nutzen generative KI, 2023: 5 %",
                "body": "Rund 15.000 Betriebe, repr\u00e4sentativ befragt. Ab 200 Besch\u00e4ftigten sind es **48" + NB + "%,** unter 10 nur **21" + NB + "%.** Drei von vier Betrieben haben also noch **niemanden,** der das vorzeigt.",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Nicht raten, welche Aufgabe wackelt. Einmal sauber sortieren.",
                "body": "Drei Stapel, nicht zwei: was KI heute **\u00fcbernehmen** kann, wo sie **zuarbeitet** und dein Urteil entscheidet, und wo sie **nichts** beitr\u00e4gt. Stapel zwei ist der, den du benennen k\u00f6nnen musst.",
                "src": SRC,
                "size": 54}),
    ("steps",  {"kick": "DIE EXPOSITIONS-LISTE \u2014 4 SCHRITTE",
                "title": "15 Minuten, und du wei\u00dft, welcher Teil dir geh\u00f6rt",
                "steps": [
                    "Roh aufschreiben: alle Aufgaben einer normalen Woche. Ohne KI.",
                    "Sortieren lassen: **\u201eMeine Aufgaben: [einf\u00fcgen]. Sortier in drei Gruppen: (a) KI kann das heute \u00fcbernehmen, (b) KI arbeitet zu, mein Urteil entscheidet, (c) KI tr\u00e4gt kaum bei. Ein Satz Begr\u00fcndung je Aufgabe.\u201c**",
                    "Gruppe a abr\u00e4umen: **\u201eNimm die drei h\u00e4ufigsten aus (a) und schreib mir je einen fertigen Prompt dazu.\u201c**",
                    "Gruppe b scharf stellen: **\u201eMarkier, wo genau mein Urteil den Unterschied macht \u2014 ein Satz je Aufgabe.\u201c**",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am ersten Arbeitstag willst du das nicht erst suchen.",
                "save_title": "Sicher dir das f\u00fcr den ersten Arbeitstag",
                "save_sub": "Schritt 1 geht ohne KI \u2014 und dauert zehn Minuten."}),
]

STORY_1 = ("teaser", {"kick": "DONNERSTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "KI-nahe Berufe liefen 6 Punkte besser. Bei Leuten in deinem Alter.",
                      "body": "Nicht gefragt, nachgez\u00e4hlt: 22,3 Mio. Vollzeitbesch\u00e4ftigte, Behördendaten von 2021 bis 2025. Bei den **30- bis 39-J\u00e4hrigen** entwickelten sich die stark KI-exponierten Berufe **knapp 6 Punkte besser** als die wenig exponierten, bei den 40- bis 64-J\u00e4hrigen rund 5. Minus steht bei genau einer Gruppe \u2014 und es sind nicht die Erfahrenen. Um 10 Uhr steht die ganze Zahl.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wird in deinem Betrieb KI offiziell eingesetzt?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["Ja, offiziell eingef\u00fchrt und freigegeben",
                                    "Nein \u2014 aber einzelne machen es trotzdem",
                                    "Nein, und es ist auch nichts geplant"],
                        "badge": "Nur 25 % der Betriebe nutzen generative KI"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Expositions-Liste",
                  "keyword": "STAPEL",
                  "body": "Vier Zeilen, die deine Wochenaufgaben in drei Stapel sortieren \u2014 \u00fcbernehmbar, zuarbeitbar, unantastbar. Inklusive der Zeile, mit der du Stapel zwei in Worte bringst, die deine F\u00fchrungskraft versteht.",
                  "cta": "SCHREIB MIR STAPEL"})

Q = ("Quellen: Melanie Arntz, Michele Dinelli, Oliver Schlenker (IAB), \u201eKI als Jobkiller f\u00fcr "
     "Berufseinsteiger? Entwarnung mit Vorbehalt\u201c, IAB-Forum, 13.10.2026 \u2014 monatliche "
     "Administrativdaten der Bundesagentur f\u00fcr Arbeit, Januar 2021 bis Dezember 2025, rund "
     "22,3 Mio. sozialversicherungspflichtig Vollzeitbesch\u00e4ftigte von 20 bis 64 Jahren; "
     "KI-Exposition nach Eloundou et al. (2024). Sowie IAB-Betriebspanel, IAB-Kurzbericht "
     "08/2026 (rund 15.000 Betriebe, Stand 2025).")

E = ("Einordnung: Die Befunde sind deskriptiv \u2014 die Autoren weisen ausdr\u00fccklich keine Ursache "
     "nach. Wichtiger noch: Alle Altersgruppen liegen unter dem Stand von 2022 (30 bis 39 rund "
     "\u20131,3 %). Die knapp sechs Punkte sind ein relativer Abstand zwischen KI-nahen und "
     "KI-fernen Berufen, kein Wachstum. Die Sch\u00e4tzer f\u00fcr die \u00fcber 30-J\u00e4hrigen sind positiv, "
     "aber nicht statistisch signifikant, und die Exposition misst nur, was Sprachmodelle "
     "k\u00f6nnten \u2014 nicht, ob ein Arbeitgeber KI einsetzt. Als Alternativerkl\u00e4rung nennen die "
     "Autoren selbst die Konjunktur: bei den Jungen ist der Rezessionseffekt mehr als doppelt "
     "so gro\u00df wie der KI-Sch\u00e4tzer.")

TAGS_A = "#kiimjob #arbeitsmarkt #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """KI-nahe Berufe liefen 6 Punkte besser \u2014 bei Leuten in deinem Alter.

Nicht gefragt, nachgez\u00e4hlt. Das IAB hat die Administrativdaten der Bundesagentur f\u00fcr Arbeit ausgewertet: 22,3 Millionen sozialversicherungspflichtig Vollzeitbesch\u00e4ftigte, Januar 2021 bis Dezember 2025.

Bei den 30- bis 39-J\u00e4hrigen entwickelte sich die Besch\u00e4ftigung in stark KI-exponierten Berufen knapp sechs Prozentpunkte besser als in wenig exponierten. Bei den 40- bis 64-J\u00e4hrigen rund f\u00fcnf.

Minus steht bei genau einer Altersgruppe. Und es sind nicht die Erfahrenen.

Um 10 Uhr steht die ganze Zahl \u2014 mit dem Teil, den die Schlagzeilen weglassen.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du rechnest damit, dass es deinen Beruf zuerst trifft, weil KI darin am meisten kann. In deiner Altersgruppe ist das Gegenteil passiert.

Jede Liste der \u201egef\u00e4hrdeten Berufe\u201c misst dasselbe: was ein Programm \u00fcbernehmen k\u00f6nnte. Das IAB hat etwas anderes gemacht und nachgez\u00e4hlt, wer vier Jahre sp\u00e4ter tats\u00e4chlich besch\u00e4ftigt war \u2014 22,3 Millionen Vollzeitbesch\u00e4ftigte, Beh\u00f6rdendaten, keine Umfrage.

Bei den 30- bis 39-J\u00e4hrigen liefen die stark KI-exponierten Berufe knapp sechs Prozentpunkte besser als die wenig exponierten. Bei den 40- bis 64-J\u00e4hrigen rund f\u00fcnf. Negativ ist der Zusammenhang allein bei den 20- bis 29-J\u00e4hrigen: minus 1,2 Punkte.

Nicht die Jahre im Beruf sind also das Risiko. Das Risiko ist, noch nichts zu haben, was die KI nicht kann \u2014 kein Urteil, keine Verantwortung f\u00fcr ein Ergebnis.

Und der Teil, den die Schlagzeilen weglassen: Das ist ein Vorsprung, kein Wachstum. Alle Altersgruppen liegen unter dem Stand von 2022, auch deine.

Um 14 Uhr steht, wie du in 15 Minuten herausfindest, welcher Teil deiner Arbeit in welche Gruppe f\u00e4llt.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am ersten Arbeitstag \u2014 dann entscheidest du, welcher Teil deiner Arbeit 2027 noch dir geh\u00f6rt.

Dein Beruf gilt als KI-nah. Du selbst hast es nie nachgerechnet. Genau diese L\u00fccke geh\u00f6rt im Januar dir.

Denn die Exposition misst, was Sprachmodelle k\u00f6nnten \u2014 nicht, was bei euch tats\u00e4chlich l\u00e4uft. Und da ist der Abstand gro\u00df: Knapp 25 Prozent der Betriebe in Deutschland nutzen generative KI, 2023 waren es noch 5 Prozent. Ab 200 Besch\u00e4ftigten sind es 48 Prozent, unter 10 nur 21. Drei von vier Betrieben haben also noch niemanden, der das vorzeigt.

Die Expositions-Liste, vier Schritte:

1. Roh aufschreiben: Alle Aufgaben einer normalen Arbeitswoche untereinander. Unsortiert, auch die kleinen. Ohne KI.

2. Sortieren lassen: \u201eHier sind meine Aufgaben einer normalen Woche: [einf\u00fcgen]. Sortier sie in drei Gruppen: (a) KI k\u00f6nnte das heute gr\u00f6\u00dftenteils \u00fcbernehmen, (b) KI arbeitet zu, das Urteil bleibt bei mir, (c) KI tr\u00e4gt kaum etwas bei. Begr\u00fcnde jede Zuordnung in einem Satz.\u201c

3. Gruppe a abr\u00e4umen: \u201eNimm die drei h\u00e4ufigsten Aufgaben aus Gruppe a. Schreib mir je einen fertigen Prompt, den ich am ersten Arbeitstag ohne \u00c4nderung benutzen kann.\u201c

4. Gruppe b scharf stellen: \u201eMarkier in Gruppe b, an welcher Stelle genau mein Urteil den Unterschied macht \u2014 ein Satz je Aufgabe, in Worten, die ich meiner F\u00fchrungskraft sagen kann.\u201c

Schritt 4 ist der, der z\u00e4hlt. Gruppe a spart dir Zeit. Gruppe b ist der Grund, warum du im Januar noch gebraucht wirst \u2014 und fast niemand kann sie in einem Satz benennen.

""" + Q + """

""" + TAGS_B

CAP_4 = """Wird in deinem Betrieb KI offiziell eingesetzt?

1 \u2014 Ja, offiziell eingef\u00fchrt und freigegeben
2 \u2014 Nein, aber einzelne machen es trotzdem
3 \u2014 Nein, und es ist auch nichts geplant

Tippe die Zahl in die DM. Heute um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: Knapp 25 Prozent der Betriebe in Deutschland nutzen generative KI, weitere 9 Prozent planen es \u2014 rund 15.000 Betriebe, repr\u00e4sentativ befragt. Ab 200 Besch\u00e4ftigten sind es 48 Prozent, unter 10 nur 21.

Wer bei 2 oder 3 steht, ist nicht abgeh\u00e4ngt. Er steht an der Stelle, an der es im Betrieb noch niemanden gibt, der es vorzeigt.

""" + TAGS_S

CAP_5 = """Schreib mir STAPEL und du bekommst die Vorlage in die DM.

Vier Zeilen, die deine Wochenaufgaben in drei Stapel sortieren: was KI heute \u00fcbernehmen kann, wo sie zuarbeitet und dein Urteil entscheidet, und wo sie nichts beitr\u00e4gt. Inklusive der Zeile, mit der du Stapel zwei in Worte bringst, die deine F\u00fchrungskraft versteht.

Der Gedanke dahinter: Bei den 30- bis 39-J\u00e4hrigen liefen die stark KI-exponierten Berufe knapp sechs Prozentpunkte besser als die wenig exponierten \u2014 nachgez\u00e4hlt an 22,3 Millionen Vollzeitbesch\u00e4ftigten. Negativ war es nur bei den unter 30-J\u00e4hrigen.

Der Unterschied liegt nicht an den Jahren. Er liegt an dem Teil der Arbeit, den die KI nicht tragen kann \u2014 und den musst du benennen k\u00f6nnen, bevor dich jemand danach fragt.

Am ersten Arbeitstag im neuen Jahr hast du 15 Minuten daf\u00fcr. Bis dahin hast du die vier Zeilen.

Schreib STAPEL.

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

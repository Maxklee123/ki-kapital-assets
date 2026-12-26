# -*- coding: utf-8 -*-
# Inhalt 26.12.2026 (Samstag) - Saeule: UNERSETZBAR-FRAMING
# Kernbefund: Vorgesetzte vertrauen demselben Bericht deutlich seltener, wenn
# KI im Spiel war - 24 % gegen 68 % ohne KI. Das Ergebnis selbst sahen sie in
# den Hauptexperimenten nie. Der counterintuitive und zugleich nutzbare Teil:
# der Vertrauensabzug verschwindet fast vollstaendig, wenn KI-Nutzung im
# Betrieb AUSDRUECKLICH erwuenscht ist (47 % gegen 33 % bei Schweigen und 19 %
# bei Verbot; ohne KI 58 %). Nicht die Nutzung entscheidet also, sondern der
# RAHMEN, in dem sie stattfindet. Daraus der Hebel fuer die Saeule
# UNERSETZBAR: KI-Koennen wird nicht durch mehr Nutzung sichtbar wertvoll,
# sondern durch einen gesetzten Rahmen plus sichtbar eigenen Anteil (Urteil,
# Pruefung).
#
# Quelle geprueft: Samuel Meyers, Roman Briker, Yochanan E. Bigman,
# "Psychological reactions to subordinates' LLM use at work", The Leadership
# Quarterly, Bd. 37 (2026), Artikel 102004. Hebrew University of Jerusalem /
# WHU. Sechs Studien: fuenf anreizbasierte Experimente plus eine Feldstudie.
# Stichproben, soweit berichtet: Studie 1 n = 392, Studie 2 n = 601,
# Studie 5 n = 204, Studie 6 n = 321 (akademische Betreuende); Studien 3 und 4
# ohne berichtete Fallzahl.
# Zahlen aus zwei unabhaengigen Berichten wortgleich gegengeprueft
# (American Friends of the Hebrew University, 09.11.2026, und StudyFinds):
# 68 % / 24 % / 11 % (Plagiat) sowie Studie 2: Verbot 19 %, kein Wort 33 %,
# ausdruecklich erwuenscht 47 %, ohne KI 58 %. Bei "erwuenscht" ist der
# Unterschied zu Nicht-Nutzern nicht mehr statistisch signifikant.
# Gemessen wurde Vertrauen als echte Geldentscheidung: Bericht annehmen oder
# 75 Cent aus einem gemeinsamen Bonustopf zahlen, um ihn zu pruefen.
# Weiter berichtet: geringeres Vertrauen haengt mit schlechteren
# Leistungsbewertungen, geringer eingeschaetztem Beitrag zur Organisation und
# geringerer Befoerderungseignung zusammen; Aufgabenwichtigkeit und Erfahrung
# der Vorgesetzten heben den Abzug nicht auf; in Studie 6 sank das Vertrauen
# mit dem Anteil, den ein Detektor markierte.
#
# EHRLICHKEIT (Frame 5 von Reel A, dazu Einordnung in jeder laengeren Caption):
# (1) Laborexperimente, keine echten Betriebe. In den Hauptexperimenten sahen
# die Vorgesetzten die Arbeit NICHT, sondern nur einen Detektor-Hinweis -
# Qualitaet kann den Effekt deshalb nicht erklaeren, aber die Situation ist
# auch nicht der Arbeitsalltag. (2) Die Befoerderungs-Befunde sind BEWERTUNGEN
# im Experiment, keine echten Befoerderungen. (3) OFFENLEGUNG wurde NICHT
# geprueft: die Vorgesetzten erfuhren von der KI-Nutzung ueber einen Detektor,
# nicht vom Mitarbeiter. Dass Verstecken schadet, ist die SORGE der Autoren,
# kein Messergebnis - deshalb baut der Workflow ausdruecklich auf dem, was
# gemessen wurde: den Rahmen. (4) KI-Detektoren sind in der Praxis unzuverlaessig;
# hier waren sie ein Versuchsinstrument, kein Werkzeug fuer den Arbeitsalltag.
#
# Abgrenzung zu den Vortagen: 25.12. Stepstone / wen man zuerst fragt (JOB),
# 24.12. IAB / KI-Exposition nach Alter (AENGSTE), 23.12. AKAD / Beschluesse
# (JOB), 21.12. ActivTrak / Fokuszeit (JOB), 20.12. New York Fed (AENGSTE),
# 19.12. Bain / fehlendes Messgeraet (UNERSETZBAR), 29.11. IW / Schatten-KI.
# Unterschied zum 19.12.: dort fehlte den Firmen das MESSGERAET fuer KI-Koennen.
# Hier ist das Messgeraet vorhanden und schlaegt in die falsche Richtung aus -
# KI-Nutzung wird gesehen und ABGEZOGEN. Unterschied zum 29.11.: dort die
# EINGABESEITE (welche Tools der Betrieb bereitstellt), hier die REAKTION des
# Vorgesetzten auf eine fertige Abgabe. Unterschied zum 28.11. (HiBob-Raster,
# Befoerderung): dort das Raster selbst, hier der Vertrauens-Mechanismus, der
# die Bewertung im Raster nach unten zieht. Erstmals: der Rahmen als Hebel.
DATE = "2026-12-26"
PILLAR = "UNERSETZBAR-FRAMING"

NB = "\u00a0"

SRC = ("Meyers / Briker / Bigman, The Leadership Quarterly 37 (2026), "
       "Art. 102004 \u00b7 Studie" + NB + "1, n" + NB + "=" + NB + "392")
SRC2 = ("The Leadership Quarterly 37 (2026) \u00b7 Studie" + NB + "2, "
        "n" + NB + "=" + NB + "601 Vorgesetzte")
SRC3 = ("Laborexperimente, keine Betriebe \u00b7 Arbeit wurde nicht gesehen \u00b7 "
        "Befoerderung = Bewertung, nicht Realit\u00e4t \u00b7 Offenlegung ungepr\u00fcft")
SRC4 = ("The Leadership Quarterly 37 (2026) \u00b7 sechs Studien \u00b7 "
        "Studie" + NB + "5, n" + NB + "=" + NB + "204")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du machst inzwischen den halben Bericht mit KI \u2014 und sagst es im B\u00fcro niemandem.",
                "green_text": "Genau dieses Schweigen kostet dich das Vertrauen deines Chefs."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Dein Chef bewertet nicht dein Ergebnis. Er bewertet, wie es entstanden ist.",
                "body": "In den Hauptexperimenten sahen die Vorgesetzten die Arbeit **gar nicht** \u2014 nur den Hinweis, dass KI beteiligt war. Entschieden haben sie mit echtem Geld: Bericht annehmen oder **75 Cent** zahlen, um ihn zu pr\u00fcfen.",
                "src": SRC,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "24" + NB + "%",
                "caption": "so oft nahmen Vorgesetzte den Bericht an, wenn KI beteiligt war",
                "body": "Ohne KI waren es **68" + NB + "%.** Bei abgeschriebener Arbeit **11" + NB + "%.** KI landet also n\u00e4her beim Plagiat als bei der eigenen Leistung \u2014 **bei identischer Aufgabe.**",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Der Abzug h\u00e4ngt nicht an der KI. Er h\u00e4ngt am Rahmen.",
                "body": "Verbietet der Betrieb KI: **19" + NB + "%** Vertrauen. Sagt er nichts: **33" + NB + "%.** Ist KI **ausdr\u00fccklich erw\u00fcnscht: 47" + NB + "%** \u2014 gegen **58" + NB + "%** ohne KI. Dann ist der Unterschied statistisch nicht mehr nachweisbar.",
                "src": SRC2,
                "size": 54}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Das war ein Labor, kein Grossraumb\u00fcro.",
                "body": "Die Vorgesetzten erfuhren von der KI \u00fcber einen **Detektor,** nicht vom Mitarbeiter \u2014 **Offenlegung wurde nicht gepr\u00fcft.** Und \u201eBef\u00f6rderung\u201c hei\u00dft hier: eine **Einsch\u00e4tzung im Experiment,** keine echte.",
                "src": SRC3,
                "size": 52}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du lieferst sauber ab und wirst trotzdem schw\u00e4cher bewertet als der Kollege daneben.",
                "green_text": "Es liegt nicht an deiner Arbeit. Es liegt an einem Satz, den niemand gesagt hat."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Geringeres Vertrauen bleibt nicht beim Vertrauen. Es landet in der Bewertung.",
                "body": "Wo Vorgesetzte weniger vertrauten, fielen auch **Leistungsbewertung,** eingesch\u00e4tzter **Beitrag zur Organisation** und **Bef\u00f6rderungseignung** schlechter aus. Erfahrung der Vorgesetzten half nicht.",
                "src": SRC4,
                "size": 52}),
    ("number", {"kick": "DIE ZAHL",
                "big": "47" + NB + "%",
                "caption": "Vertrauen, wenn KI im Betrieb ausdruecklich erwuenscht ist",
                "body": "Bei Schweigen **33" + NB + "%,** bei Verbot **19" + NB + "%.** Derselbe Mitarbeiter, dieselbe Aufgabe, dieselbe KI \u2014 der Unterschied ist **allein der ausgesprochene Rahmen.**",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Du schreibst keine Firmenrichtlinie. Du holst dir einen Satz.",
                "body": "Was im Experiment wirkte, war nicht Offenlegung, sondern **Erlaubnis, die ausgesprochen ist.** Genau die kannst du dir f\u00fcr deine eigene Aufgabe holen \u2014 in einer Nachricht, schriftlich, vor der n\u00e4chsten Abgabe.",
                "src": SRC2,
                "size": 54}),
    ("steps",  {"kick": "DIE RAHMEN-ZEILE \u2014 4 SCHRITTE",
                "title": "15 Minuten, und deine KI-Arbeit z\u00e4hlt wieder als deine Arbeit",
                "steps": [
                    "Regel holen, schriftlich: **\u201eIch nutze f\u00fcr [Aufgabe] KI als Zuarbeit. Ist das f\u00fcr dich in Ordnung \u2014 und woran soll ich mich dabei halten?\u201c** Kein Flurgespr\u00e4ch.",
                    "Anteil trennen, in der Abgabe: **\u201eKI hat [Rohentwurf / Tabelle / Zusammenfassung] geliefert. Gepr\u00fcft und entschieden habe ich: [zwei Stellen].\u201c**",
                    "Pr\u00fcfspur zeigen: Nenne **die eine** Stelle, die du gegengelesen hast, und woran du sie gepr\u00fcft hast. Nicht alles \u2014 eine. Das ist der Teil, den die KI nicht liefert.",
                    "Rahmen verankern: Bitte, die Antwort aus Schritt 1 einmal im Team sichtbar zu machen \u2014 Protokoll oder Kanal. Dann gilt sie nicht nur f\u00fcr dich allein.",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am Montag um 9 willst du das nicht erst suchen.",
                "save_title": "Sicher dir das f\u00fcr Montag, 9 Uhr",
                "save_sub": "Schritt 1 ist eine Nachricht. Danach z\u00e4hlt die Arbeit wieder dir."}),
]

STORY_1 = ("teaser", {"kick": "SAMSTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "24 % statt 68 %: so viel Vertrauen kostet KI im Job",
                      "body": "Vorgesetzte nahmen denselben Bericht in **68" + NB + "%** der F\u00e4lle an, wenn er ohne KI entstand \u2014 mit KI nur in **24" + NB + "%.** Die Arbeit selbst haben sie dabei nie gesehen. Sechs Studien, u.\u00a0a. **601** Vorgesetzte. Um 10 Uhr steht die ganze Zahl \u2014 samt der Bedingung, unter der der Abzug fast verschwindet.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wei\u00df dein Chef, dass du mit KI arbeitest?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["Ja, ausdr\u00fccklich besprochen und erlaubt",
                                    "Vermutlich geahnt, aber nie gesagt",
                                    "Nein \u2014 und das soll auch so bleiben"],
                        "badge": "Ohne Rahmen: 33 % Vertrauen. Mit: 47 %"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Rahmen-Zeile",
                  "keyword": "RAHMEN",
                  "body": "Vier Zeilen: die Nachricht, mit der du dir die Erlaubnis einmal schriftlich holst. Die Abgabe-Zeile, die deinen eigenen Anteil benennt. Die Pruefspur. Und der Satz, der den Rahmen im Team sichtbar macht.",
                  "cta": "SCHREIB MIR RAHMEN"})

Q = ("Quelle: Samuel Meyers, Roman Briker, Yochanan E. Bigman, \u201ePsychological reactions to "
     "subordinates\u2019 LLM use at work\u201c, The Leadership Quarterly, Band 37 (2026), Artikel 102004. "
     "Sechs Studien, f\u00fcnf anreizbasierte Experimente plus eine Feldstudie; berichtete Fallzahlen "
     "u.\u00a0a. 392, 601, 204 und 321 Teilnehmende. Gemessen wurde Vertrauen als Geldentscheidung: "
     "Bericht annehmen oder 75 Cent zahlen, um ihn zu pr\u00fcfen.")

E = ("Einordnung: Das sind Laborexperimente, keine Betriebe. In den Hauptexperimenten sahen die "
     "Vorgesetzten die Arbeit nicht, sondern nur einen Detektor-Hinweis \u2014 Qualit\u00e4t kann den Effekt "
     "deshalb nicht erkl\u00e4ren, der Arbeitsalltag ist das aber auch nicht. Die Bef\u00f6rderungs-Befunde "
     "sind Einsch\u00e4tzungen im Experiment, keine echten Bef\u00f6rderungen. Und Offenlegung wurde nicht "
     "gepr\u00fcft: die Vorgesetzten erfuhren von der KI \u00fcber einen Detektor, nicht vom Mitarbeiter. "
     "Dass Verstecken schadet, ist die Sorge der Autoren, kein Messergebnis.")

TAGS_A = "#kiimjob #karriere #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """24 Prozent statt 68: So viel Vertrauen kostet KI-Nutzung im Job.

Vorgesetzte nahmen denselben Bericht in 68 Prozent der F\u00e4lle einfach an, wenn er ohne KI entstanden war. Mit KI nur in 24 Prozent. Bei abgeschriebener Arbeit waren es 11 Prozent.

Das Entscheidende: Die Arbeit selbst haben sie nie gesehen. Nur den Hinweis, dass KI beteiligt war.

Es geht hier also nicht um Qualit\u00e4t. Es geht darum, wie Arbeit gelesen wird, wenn eine Maschine mitgearbeitet hat.

Um 10 Uhr steht die ganze Zahl \u2014 samt der einen Bedingung, unter der dieser Abzug fast vollst\u00e4ndig verschwindet.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du machst inzwischen den halben Bericht mit KI \u2014 und sagst es im B\u00fcro niemandem.

Sechs Studien haben gemessen, was dann passiert. Vorgesetzte bekamen einen Bericht und mussten mit echtem Geld entscheiden: annehmen oder 75 Cent aus dem gemeinsamen Bonustopf zahlen, um ihn zu pr\u00fcfen.

Ohne KI nahmen sie ihn in 68 Prozent der F\u00e4lle an. Mit KI in 24. Bei abgeschriebener Arbeit in 11. KI landet damit n\u00e4her am Plagiat als an der eigenen Leistung \u2014 bei identischer Aufgabe.

Die Arbeit selbst sahen sie in den Hauptexperimenten nie. Qualit\u00e4t kann den Abzug also nicht erkl\u00e4ren.

Und jetzt der Teil, der die Sache drehbar macht: Verbietet der Betrieb KI, liegt das Vertrauen bei 19 Prozent. Sagt er nichts, bei 33. Ist KI ausdr\u00fccklich erw\u00fcnscht, bei 47 \u2014 gegen 58 Prozent ohne KI. Dann ist der Unterschied statistisch nicht mehr nachweisbar.

Nicht die Nutzung kostet dich also das Vertrauen. Der fehlende Rahmen tut es.

Um 14 Uhr steht der Workflow dazu: wie du dir diesen Rahmen in 15 Minuten selbst holst, ohne eine Firmenrichtlinie zu schreiben.

""" + Q + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag um 9, bevor du die erste Aufgabe abgibst, bei der die KI mitgearbeitet hat.

Du lieferst sauber ab und wirst trotzdem schw\u00e4cher bewertet als der Kollege daneben. Das liegt nicht an deiner Arbeit, sondern an einem Satz, den niemand gesagt hat.

Gemessen wurde: Wo Vorgesetzte KI-Nutzern weniger vertrauten, fielen auch Leistungsbewertung, eingesch\u00e4tzter Beitrag zur Organisation und Bef\u00f6rderungseignung schlechter aus. Ist KI im Betrieb dagegen ausdr\u00fccklich erw\u00fcnscht, steigt das Vertrauen von 33 auf 47 Prozent \u2014 und der Abstand zu Nicht-Nutzern ist nicht mehr nachweisbar.

Die Rahmen-Zeile, vier Schritte:

1. Regel holen, schriftlich: \u201eIch nutze f\u00fcr [Aufgabe] KI als Zuarbeit. Ist das f\u00fcr dich in Ordnung \u2014 und woran soll ich mich dabei halten?\u201c Kein Flurgespr\u00e4ch, eine Nachricht.

2. Anteil trennen, in der Abgabe: \u201eKI hat [Rohentwurf, Tabelle, Zusammenfassung] geliefert. Gepr\u00fcft und entschieden habe ich: [die zwei Stellen].\u201c

3. Pr\u00fcfspur zeigen: Nenne die eine Stelle, die du gegengelesen hast, und woran du sie gepr\u00fcft hast. Nicht alles \u2014 eine. Genau das liefert die KI n\u00e4mlich nicht mit.

4. Rahmen verankern: Bitte darum, die Antwort aus Schritt 1 einmal im Team sichtbar zu machen, im Protokoll oder im Kanal. Dann gilt sie nicht nur f\u00fcr dich allein.

Schritt 1 ist der, der den Unterschied macht. Die Erlaubnis muss ausgesprochen sein, nicht geahnt.

Wichtig und ehrlich: Dass Offenlegung hilft, wurde nicht gepr\u00fcft \u2014 im Experiment erfuhren die Vorgesetzten von der KI \u00fcber einen Detektor. Belegt ist der Rahmen, nicht das Gest\u00e4ndnis. Deshalb beginnt der Workflow mit der Regel, nicht mit dem Bekenntnis.

""" + Q + """

""" + TAGS_B

CAP_4 = """Wei\u00df dein Chef, dass du mit KI arbeitest?

1 \u2014 Ja, ausdr\u00fccklich besprochen und erlaubt
2 \u2014 Vermutlich geahnt, aber nie gesagt
3 \u2014 Nein, und das soll auch so bleiben

Tippe die Zahl in die DM. Heute um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: Vorgesetzte nahmen denselben Bericht in 68 Prozent der F\u00e4lle an, wenn er ohne KI entstand, und nur in 24 Prozent mit KI. Entscheidend war aber der Rahmen: bei Verbot 19 Prozent Vertrauen, bei Schweigen 33, bei ausdr\u00fccklich erw\u00fcnschter KI 47.

Wer bei 2 steht, sitzt also genau im teuersten Feld \u2014 nicht verboten, aber auch nie erlaubt.

""" + TAGS_S

CAP_5 = """Schreib mir RAHMEN und du bekommst die Vorlage in die DM.

Vier Zeilen: die Nachricht, mit der du dir die Erlaubnis einmal schriftlich holst. Die Abgabe-Zeile, die deinen eigenen Anteil benennt. Die Pr\u00fcfspur, die zeigt, was du gegengelesen hast. Und der Satz, der den Rahmen im Team sichtbar macht.

Der Gedanke dahinter: Vertrauen in denselben Bericht f\u00e4llt von 68 auf 24 Prozent, sobald KI im Spiel ist. Ist KI im Betrieb ausdr\u00fccklich erw\u00fcnscht, steht es wieder bei 47 gegen 58 \u2014 kein nachweisbarer Unterschied mehr.

Mehr KI-Nutzung macht dich also nicht sichtbar wertvoller. Ein ausgesprochener Rahmen tut es.

Am Montag um 9 hast du 15 Minuten daf\u00fcr. Bis dahin hast du die vier Zeilen.

Schreib RAHMEN.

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

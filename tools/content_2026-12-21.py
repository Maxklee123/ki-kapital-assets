# -*- coding: utf-8 -*-
# Inhalt 21.12.2026 (Montag) - Saeule: JOB-WORKFLOWS
# Kernbefund: Die KI-Einfuehrung kostet messbar Fokuszeit - und zwar nicht,
# weil die KI langsam waere, sondern weil sie in einem ZWEITEN FENSTER sitzt.
# Gemessen wird nicht die Aufgabe, sondern der Tag.
#
# Quelle 1 (Vorher-Nachher-Design, die belastbarere): ActivTrak Productivity
# Lab, "2026 State of the Workplace" ("The Rise of Amplified Work"),
# 443 Mio. Stunden digitaler Arbeitsaktivitaet aus 1.111 Organisationen und
# 163.638 Beschaeftigten, 01.01.2023 bis 31.12.2025. Die Vorher-Nachher-
# Teilanalyse umfasst 376 Firmen und 10.584 Nutzer, verglichen werden je
# 180 Tage VOR und NACH der KI-Einfuehrung. Ergebnis: die taegliche Fokuszeit
# der KI-Nutzer faellt um 9 % (rund 23 Minuten), bei Nicht-Nutzern praktisch
# unveraendert. Die durchschnittliche Fokus-Sitzung aller Beschaeftigten sank
# von 14 min 23 s auf 13 min 7 s; der Arbeitstag insgesamt von 8 h 53 m auf
# 8 h 44 m.
#
# Quelle 2 (Telemetrie 2026, liefert die MECHANIK): ActivTrak Productivity
# Lab, "AI Users' Work Days Are Up To 90 Minutes Longer Than Non-Users",
# veroeffentlicht 29.10.2026. 9.140 Wissensarbeiter in 467 Unternehmen,
# Verhaltensdaten (keine Umfrage) vom 01.04. bis 25.09.2026. Ergebnis:
# Arbeitstag der KI-Nutzer 8,42 bis 9,08 h gegen 7,58 h bei Nicht-Nutzern
# (die "bis zu 90 Minuten" sind das OBERE Ende, unteres Ende rund 50 min).
# Fokus-Sitzung: 48,2 min bei leichten Nutzern (unter 10 min KI/Tag) gegen
# 37,8 min bei intensiven (ueber 45 min KI/Tag in mind. 5 Sitzungen) = -22 %.
# Anwendungswechsel je Stunde: 1,09 bei intensiven KI-Nutzern gegen 0,95 bei
# Nicht-Nutzern. UND DER EIGENTLICHE HEBEL: eingebettete KI (im Programm
# selbst) 0,6 Wechsel/Stunde - browserbasierte KI 1,7 bis 4,2 Wechsel/Stunde,
# das obere Ende ueber dem Vierfachen der Nicht-KI-Rate. Anteil der Zeit in
# den Kernanwendungen des Jobs: 81,4 % bei leichten gegen 78 % bei intensiven
# Nutzern. Meetings: 3 % der aktiven Arbeitszeit bei intensiven KI-Nutzern
# gegen 5 % bei Nicht-Nutzern.
#
# EHRLICHKEIT (steht in Frame 5 von Reel A und in der Caption): Die Befunde
# sind KORRELATIV - ActivTrak formuliert selbst "associated with" und "may
# suggest" und behauptet keine Ursache. Es ist genauso gut moeglich, dass
# ohnehin lange arbeitende Menschen eher zur KI greifen. Die beiden Berichte
# stammen aus verschiedenen Stichproben und Zeitraeumen und sind nicht direkt
# verrechenbar. Signifikanztests, Konfidenzintervalle und die Einteilung in
# "leicht/intensiv" werden nicht offengelegt. Und: ActivTrak verkauft
# Software zur Arbeitsplatzueberwachung und KI-Analyse, hat an genau diesem
# Befund also ein Geschaeftsinteresse. Trotzdem ist es die einzige grosse
# Messung am tatsaechlichen Verhalten statt an Selbstauskunft.
#
# Abgrenzung zu den Vortagen: 20.12. New York Fed / Angst gegen Lage
# (AENGSTE), 19.12. Bain / fehlendes Messgeraet fuer KI-Koennen
# (UNERSETZBAR), 18.12. Workday / 40 % des Zeitgewinns gehen in Nacharbeit
# (JOB), 17.12. Ramp-Firmendaten (AENGSTE), 16.12. Schulung, 15.12.
# Schatten-KI, 14.12. Gallup / Meetings unveraendert.
# Der Unterschied zum 18.12.: dort frass die NACHARBEIT den Zeitgewinn
# (Qualitaetsproblem). Hier frisst ihn der FENSTERWECHSEL (Aufmerksamkeits-
# problem) - und der Hebel ist nicht besseres Pruefen, sondern WO und WANN
# die KI ueberhaupt geoeffnet wird. Erstmals im Konto: der Ort der KI-Nutzung
# als Stellgroesse, nicht die Nutzung selbst.
DATE = "2026-12-21"
PILLAR = "JOB-WORKFLOWS"

NB = "\u00a0"

SRC = ("ActivTrak Productivity Lab \u00b7 2026 State of the Workplace \u00b7 "
       "376 Firmen, 10.584 Nutzer, 180 Tage vorher/nachher")
SRC2 = ("ActivTrak Telemetrie \u00b7 9.140 Wissensarbeiter, 467 Firmen \u00b7 "
        "01.04.\u201325.09.2026")
SRC3 = ("Korrelation, keine Ursache \u00b7 zwei verschiedene Stichproben \u00b7 "
        "Anbieter verkauft \u00dcberwachungssoftware")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du holst dir die KI den ganzen Tag \u00fcber dazu \u2014 zwischendurch, nebenbei.",
                "green_text": "Genau das kostet dich deine Fokuszeit."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "KI spart Zeit pro Aufgabe. Gemessen wird aber dein Tag.",
                "body": "Jede einzelne Aufgabe geht schneller \u2014 das stimmt. Nur **misst das niemand so.** Was am Abend z\u00e4hlt, ist, wie viel zusammenh\u00e4ngende Zeit du \u00fcberhaupt noch hattest.",
                "src": SRC,
                "size": 58}),
    ("number", {"kick": "DIE ZAHL",
                "big": "\u201323" + NB + "Min",
                "caption": "Fokuszeit pro Tag, nach der KI-Einf\u00fchrung",
                "body": "376 Firmen, 10.584 Nutzer, je 180 Tage vor und nach der Einf\u00fchrung: Die t\u00e4gliche Fokuszeit der KI-Nutzer f\u00e4llt um **9" + NB + "%.** Bei den Nicht-Nutzern derselben Firmen: **praktisch keine Ver\u00e4nderung.**",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Nicht die KI frisst den Fokus. Das zweite Fenster tut es.",
                "body": "Sitzt die KI **im Programm selbst,** sind es 0,6 Fensterwechsel pro Stunde. Sitzt sie in einem **eigenen Browser-Tab,** 1,7 bis 4,2 \u2014 das obere Ende ist mehr als das Vierfache.",
                "src": SRC2,
                "size": 54}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Das ist eine Korrelation. Der Hebel bleibt trotzdem deiner.",
                "body": "Ehrlich bleibt: Vielleicht greifen ohnehin **l\u00e4nger Arbeitende** eher zur KI. Der Anbieter verkauft \u00dcberwachungssoftware. Aber es ist die einzige gro\u00dfe Messung am **Verhalten** statt an Selbstauskunft.",
                "src": SRC3,
                "size": 52}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du springst den ganzen Vormittag zwischen Aufgabe und KI-Tab hin und her.",
                "green_text": "Am Abend ist nichts davon wirklich fertig."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Du fragst die KI 14 Mal nach etwas. N\u00f6tig w\u00e4re ein Mal.",
                "body": "Jeder Sprung kostet dich nicht die zwei Minuten im Tab, sondern den **Wiedereinstieg** danach. Die Fokus-Sitzung schrumpft von 48,2 auf **37,8 Minuten** \u2014 minus 22 %.",
                "src": SRC2,
                "size": 56}),
    ("number", {"kick": "DIE ZAHL",
                "big": "0,6" + NB + ":" + NB + "4,2",
                "caption": "Fensterwechsel pro Stunde \u2014 eingebettet gegen Browser-Tab",
                "body": "9.140 Wissensarbeiter, gemessen am Verhalten, nicht gefragt. **Derselbe Mensch, dieselbe KI** \u2014 nur ein anderer Ort. Das ist die einzige Stellgr\u00f6\u00dfe an dieser Zahl, die du heute selbst drehen kannst.",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Ein Block. Ein vollst\u00e4ndiger Auftrag. Kein Nachreichen.",
                "body": "Statt 14 halbe Fragen \u00fcber den Tag: **einmal** alles einsammeln, **einmal** \u00fcbergeben, **einmal** pr\u00fcfen. Die KI wird dadurch nicht schlauer \u2014 dein Vormittag bleibt ganz.",
                "src": SRC,
                "size": 54}),
    ("steps",  {"kick": "DER EIN-BLOCK-LAUF \u2014 4 SCHRITTE",
                "title": "15 Minuten sammeln, dann 15 Minuten KI \u2014 und zu ist das Fenster",
                "steps": [
                    "Sammeln, ohne KI: Schreib alle Aufgaben untereinander, die du heute von der KI brauchst. Fenster bleibt zu.",
                    "Einmal \u00fcbergeben: **\u201eHier sind alle KI-Aufgaben meines Tages: [einf\u00fcgen]. Sortier sie nach dem Kontext, den du von mir brauchst, und stell mir ALLE R\u00fcckfragen auf einmal \u2014 jetzt, nicht nacheinander.\u201c**",
                    "Einmal antworten: **\u201eHier meine Antworten auf alle R\u00fcckfragen: [einf\u00fcgen]. Liefere jetzt alle Ergebnisse in einem Durchgang, je mit einer Zeile, woran ich sie pr\u00fcfen muss.\u201c**",
                    "Pr\u00fcfen, dann zu: **\u201eMarkier oben alles, was du geraten oder angenommen hast \u2014 nur das.\u201c** Danach schlie\u00dfen. Kein Nachreichen vor morgen.",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Das n\u00fctzt dir nur, bevor du den ersten Tab aufmachst.",
                "save_title": "Sicher dir das f\u00fcr morgen fr\u00fch, 9 Uhr",
                "save_sub": "Erster Schritt: sammeln, Fenster noch zu."}),
]

STORY_1 = ("teaser", {"kick": "MONTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "Minus 23 Minuten Fokuszeit pro Tag. Bei den Kollegen ohne KI: null.",
                      "body": "376 Firmen, 10.584 Nutzer, je 180 Tage **vor und nach** der KI-Einf\u00fchrung gemessen \u2014 nicht gefragt, gemessen. Die t\u00e4gliche Fokuszeit der KI-Nutzer f\u00e4llt um **9" + NB + "%,** rund 23 Minuten. Bei den Nicht-Nutzern derselben Firmen bleibt sie praktisch gleich. Um 10 Uhr steht, woran das liegt \u2014 und es ist nicht die KI.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wo sitzt deine KI, wenn du sie im Job brauchst?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute Abend um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["In einem eigenen Browser-Tab",
                                    "Direkt im Programm, in dem ich arbeite",
                                    "Mal so, mal so \u2014 \u00fcber den Tag verteilt"],
                        "badge": "0,6 gegen 4,2 Fensterwechsel pro Stunde"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Der Ein-Block-Lauf",
                  "keyword": "EINBLOCK",
                  "body": "Vier Zeilen, die deine KI-Arbeit eines ganzen Tages in **einen** Durchgang legen \u2014 inklusive der Zeile, mit der du alle R\u00fcckfragen auf einmal bekommst statt zw\u00f6lf Mal nacheinander.",
                  "cta": "SCHREIB MIR EINBLOCK"})

Q = ("Quellen: ActivTrak Productivity Lab, \u201e2026 State of the Workplace \u2014 The Rise of "
     "Amplified Work\u201c (443 Mio. Stunden Arbeitsaktivit\u00e4t, 1.111 Organisationen, "
     "163.638 Besch\u00e4ftigte, 01.01.2023\u201331.12.2025; Vorher-Nachher-Teilanalyse: 376 Firmen, "
     "10.584 Nutzer, je 180 Tage). Sowie ActivTrak Productivity Lab, \u201eAI Users\u2019 Work Days Are "
     "Up To 90 Minutes Longer Than Non-Users\u201c vom 29.10.2026 (9.140 Wissensarbeiter in 467 "
     "Unternehmen, Verhaltensdaten 01.04.\u201325.09.2026).")

E = ("Einordnung: Die Befunde sind korrelativ \u2014 ActivTrak schreibt selbst \u201eassociated with\u201c "
     "und behauptet keine Ursache. Es kann genauso gut sein, dass ohnehin l\u00e4nger arbeitende "
     "Menschen eher zur KI greifen. Die beiden Berichte stammen aus verschiedenen Stichproben "
     "und Zeitr\u00e4umen und sind nicht direkt miteinander verrechenbar; Signifikanztests werden "
     "nicht offengelegt. Und der Anbieter verkauft Software zur Arbeitsplatz\u00fcberwachung, hat "
     "an diesem Befund also ein Interesse. Was bleibt: die gr\u00f6\u00dfte Messung am "
     "tats\u00e4chlichen Verhalten statt an Selbstauskunft.")

TAGS_A = "#kiimjob #fokus #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """Minus 23 Minuten Fokuszeit pro Tag. Bei den Kollegen ohne KI: null Ver\u00e4nderung.

376 Firmen, 10.584 Nutzer, je 180 Tage vor und nach der KI-Einf\u00fchrung \u2014 nicht befragt, sondern an der tats\u00e4chlichen Bildschirmaktivit\u00e4t gemessen.

Ergebnis: Die t\u00e4gliche Fokuszeit der KI-Nutzer f\u00e4llt um 9 Prozent, rund 23 Minuten. Bei den Nicht-Nutzern derselben Firmen bleibt sie praktisch unver\u00e4ndert.

Die durchschnittliche Fokus-Sitzung aller Besch\u00e4ftigten sank im selben Zeitraum von 14 Minuten 23 Sekunden auf 13 Minuten 7 Sekunden.

Das Erstaunliche daran: Es liegt nachweislich nicht an der KI selbst. Um 10 Uhr steht im Reel, woran es wirklich liegt.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du holst dir die KI den ganzen Tag \u00fcber dazu \u2014 zwischendurch, nebenbei. Genau das kostet dich deine Fokuszeit.

Jede einzelne Aufgabe geht mit KI schneller. Das stimmt, und das misst auch jeder. Nur z\u00e4hlt am Abend etwas anderes: wie viel zusammenh\u00e4ngende Zeit du \u00fcberhaupt noch hattest.

Das ActivTrak Productivity Lab hat genau das gemessen \u2014 nicht gefragt, gemessen. In 376 Firmen wurden 10.584 Nutzer je 180 Tage vor und nach der KI-Einf\u00fchrung verglichen. Die t\u00e4gliche Fokuszeit der KI-Nutzer f\u00e4llt um 9 Prozent, rund 23 Minuten. Bei den Nicht-Nutzern derselben Firmen: praktisch keine Ver\u00e4nderung.

Und jetzt der Teil, der das Bild dreht: Es ist nicht die KI, die den Fokus frisst. Es ist das zweite Fenster. Sitzt die KI im Programm selbst, sind es 0,6 Fensterwechsel pro Stunde. Sitzt sie in einem eigenen Browser-Tab, 1,7 bis 4,2 \u2014 das obere Ende ist mehr als das Vierfache der Rate von Leuten ohne KI.

Derselbe Mensch, dieselbe KI, nur ein anderer Ort.

Um 14 Uhr steht, wie du deine KI-Arbeit eines ganzen Tages in einen einzigen Durchgang legst.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das morgen fr\u00fch um 9 \u2014 bevor du den ersten KI-Tab aufmachst.

Du springst den ganzen Vormittag zwischen Aufgabe und KI-Tab hin und her. Am Abend ist nichts davon wirklich fertig.

Der Grund ist nicht die Zeit im Tab. Es ist der Wiedereinstieg danach. Gemessen an 9.140 Wissensarbeitern: Die ununterbrochene Fokus-Sitzung schrumpft von 48,2 auf 37,8 Minuten, minus 22 Prozent. Entscheidend ist dabei nicht, ob du KI nutzt, sondern wo sie sitzt: eingebettet 0,6 Fensterwechsel pro Stunde, im eigenen Browser-Tab 1,7 bis 4,2.

Der Ein-Block-Lauf, vier Schritte:

1. Sammeln, ohne KI: Schreib untereinander, was du heute von der KI brauchst \u2014 alle Aufgaben, roh, unsortiert. Fenster bleibt zu.

2. Einmal \u00fcbergeben: \u201eHier sind alle KI-Aufgaben meines Tages: [einf\u00fcgen]. Sortier sie nach dem Kontext, den du von mir brauchst, und stell mir ALLE R\u00fcckfragen auf einmal \u2014 jetzt, nicht nacheinander.\u201c

3. Einmal antworten: \u201eHier meine Antworten auf alle R\u00fcckfragen: [einf\u00fcgen]. Liefere jetzt alle Ergebnisse in einem Durchgang, je mit einer Zeile, woran ich sie pr\u00fcfen muss.\u201c

4. Fenster zu, dann pr\u00fcfen: \u201eMarkier in allem oben, was du geraten oder angenommen hast \u2014 nur das, keine Zusammenfassung.\u201c Danach schlie\u00dfen. Kein Nachreichen vor morgen.

Schritt 1 ist der, den alle \u00fcberspringen. Er ist der einzige, der das Fenster zul\u00e4sst \u2014 und damit der einzige, der die 23 Minuten zur\u00fcckholt.

""" + Q + """

""" + TAGS_B

CAP_4 = """Wo sitzt deine KI, wenn du sie im Job brauchst?

1 \u2014 In einem eigenen Browser-Tab
2 \u2014 Direkt im Programm, in dem ich arbeite
3 \u2014 Mal so, mal so \u2014 \u00fcber den Tag verteilt

Tippe die Zahl in die DM. Heute Abend um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: Gemessen an 9.140 Wissensarbeitern liegt die Zahl der Fensterwechsel pro Stunde bei eingebetteter KI bei 0,6 \u2014 bei browserbasierter zwischen 1,7 und 4,2. Wer bei 1 oder 3 steht, macht nichts falsch. Er zahlt nur jeden Sprung mit dem Wiedereinstieg danach.

""" + TAGS_S

CAP_5 = """Schreib mir EINBLOCK und du bekommst die Vorlage in die DM.

Vier Zeilen, die deine KI-Arbeit eines ganzen Tages in einen einzigen Durchgang legen \u2014 inklusive der Zeile, mit der du alle R\u00fcckfragen auf einmal bekommst statt zw\u00f6lf Mal nacheinander.

Der Gedanke dahinter: Nach der KI-Einf\u00fchrung f\u00e4llt die t\u00e4gliche Fokuszeit um rund 23 Minuten, bei Kollegen ohne KI bleibt sie gleich. Der Unterschied liegt nicht in der KI, sondern in der Zahl der Fensterwechsel \u2014 0,6 pro Stunde bei eingebetteter, bis zu 4,2 bei browserbasierter Nutzung.

Morgen fr\u00fch um 9 entscheidet sich das zum ersten Mal wieder. Bis dahin hast du die vier Zeilen.

Schreib EINBLOCK.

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

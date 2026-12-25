# -*- coding: utf-8 -*-
# Inhalt 25.12.2026 (Freitag) - Saeule: JOB-WORKFLOWS
# Kernbefund: Fast jeder Dritte in Deutschland fragt bei FACHLICHEN Fragen im
# Job lieber die KI als Kollegen oder Vorgesetzte. Der Grund ist aber nicht
# Qualitaet, sondern die HUERDE: 89 % wollen sofort eine Antwort, ohne jemanden
# zu unterbrechen, 76 % wollen Fragen stellen duerfen, die sie selbst fuer dumm
# halten, 73 % heikle Themen ohne Folgen ansprechen. Gleichzeitig wird die KI
# fast nur als Abruf benutzt (Informationssuche 69 %, Texte 57 %, Uebersetzen
# 45 %) - also genau NICHT so, wie man einen guten Kollegen brieft.
# Daraus der Workflow des Tages: die Uebergabe schaerfen statt die Frage.
#
# Quelle: The Stepstone Group, "Hiring Trends Update Herbst 2026",
# Pressemitteilung vom 07.12.2026. Befragung 24.09.-13.10.2026 in Deutschland,
# 7.652 Kandidatinnen und Kandidaten sowie 1.227 Recruiter. Die Grund-Anteile
# (89 / 76 / 73 / 64 %) beziehen sich auf die 2.347 Befragten, die KI bei
# fachlichen Fragen vorziehen; die Nutzungsarten auf 5.666 beruflich
# KI-Nutzende. Weitere Werte: 31 % gesamt, 37 % der unter 30-Jaehrigen, 22 % ab
# 60 Jahren; 53 % schaffen in gleicher Zeit mehr, 31 % trauen sich Aufgaben zu,
# die sie vorher nicht angefasst haetten. Zitat Dr. Anna Wittich
# (Arbeitsmarktforscherin bei Stepstone): "Wir stehen gerade an einer
# Schwelle, an der sich unsere Zusammenarbeit grundlegend veraendert."
#
# EHRLICHKEIT (Frame 5 von Reel A, dazu Einordnung in jeder Caption):
# (1) Es ist eine SELBSTAUSKUNFT. "Die Antwort der KI ist besser" ist ein
# Eindruck der Befragten, kein gemessener Qualitaetsvergleich - niemand hat die
# Antworten gegeneinander geprueft. (2) Befragt wurde ein Panel der
# Stepstone-Plattform, also Menschen mit Jobinteresse - das ist nicht
# bevoelkerungsrepraesentativ. (3) Es geht ausdruecklich um FACHLICHE
# Einzelfragen, nicht darum, Kollegen zu ersetzen. (4) Die Mehrheit, 69 %,
# fragt weiterhin zuerst den Menschen.
#
# Abgrenzung zu den Vortagen: 24.12. IAB / KI-Exposition nach Altersgruppen
# (AENGSTE), 23.12. AKAD / Beschluesse aus Besprechungen (JOB), 22.12.
# (UNERSETZBAR), 21.12. ActivTrak / Fokuszeit und Fensterwechsel (JOB), 20.12.
# New York Fed / Angst der Exponierten gegen ihre Lage (AENGSTE), 19.12. Bain /
# fehlendes Messgeraet (UNERSETZBAR), 18.12. Workday / Nacharbeit (JOB).
# Der Unterschied zum 21.12.: dort war das Thema, WO die KI im Arbeitstag sitzt
# (zweites Fenster, Fokuszeit). Hier ist das Thema, WEN man zuerst fragt - und
# der Workflow betrifft die UEBERGABE an die KI, nicht die Platzierung im Tag.
# Der Unterschied zum 18.12.: dort Nacharbeit an KI-Ergebnissen, hier die
# Vorarbeit davor. Erstmals deutsche Befragungsdaten zur Frage "KI statt
# Kollege" und erstmals ein Prompt-Geruest, das eine Rueckfrage erzwingt.
DATE = "2026-12-25"
PILLAR = "JOB-WORKFLOWS"

NB = "\u00a0"

SRC = ("Stepstone, Hiring Trends Update Herbst 2026 \u00b7 "
       "7.652 Befragte in Deutschland, 24.9.\u201313.10.2026")
SRC2 = ("Stepstone \u00b7 Gr\u00fcnde: 2.347 Befragte, die KI vorziehen \u00b7 "
        "Nutzungsarten: 5.666 beruflich KI-Nutzende")
SRC3 = ("Selbstauskunft, kein Qualit\u00e4tsvergleich \u00b7 Plattform-Panel, nicht "
        "bev\u00f6lkerungsrepr\u00e4sentativ \u00b7 nur fachliche Einzelfragen")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du fragst inzwischen lieber die KI als den Kollegen zwei T\u00fcren weiter.",
                "green_text": "Fast jeder Dritte in Deutschland macht das \u2014 seit diesem Herbst gemessen."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Die KI schl\u00e4gt deinen Kollegen nicht im K\u00f6nnen. Sie schl\u00e4gt ihn in der H\u00fcrde.",
                "body": "Gefragt wurde nicht, wer die bessere Antwort gibt. Gefragt wurde, **wen man zuerst fragt** \u2014 und da gewinnt, was keine Unterbrechung kostet und nicht peinlich ist.",
                "src": SRC,
                "size": 56}),
    ("number", {"kick": "DIE ZAHL",
                "big": "31" + NB + "%",
                "caption": "fragen bei fachlichen Fragen lieber die KI als Kollegen oder Vorgesetzte",
                "body": "7.652 Befragte in Deutschland, Ende September bis Mitte Oktober. Bei den **unter 30-J\u00e4hrigen** sind es **37" + NB + "%,** ab 60 Jahren noch **22" + NB + "%.**",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Der h\u00e4ufigste Grund ist nicht Wissen. Es ist, niemanden st\u00f6ren zu m\u00fcssen.",
                "body": "**89" + NB + "%** wollen sofort eine Antwort, ohne jemanden zu unterbrechen. **76" + NB + "%** stellen Fragen, die sie selbst f\u00fcr dumm halten. **73" + NB + "%** sprechen Heikles an, ohne Folgen zu f\u00fcrchten.",
                "src": SRC2,
                "size": 52}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "\u201eBesser\u201c ist hier ein Eindruck, kein Messwert.",
                "body": "**64" + NB + "%** halten die KI-Antwort f\u00fcr besser als die vom Kollegen \u2014 verglichen hat das niemand. Selbstauskunft, Bewerber-Panel, und es geht um **einzelne Fachfragen**, nicht um Ersatz.",
                "src": SRC3,
                "size": 52}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du fragst die KI wie eine Suchmaschine. Ein guter Kollege w\u00fcrde dich erst zur\u00fcckfragen.",
                "green_text": "Genau diese R\u00fcckfrage fehlt dir \u2014 und sie ist eine Zeile lang."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "69 % benutzen KI zum Abrufen. Fast niemand brieft sie wie einen Kollegen.",
                "body": "Informationssuche **69" + NB + "%,** Texte **57" + NB + "%,** \u00dcbersetzen **45" + NB + "%.** Alles Abruf. Ein guter Kollege kann mehr, weil er **euren Kontext kennt** \u2014 und nachfragt, bevor er antwortet.",
                "src": SRC2,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "64" + NB + "%",
                "caption": "halten die KI-Antwort f\u00fcr besser als die vom Kollegen",
                "body": "Von 2.347 Befragten, die die KI vorziehen. Tats\u00e4chlich besser wird sie erst, wenn sie bekommt, was der Kollege l\u00e4ngst hat: **euren Kontext** und das Recht auf **R\u00fcckfrage.**",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Nicht die Frage sch\u00e4rfen. Die \u00dcbergabe sch\u00e4rfen.",
                "body": "Ein Kollege antwortet gut, weil er drei Dinge kennt: **eure Lage,** die **Grenzen** (Frist, Budget, wer entscheidet) und das, was ihr **schon probiert** habt. Genau das fehlt in deinem Prompt.",
                "src": SRC,
                "size": 54}),
    ("steps",  {"kick": "DIE KOLLEGEN-FRAGE \u2014 4 SCHRITTE",
                "title": "15 Minuten, und die KI antwortet wie der beste Kollege",
                "steps": [
                    "Roh fragen: Schreib die Frage so hin, wie du sie dem Kollegen stellen w\u00fcrdest \u2014 samt dem Teil, der dir peinlich ist.",
                    "Kontext nachreichen: **\u201eKontext: [Branche, Abteilung, Projekt]. Grenzen: [Frist, Budget, wer entscheidet]. Probiert habe ich schon: [\u2026].\u201c**",
                    "R\u00fcckfrage erzwingen: **\u201eStell mir zuerst die zwei Fragen, die ein erfahrener Kollege mir jetzt stellen w\u00fcrde. Antworte erst danach.\u201c**",
                    "Pr\u00fcfpunkt setzen: **\u201eMarkier, was du nicht wissen kannst \u2014 und nenn die eine Stelle, die ich bei einem Menschen gegenpr\u00fcfen muss.\u201c**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am Montag um 9 willst du das nicht erst suchen.",
                "save_title": "Sicher dir das f\u00fcr Montag, 9 Uhr",
                "save_sub": "Schritt 3 ist der, den fast niemand benutzt."}),
]

STORY_1 = ("teaser", {"kick": "FREITAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "31 % fragen im Job lieber die KI als den Kollegen",
                      "body": "7.652 Befragte in Deutschland, Ende September bis Mitte Oktober. Bei den **unter 30-J\u00e4hrigen** sind es **37" + NB + "%.** Der h\u00e4ufigste Grund ist nicht Wissen: **89" + NB + "%** wollen eine Antwort, ohne jemanden zu unterbrechen, **76" + NB + "%** wollen Fragen stellen d\u00fcrfen, die sie selbst f\u00fcr dumm halten. Um 10 Uhr steht die ganze Zahl \u2014 mit dem Teil, den die Schlagzeile wegl\u00e4sst.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wen fragst du zuerst, wenn du fachlich nicht weiterkommst?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["Die KI \u2014 sofort, ohne jemanden zu st\u00f6ren",
                                    "Erst den Kollegen, die KI danach",
                                    "Kommt darauf an, wie dumm die Frage wirkt"],
                        "badge": "31 % fragen zuerst die KI"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Kollegen-Frage",
                  "keyword": "KOLLEGE",
                  "body": "Vier Zeilen, die aus einer Suchanfrage eine \u00dcbergabe machen: Lage, Grenzen, Vorversuche \u2014 plus die Zeile, die der KI zuerst zwei R\u00fcckfragen abverlangt, bevor sie antwortet. Und den Pr\u00fcfpunkt am Ende.",
                  "cta": "SCHREIB MIR KOLLEGE"})

Q = ("Quellen: The Stepstone Group, \u201eHiring Trends Update Herbst 2026\u201c, Pressemitteilung vom "
     "07.12.2026. Befragung vom 24.09. bis 13.10.2026 in Deutschland, 7.652 Kandidatinnen und "
     "Kandidaten sowie 1.227 Recruiter. Die Begr\u00fcndungen (89 / 76 / 73 / 64 %) beziehen sich auf "
     "die 2.347 Befragten, die bei fachlichen Fragen die KI vorziehen, die Nutzungsarten "
     "(69 / 57 / 45 %) auf 5.666 beruflich KI-Nutzende.")

E = ("Einordnung: Das sind Selbstauskünfte, keine Messung. \u201eDie KI antwortet besser\u201c ist der "
     "Eindruck der Befragten \u2014 niemand hat die Antworten von Mensch und Maschine gegeneinander "
     "gepr\u00fcft. Befragt wurde ein Panel der Stepstone-Plattform, also Menschen mit Jobinteresse; "
     "das ist nicht bev\u00f6lkerungsrepr\u00e4sentativ. Und es geht um einzelne Fachfragen, nicht darum, "
     "Kollegen zu ersetzen: 69 Prozent fragen weiterhin zuerst den Menschen.")

TAGS_A = "#kiimjob #zusammenarbeit #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """31 Prozent fragen im Job lieber die KI als den Kollegen.

7.652 Befragte in Deutschland, Ende September bis Mitte Oktober. Bei den unter 30-J\u00e4hrigen sind es 37 Prozent, ab 60 noch 22.

Der h\u00e4ufigste Grund ist nicht, dass die KI mehr wei\u00df. 89 Prozent wollen sofort eine Antwort, ohne jemanden zu unterbrechen. 76 Prozent wollen Fragen stellen d\u00fcrfen, die sie selbst f\u00fcr dumm halten.

Es geht also um die H\u00fcrde, nicht um das Wissen.

Um 10 Uhr steht die ganze Zahl \u2014 mit dem Teil, den die Schlagzeile wegl\u00e4sst.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du fragst inzwischen lieber die KI als den Kollegen zwei T\u00fcren weiter. Fast jeder Dritte in Deutschland macht das.

Stepstone hat 7.652 Menschen gefragt, wen sie bei fachlichen Fragen zuerst ansprechen. 31 Prozent sagen: die KI, nicht Kollegen oder Vorgesetzte. Bei den unter 30-J\u00e4hrigen 37 Prozent, ab 60 Jahren 22.

Interessant ist nicht die Zahl, sondern die Begr\u00fcndung. 89 Prozent nennen die sofortige Antwort, ohne jemanden zu unterbrechen. 76 Prozent nennen Fragen, die sie selbst f\u00fcr dumm halten. 73 Prozent nennen heikle Themen ohne Folgen.

Die KI gewinnt hier nicht im K\u00f6nnen. Sie gewinnt, weil sie keine soziale H\u00fcrde hat \u2014 und weil niemand im Betrieb merkt, was du nicht wusstest.

Und der Teil, den die Schlagzeilen weglassen: 64 Prozent halten die KI-Antwort f\u00fcr besser als die vom Kollegen. Verglichen hat das niemand. Das ist ein Eindruck, kein Messwert.

Um 14 Uhr steht der Workflow dazu: wie du die KI in 15 Minuten so briefst, dass sie wirklich wie der beste Kollege antwortet \u2014 inklusive R\u00fcckfrage.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag um 9, wenn du nach den Feiertagen vor der ersten Frage sitzt, die du eigentlich jemandem stellen m\u00fcsstest.

Du fragst die KI wie eine Suchmaschine. Ein guter Kollege w\u00fcrde dich erst zur\u00fcckfragen \u2014 genau diese R\u00fcckfrage fehlt dir.

Denn so wird KI im Job benutzt: Informationssuche 69 Prozent, Texte schreiben 57, \u00fcbersetzen 45. Alles Abruf. Ein guter Kollege kann mehr, weil er euren Kontext kennt und nachfragt, bevor er antwortet. Beides kannst du nachr\u00fcsten.

Die Kollegen-Frage, vier Schritte:

1. Roh fragen: Schreib die Frage so hin, wie du sie dem Kollegen stellen w\u00fcrdest. Samt dem Teil, der dir peinlich ist. Noch ohne Formulierungsarbeit.

2. Kontext nachreichen: \u201eKontext: [Branche, Abteilung, Projekt, worum es konkret geht]. Grenzen: [Frist, Budget, wer entscheidet]. Probiert habe ich schon: [\u2026]. Antworte auf dieser Grundlage.\u201c

3. R\u00fcckfrage erzwingen: \u201eStell mir zuerst die zwei Fragen, die ein erfahrener Kollege mir jetzt stellen w\u00fcrde. Antworte erst danach.\u201c

4. Pr\u00fcfpunkt setzen: \u201eMarkier, was du nicht wissen kannst \u2014 und nenn mir die eine Stelle, die ich bei einem Menschen gegenpr\u00fcfen muss.\u201c

Schritt 3 ist der, den fast niemand benutzt. Er dreht die Reihenfolge um: erst verstehen, dann antworten. Genau dadurch unterscheidet sich ein Kollege von einer Suchmaschine.

Und Schritt 4 ist der, der dich sch\u00fctzt. 64 Prozent halten die KI-Antwort f\u00fcr besser als die vom Kollegen \u2014 gepr\u00fcft hat das niemand. Wer die unsichere Stelle selbst benennen kann, steht im Meeting anders da als jemand, der eine Antwort vorliest.

""" + Q + """

""" + TAGS_B

CAP_4 = """Wen fragst du zuerst, wenn du fachlich nicht weiterkommst?

1 \u2014 Die KI, sofort und ohne jemanden zu st\u00f6ren
2 \u2014 Erst den Kollegen, die KI danach
3 \u2014 Kommt darauf an, wie dumm die Frage wirkt

Tippe die Zahl in die DM. Heute um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: 31 Prozent der 7.652 Befragten in Deutschland fragen bei fachlichen Fragen zuerst die KI, bei den unter 30-J\u00e4hrigen 37 Prozent. Der meistgenannte Grund ist nicht Wissen, sondern dass niemand unterbrochen wird \u2014 89 Prozent.

Wer bei 3 steht, hat \u00fcbrigens den ehrlichsten Grund von allen: 76 Prozent der KI-Fragenden sagen, sie stellen dort Fragen, die sie selbst f\u00fcr dumm halten.

""" + TAGS_S

CAP_5 = """Schreib mir KOLLEGE und du bekommst die Vorlage in die DM.

Vier Zeilen, die aus einer Suchanfrage eine \u00dcbergabe machen: Lage, Grenzen, Vorversuche. Dazu die Zeile, die der KI zuerst zwei R\u00fcckfragen abverlangt, bevor sie \u00fcberhaupt antwortet \u2014 und der Pr\u00fcfpunkt am Ende, der dir zeigt, was du bei einem Menschen gegenlesen musst.

Der Gedanke dahinter: 31 Prozent fragen im Job inzwischen lieber die KI als Kollegen oder Vorgesetzte, 89 Prozent von ihnen, weil sie dabei niemanden unterbrechen. Benutzt wird die KI aber fast nur zum Abrufen \u2014 Informationssuche 69 Prozent.

Abrufen kann jeder. Briefen nicht.

Am Montag um 9 hast du 15 Minuten daf\u00fcr. Bis dahin hast du die vier Zeilen.

Schreib KOLLEGE.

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

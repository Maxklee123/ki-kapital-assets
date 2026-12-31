# -*- coding: utf-8 -*-
# Inhalt 31.12.2026 (Donnerstag, Silvester) - Saeule: AENGSTE ENTKRAEFTEN
# Kernbefund: Die Angst "alle anderen koennen das laengst, ich bin zu spaet"
# ist mit reprae­sentativen Daten fuer Deutschland messbar falsch. Im SOEP-2025-
# Modul zu KI geben 46,9 % der Erwerbstaetigen an, in den zurueckliegenden
# zwoelf Monaten UEBERHAUPT KEINE Erfahrung mit KI im Job gemacht zu haben,
# weitere 20,1 % nur "wenig" - zusammen zwei Drittel. Der counterintuitive und
# fuer den 31.12. passende Teil: 52,5 % wollen auch KUENFTIG wenig bis gar
# nicht nutzen. Der Vorsprung wird also nicht knapp, er bleibt das ganze Jahr
# 2027 ueber frei. Daraus der Workflow "Die Bestandsaufnahme" fuer den ersten
# Arbeitstag.
#
# Quelle geprueft an der Primaerquelle (PDF des Wochenberichts, nicht nur
# Pressemitteilung): Rebecca Scheffauer, Sabine Zinn, "KI-Nutzung am
# Arbeitsplatz noch eher gering - Niedriggebildete und Frauen zeigen wenig
# Interesse an zukuenftiger Nutzung", DIW Wochenbericht Nr. 45/2026,
# 93. Jahrgang, erschienen 04.11.2026, DOI 10.18723/diw_wb:2026-45-1.
# Datengrundlage: Sozio-oekonomisches Panel (SOEP), KI-Modul der Erhebung
# 2025, 3.439 Erwerbstaetige. Entnommene Werte: keine Erfahrung in den
# letzten 12 Monaten 46,9 %; wenig 20,1 %; kuenftig wenig bis gar nicht
# 52,5 %; Nutzung "viel/sehr viel" nach Alter 18-29 = 18,4 %, 30-39 = 23,3 %,
# 50-59 = 6,7 %, 60+ = 3,6 %; in hoch digitalisierten Berufen 19,6 %
# "viel/sehr viel" und 27,1 % mit Absicht zu intensiver kuenftiger Nutzung;
# Grundhaltung 29,7 % negativ / 38,6 % neutral / 31,8 % positiv.
#
# EHRLICHKEIT (Frame 5 von Reel A, dazu Einordnung in jeder laengeren Caption):
# (1) Die Daten stammen aus der Erhebung 2025 - rund ein Jahr vor der
# Veroeffentlichung. Die Nutzung duerfte seither gestiegen sein; die Zahl
# beschreibt also den Stand 2025, nicht den Stand heute.
# (2) Selbstauskunft: "viel" und "sehr viel" sind subjektive Kategorien, es
# wurde nichts gemessen oder protokolliert.
# (3) Die 52,5 % sind eine ABSICHT, kein Verhalten - Vorsaetze aendern sich,
# in beide Richtungen.
# (4) Bundesweiter Querschnitt ueber alle Erwerbstaetigen, auch Landwirtschaft
# und Handwerk. Im eigenen, hoch digitalisierten Buero liegt der Anteil
# hoeher (19,6 %) - "fast niemand" gilt fuer Deutschland, nicht fuer jedes Team.
#
# QUELLEN-ABGRENZUNG: DIW Berlin und das SOEP kommen hier erstmals vor.
# Zuletzt verwendet und hier nicht wiederholt: Harris Poll/Workday (30.12.),
# IW Koeln (29.12.), Dillon u.a./Microsoft, arXiv (28.12.), Shen/Tamkin,
# arXiv (27.12.), The Leadership Quarterly (26.12.), Stepstone (25.12.),
# IAB (24.12.), AKAD/Buero-Kaizen (23.12.), PwC/HiBob/Randstad (22.12.),
# ActivTrak (21.12.), New York Fed (20.12.), Bain (19.12.).
# AUSDRUECKLICH GEPRUEFT UND VERWORFEN: ifo/Stepstone, "KI am Arbeitsplatz und
# Huerden beim Berufseinstieg" (ifo Schnelldienst digital 25/2026, 26.12.2026,
# 29 % ohne Berufseinsteiger, nur 4 % wegen KI). Inhaltlich ideal, aber es ist
# DIESELBE Befragungswelle 24.09.-13.10.2026 mit denselben 1.227 Recruitern
# und 7.652 Befragten, die am 25.12. bereits als Stepstone "Hiring Trends
# Update Herbst 2026" gelaufen ist - also kein neuer Datensatz.
#
# WINKEL-ABGRENZUNG: Erstmals geht es um die Angst, ZU SPAET zu sein, statt um
# eine Bedrohung von aussen. Getrennt vom 27.12. (eigener Kompetenzverlust),
# vom 26.12. (Urteil des Vorgesetzten), vom 24.12. (Beschaeftigung nach Alter)
# und vom 20.12. (Arbeitsmarkt). Neu ist die Stellgroesse: nicht schneller
# werden, sondern ueberhaupt anfangen - und zwar an einer Aufgabe, nicht an
# einem Werkzeug. Der Jahreswechsel wird als Anlass genutzt, nicht als Thema.
DATE = "2026-12-31"
PILLAR = "AENGSTE ENTKRAEFTEN"

NB = "\u00a0"

SRC = ("DIW Wochenbericht 45/2026 (04.11.2026) \u00b7 SOEP, KI-Modul 2025 \u00b7 "
       "3.439" + NB + "Erwerbst\u00e4tige, Deutschland")
SRC2 = ("DIW Wochenbericht 45/2026 \u00b7 SOEP 2025 \u00b7 Absicht zur k\u00fcnftigen "
        "Nutzung, 3.439" + NB + "Erwerbst\u00e4tige")
SRC3 = ("Erhebung 2025, rund ein Jahr vor Ver\u00f6ffentlichung \u00b7 Selbstauskunft \u00b7 "
        "bundesweiter Querschnitt, auch Handwerk und Landwirtschaft")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du gehst ins neue Jahr mit dem Gef\u00fchl, dass alle anderen das l\u00e4ngst k\u00f6nnen und du zu sp\u00e4t dran bist.",
                "green_text": "Das ist f\u00fcr Deutschland gemessen worden. Es stimmt nicht."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Was du f\u00fcr R\u00fcckstand h\u00e4ltst, ist der Normalzustand.",
                "body": "Das Sozio-oekonomische Panel hat **3.439 Erwerbst\u00e4tige** gefragt, wie viel Erfahrung sie im Job mit KI haben. Nicht, was sie davon halten \u2014 wie oft sie sie **tats\u00e4chlich** benutzt haben.",
                "src": SRC,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "46,9" + NB + "%",
                "caption": "hatten im ganzen Jahr gar keine Ber\u00fchrung",
                "body": "Weitere **20,1" + NB + "%** nur wenig. Zwei von drei Erwerbst\u00e4tigen in Deutschland haben KI im Job also **kaum oder nie** angefasst.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Das Feld bleibt leer \u2014 freiwillig.",
                "body": "**52,5" + NB + "%** wollen auch **k\u00fcnftig** wenig bis gar nichts damit machen. Der Vorsprung wird 2027 also nicht knapp. Deine Altersgruppe liegt dabei vorn \u2014 und selbst da nutzen ihn **drei von vier nicht.**",
                "src": SRC2,
                "size": 52}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "\u201eFast niemand\u201c gilt f\u00fcr Deutschland, nicht f\u00fcr dein Team.",
                "body": "Die Daten sind von **2025,** die Nutzung d\u00fcrfte gestiegen sein. Es ist **Selbstauskunft.** Und in hoch digitalisierten B\u00fcros sind es **19,6" + NB + "%** statt 12. Der Abstand zu deinem Kollegen kann also klein sein \u2014 der zum Durchschnitt ist es nicht.",
                "src": SRC3,
                "size": 50}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "\u201e2027 besch\u00e4ftige ich mich endlich mal mit KI.\u201c Letztes Jahr stand derselbe Satz auf deiner Liste.",
                "green_text": "Er scheitert, weil er bei einem Werkzeug anf\u00e4ngt statt bei einer Aufgabe."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Vors\u00e4tze scheitern nicht am Willen, sondern am ersten Schritt.",
                "body": "\u201eMich mit KI besch\u00e4ftigen\u201c hat kein Ende und kein Ergebnis. Am 2. Januar sitzt du vor einem leeren Feld und wei\u00dft nicht, **womit** du anfangen sollst \u2014 also machst du erst mal die Mails.",
                "src": SRC2,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "52,5" + NB + "%",
                "caption": "wollen auch k\u00fcnftig wenig bis gar nichts",
                "body": "Du konkurrierst nicht mit einem Heer von Profis. Du konkurrierst mit **einer H\u00e4lfte, die schon abgesagt hat** \u2014 und das f\u00fcr das ganze kommende Jahr.",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Nicht das Werkzeug suchen. Die Wiederholung suchen.",
                "body": "Brauchbar ist nur ein Einstieg, der **jede Woche wiederkommt** \u2014 derselbe Bericht, dieselbe Zusammenfassung, dieselbe Mailsorte. Einmal 15 Minuten, danach jedes Mal gespart. Alles andere ist ein Vorsatz.",
                "src": SRC2,
                "size": 52}),
    ("steps",  {"kick": "DIE BESTANDSAUFNAHME \u2014 4 SCHRITTE",
                "title": "15 Minuten am ersten Arbeitstag \u2014 danach hast du einen Einstieg statt eines Vorsatzes",
                "steps": [
                    "Roh auflisten: **\u201eHier sind alle Aufgaben, die in meiner Woche wiederkehren: [Liste, ungeordnet]. Stell mir R\u00fcckfragen, wenn eine unklar ist.\u201c**",
                    "Sortieren lassen: **\u201eOrdne sie nach: oft + immer gleicher Ablauf + Text als Ergebnis. Nenn mir die drei obersten und begr\u00fcnde jede in einem Satz.\u201c**",
                    "Eine ausw\u00e4hlen: **\u201eNimm Aufgabe 1. Schreib mir den Auftrag, den ich dir das n\u00e4chste Mal daf\u00fcr geben muss \u2014 mit Zielformat, Tonfall und dem, was du von mir brauchst.\u201c**",
                    "Termin setzen: **\u201eNenn die eine Stelle, an der dein Ergebnis regelm\u00e4\u00dfig falsch sein wird und ich gegenlesen muss.\u201c** Dann: einmal pro Woche anwenden, vier Wochen lang.",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am 2. Januar um 9 sitzt du vor dem leeren Feld.",
                "save_title": "Sicher dir das f\u00fcr den 2. Januar, 9 Uhr",
                "save_sub": "Vier Zeilen, die aus dem Vorsatz eine Aufgabe machen."}),
]

STORY_1 = ("teaser", {"kick": "DONNERSTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "46,9 % hatten das ganze Jahr keine Ber\u00fchrung mit KI",
                      "body": "Nicht \u201ewenig\u201c \u2014 **gar keine.** Gefragt wurden **3.439 Erwerbst\u00e4tige** in Deutschland, und zwar nach der tats\u00e4chlichen Nutzung im Job. Weitere **20,1" + NB + "%** nur wenig. Um 10 Uhr steht die ganze Zahl, um 14 Uhr die 15 Minuten, mit denen du den 2. Januar anders beginnst.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wie oft hast du 2026 im Job KI benutzt?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage f\u00fcr den 2. Januar.",
                        "options": ["Gar nicht",
                                    "Ein paarmal ausprobiert",
                                    "Jede Woche, fest eingebaut"],
                        "badge": "Bundesweit: 46,9 % gar nicht \u00b7 20,1 % wenig"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Bestandsaufnahme",
                  "keyword": "AUFTAKT",
                  "body": "Vier Zeilen f\u00fcr den ersten Arbeitstag: alle wiederkehrenden Aufgaben roh auflisten, nach Wiederholung sortieren lassen, eine ausw\u00e4hlen und den fertigen Auftrag dazu bekommen \u2014 plus die Stelle, an der du gegenlesen musst.",
                  "cta": "SCHREIB MIR AUFTAKT"})

Q = ("Quelle: Rebecca Scheffauer, Sabine Zinn, \u201eKI-Nutzung am Arbeitsplatz noch eher gering\u201c, "
     "DIW Wochenbericht Nr. 45/2026, erschienen am 04.11.2026. Datengrundlage: Sozio-oekonomisches "
     "Panel (SOEP), KI-Modul der Erhebung 2025, 3.439 Erwerbst\u00e4tige in Deutschland. "
     "Werte: 46,9 % keine Erfahrung in den letzten zw\u00f6lf Monaten, 20,1 % wenig, "
     "52,5 % mit der Absicht, auch k\u00fcnftig wenig bis gar nicht zu nutzen.")

E = ("Einordnung: Die Daten stammen aus der Erhebung 2025, also rund ein Jahr vor der "
     "Ver\u00f6ffentlichung \u2014 die Nutzung d\u00fcrfte seither gestiegen sein. Es handelt sich um "
     "Selbstauskunft, \u201eviel\u201c und \u201esehr viel\u201c sind subjektive Kategorien. Die 52,5 Prozent sind "
     "eine Absicht, kein Verhalten. Und es ist ein bundesweiter Querschnitt \u00fcber alle "
     "Erwerbst\u00e4tigen: In hoch digitalisierten B\u00fcroberufen liegt die intensive Nutzung bei "
     "19,6 Prozent statt bei rund 12 \u2014 \u201efast niemand\u201c gilt f\u00fcr Deutschland, nicht f\u00fcr jedes Team.")

TAGS_A = "#kiimjob #karriere #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """46,9 Prozent hatten im ganzen Jahr keine Ber\u00fchrung mit KI im Job. Nicht wenig \u2014 gar keine.

Gefragt wurden 3.439 Erwerbst\u00e4tige in Deutschland, und zwar nicht nach ihrer Meinung, sondern nach der tats\u00e4chlichen Nutzung.

Weitere 20,1 Prozent geben an, sie wenig genutzt zu haben. Zusammen sind das zwei von drei.

Wenn du mit dem Gef\u00fchl ins neue Jahr gehst, zu sp\u00e4t dran zu sein: Du bist die Mehrheit.

Um 10 Uhr steht die ganze Zahl. Um 14 Uhr die 15 Minuten, mit denen du den 2. Januar anders beginnst.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du gehst ins neue Jahr mit dem Gef\u00fchl, dass alle anderen das l\u00e4ngst k\u00f6nnen. F\u00fcr Deutschland ist das gemessen worden.

Das Sozio-oekonomische Panel hat 3.439 Erwerbst\u00e4tige gefragt, wie viel Erfahrung sie im Job mit KI haben. Nicht, was sie davon halten \u2014 wie oft sie sie benutzt haben.

46,9 Prozent: im ganzen Jahr gar keine Ber\u00fchrung. Weitere 20,1 Prozent: wenig. Zwei von drei haben KI im Job also kaum oder nie angefasst.

Der Teil, der \u00fcberrascht: 52,5 Prozent wollen auch k\u00fcnftig wenig bis gar nichts damit machen. Das Feld bleibt leer, und zwar freiwillig. Selbst in der Altersgruppe mit dem h\u00f6chsten Wert nutzen es drei von vier nicht.

Was das hei\u00dft: Der Vorsprung wird 2027 nicht knapp. Du musst niemanden einholen. Du musst anfangen.

Was das nicht hei\u00dft: dass in deinem B\u00fcro niemand es benutzt. In hoch digitalisierten Berufen ist die intensive Nutzung deutlich h\u00f6her. Der Abstand zum Durchschnitt ist gro\u00df \u2014 der zu deinem Kollegen kann klein sein.

Um 14 Uhr kommen die 15 Minuten, mit denen du am 2. Januar startest \u2014 an einer Aufgabe, nicht an einem Werkzeug.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am 2. Januar um 9 Uhr, bevor du die erste Mail aufmachst \u2014 dann brauchst du genau diese vier Zeilen.

\u201e2027 besch\u00e4ftige ich mich endlich mal mit KI.\u201c Letztes Jahr stand derselbe Satz auf deiner Liste. Er scheitert nicht am Willen, sondern daran, dass er bei einem Werkzeug anf\u00e4ngt statt bei einer Aufgabe: \u201eMich besch\u00e4ftigen\u201c hat kein Ende und kein Ergebnis.

Dabei ist der Druck geringer, als du denkst: 52,5 Prozent der Erwerbst\u00e4tigen wollen auch k\u00fcnftig wenig bis gar nichts damit machen. Du konkurrierst mit einer H\u00e4lfte, die f\u00fcr das ganze Jahr schon abgesagt hat.

Brauchbar ist nur ein Einstieg, der jede Woche wiederkommt. Einmal 15 Minuten, danach jedes Mal gespart.

Die Bestandsaufnahme, vier Schritte:

1. Roh auflisten: \u201eHier sind alle Aufgaben, die in meiner Woche wiederkehren: [Liste, ungeordnet]. Stell mir R\u00fcckfragen, wenn eine unklar ist.\u201c

2. Sortieren lassen: \u201eOrdne sie nach: oft + immer gleicher Ablauf + Text als Ergebnis. Nenn mir die drei obersten und begr\u00fcnde jede in einem Satz.\u201c

3. Eine ausw\u00e4hlen: \u201eNimm Aufgabe 1. Schreib mir den Auftrag, den ich dir das n\u00e4chste Mal daf\u00fcr geben muss \u2014 mit Zielformat, Tonfall und dem, was du von mir brauchst.\u201c

4. Termin setzen: \u201eNenn die eine Stelle, an der dein Ergebnis regelm\u00e4\u00dfig falsch sein wird und ich gegenlesen muss.\u201c Dann: einmal pro Woche anwenden, vier Wochen lang.

Schritt 2 ist der wichtige. Ohne ihn w\u00e4hlst du die Aufgabe, die dich gerade nervt \u2014 nicht die, die sich wiederholt.

""" + Q + """

""" + TAGS_B

CAP_4 = """Wie oft hast du 2026 im Job KI benutzt?

1 \u2014 Gar nicht
2 \u2014 Ein paarmal ausprobiert
3 \u2014 Jede Woche, fest eingebaut

Tippe die Zahl in die DM. Heute um 20 Uhr schicke ich dir die Vorlage f\u00fcr den 2. Januar.

Hintergrund: Bundesweit geben 46,9 Prozent der Erwerbst\u00e4tigen an, im zur\u00fcckliegenden Jahr gar keine Ber\u00fchrung mit KI im Job gehabt zu haben, weitere 20,1 Prozent nur wenig.

Wer bei 1 oder 2 steht, ist also nicht abgeh\u00e4ngt. Er steht da, wo zwei Drittel stehen \u2014 und ein Drittel davon will auch dort bleiben.

""" + TAGS_S

CAP_5 = """Schreib mir AUFTAKT und du bekommst die Vorlage in die DM.

Vier Zeilen f\u00fcr den ersten Arbeitstag: alle wiederkehrenden Aufgaben roh auflisten. Nach Wiederholung sortieren lassen, nicht nach \u00c4rger. Eine ausw\u00e4hlen und den fertigen Auftrag dazu bekommen. Und die eine Stelle benennen, an der du gegenlesen musst.

Der Gedanke dahinter: 46,9 Prozent der Erwerbst\u00e4tigen hatten im zur\u00fcckliegenden Jahr gar keine Ber\u00fchrung mit KI im Job, 52,5 Prozent wollen auch k\u00fcnftig wenig bis gar nichts damit machen.

Du musst also niemanden einholen. Du brauchst eine Aufgabe, die sich jede Woche wiederholt, und 15 Minuten.

Am 2. Januar um 9 Uhr hast du beides. Bis dahin hast du die vier Zeilen.

Schreib AUFTAKT.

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

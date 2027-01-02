# -*- coding: utf-8 -*-
# Inhalt 02.01.2027 (Samstag) - Saeule: UNERSETZBAR-FRAMING
# Kernbefund: Arbeitgeber bewerten "KI-Werkzeuge effektiv nutzen" als
# LETZTE von acht Faehigkeiten (30 % "sehr wichtig"). Ganz oben stehen
# Kommunikation (83 %), sachlicher Austausch (69 %), kritisches Denken
# (68 %) und Anpassungsfaehigkeit (65 %). Kritisches Denken ist zugleich
# das, was am schwersten zu besetzen ist: 48 % sagen schwer oder sehr
# schwer. Daraus das Unersetzbar-Framing: Das Bedienen wird vorausgesetzt
# und traegt deshalb nicht mehr; getragen wird, wer fuer das Ergebnis
# geradestehen kann. Workflow "Die Gegenrede-Karte": die KI gegen ihr
# eigenes Ergebnis antreten lassen, bevor es die Besprechung tut.
#
# Quelle (Primaerquelle im Wortlaut geprueft, news.gallup.com):
# Gallup / Lumina Foundation, "AI Is Changing Hiring, but Human Skills
# Still Valued Most", veroeffentlicht 02.12.2026; Bericht "College
# Degrees, Human Skills and Hiring in the Age of AI". 2.500 US-
# Personalentscheider, Weberhebung 05.-18.08.2026, Opt-in-Panel
# (TestSet), ohne Quoten, UNGEWICHTET, KEINE Fehlermarge ausgewiesen;
# Straightliner, Zeitausreisser und Bot-Verdachtsfaelle entfernt.
# Entnommene Werte - Anteil "sehr wichtig" bei einer Einstiegsbesetzung:
# Kommunikation 83 %, sachlicher Austausch 69 %, kritisches Denken 68 %,
# Anpassungsfaehigkeit 65 %, Fach-/Jobwissen 54 %, Zusammenarbeit 53 %,
# Datenkompetenz 41 %, KI-Werkzeuge nutzen 30 %. Kritisches Denken
# schwer/sehr schwer zu besetzen: 48 % (40 + 8). 68 % sagen, KI habe die
# gesuchten Faehigkeiten veraendert (26 "viel" + 42 "etwas").
#
# WINKEL-ABGRENZUNG: heute NICHT das Briefen der KI (01.01., Supercut -
# dort liefert der Mensch vorher nach, hier verteidigt er hinterher),
# nicht Stellenanzeigen/Gehalt (22.12., PwC), nicht das Verheimlichen der
# KI-Nutzung (26.12.), nicht Skill-Erosion (27.12., Shen/Tamkin), nicht
# Erfahrungsstand in Deutschland (31.12., DIW/SOEP).

DATE = "2027-01-02"
PILLAR = "UNERSETZBAR-FRAMING"

NB = "\u00a0"

SRC = ("Gallup / Lumina Foundation, 02.12.2026 \u00b7 "
       "2.500" + NB + "US-Personalentscheider, Erhebung 05.\u201318.08.2026")
SRC2 = ("Gallup, 02.12.2026 \u00b7 Anteil \u201esehr wichtig\u201c bei einer "
        "Einstiegsbesetzung, acht F\u00e4higkeiten")
SRC3 = ("Opt-in-Panel, ungewichtet, ohne Fehlermarge \u00b7 nur USA \u00b7 "
        "Einstiegsstellen, nicht Mitte der Laufbahn")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du lernst KI, damit dich niemand ersetzen kann.",
                "green_text": "Arbeitgeber setzen genau das auf Platz acht von acht."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Das Werkzeug ist nicht der Vorsprung. Es ist die Voraussetzung.",
                "body": "Gallup hat **2.500" + NB + "Personalentscheider** acht F\u00e4higkeiten bewerten lassen \u2014 welche davon bei einer Neueinstellung **sehr wichtig** sind.",
                "src": SRC,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "30" + NB + "%",
                "caption": "halten KI-Werkzeuge f\u00fcr sehr wichtig",
                "body": "Das ist **Platz 8 von 8.** Ganz oben: Kommunikation **83" + NB + "%,** sachlicher Austausch **69" + NB + "%,** kritisches Denken **68" + NB + "%.**",
                "src": SRC2}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Die gesuchteste F\u00e4higkeit ist zugleich die seltenste.",
                "body": "**48" + NB + "%** sagen, kritisches Denken sei **schwer bis sehr schwer** zu besetzen. Wer ein KI-Ergebnis vorlegt und dabei sagen kann, worauf es beruht und wo es d\u00fcnn wird, liefert genau das \u2014 sichtbar, in jeder Besprechung.",
                "src": SRC,
                "size": 50}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "US-Daten, Einstiegsstellen, selbst gew\u00e4hltes Panel.",
                "body": "Nicht Deutschland, nicht die Mitte der Laufbahn. **Ungewichtet,** ohne Fehlermarge. Und es ist, was Arbeitgeber **sagen** \u2014 nicht, wen sie am Ende bef\u00f6rdern. Die Rangfolge ist \u00fcbertragbar, die Prozentwerte sind es nicht.",
                "src": SRC3,
                "size": 48}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du legst ein KI-Ergebnis vor \u2014 und kippst bei der ersten R\u00fcckfrage.",
                "green_text": "Nicht weil es falsch war. Weil du nicht sagen konntest, worauf es beruht."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Die KI liefert das Ergebnis. Die Begr\u00fcndung liefert sie nicht mit.",
                "body": "Du liest es, es klingt gut, du schickst es ab. In der Besprechung kommt die eine Frage, die du **nicht vorbereitet** hast \u2014 und das Ergebnis ist nichts mehr wert.",
                "src": SRC,
                "size": 52}),
    ("number", {"kick": "DIE ZAHL",
                "big": "48" + NB + "%",
                "caption": "finden kritisches Denken schwer",
                "body": "W\u00e4hrend \u201eKI-Werkzeuge nutzen\u201c auf **Platz 8 von 8** steht (**30" + NB + "%**). Bedienen ist kein Vorsprung mehr. **Begr\u00fcnden** ist einer.",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Lass die KI gegen ihr eigenes Ergebnis antreten.",
                "body": "Nicht pr\u00fcfen, ob es sch\u00f6n klingt \u2014 das tut es immer. Die **Einw\u00e4nde,** die in der Besprechung kommen, holst du dir vorher ins Chatfenster und beantwortest sie dort.",
                "src": SRC2,
                "size": 52}),
    ("steps",  {"kick": "DIE GEGENREDE-KARTE \u2014 4 PROMPTS",
                "title": "Einmal 15 Minuten \u2014 danach h\u00e4lt das Ergebnis",
                "steps": [
                    "Annahmen offenlegen: **\u201eAuf welchen drei Annahmen steht dieses Ergebnis? Benenne sie einzeln.\u201c**",
                    "Gegenrede erzwingen: **\u201eArgumentiere jetzt gegen dein eigenes Ergebnis. Die drei st\u00e4rksten Einw\u00e4nde, die in meiner Besprechung kommen.\u201c**",
                    "Pr\u00fcfliste bauen: **\u201eWelche dieser Einw\u00e4nde kann ich mit Daten entkr\u00e4ften, welche nicht? Sag mir, was ich vorher nachsehen muss.\u201c**",
                    "\u00dcbergabe: **\u201eFasse es in f\u00fcnf S\u00e4tzen, die ich selbst sage: Ergebnis, Annahme, st\u00e4rkster Einwand, meine Antwort, offene Frage.\u201c**",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am Montag um 9 schickst du es sonst wieder ungepr\u00fcft ab.",
                "save_title": "Sicher dir das f\u00fcr Montag, 4. Januar, 9 Uhr",
                "save_sub": "Vier Prompts, nach denen du jede R\u00fcckfrage schon kennst."}),
]

STORY_1 = ("teaser", {"kick": "SAMSTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "30 % halten KI-K\u00f6nnen f\u00fcr sehr wichtig",
                      "body": "Acht F\u00e4higkeiten standen zur Wahl \u2014 **diese landete auf Platz acht.** Befragt wurden **2.500" + NB + "Personalentscheider.** Bevor du die M\u00fche aufgibst: Was auf **Platz eins** steht, ist die eigentlich gute Nachricht \u2014 und etwas, das du heute schon kannst. Um 10 Uhr steht die ganze Reihenfolge, um 14 Uhr die vier Prompts dazu.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Was machst du mit einem KI-Ergebnis, bevor du es weitergibst?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["Lesen und abschicken",
                                    "\u00dcberfliegen und korrigieren",
                                    "Gegenrede erzwingen, dann abschicken"],
                        "badge": "48 % finden kritisches Denken schwer"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Gegenrede-Karte",
                  "keyword": "GEGENREDE",
                  "body": "Vier Prompts f\u00fcr jedes KI-Ergebnis, das du weitergibst: die Annahmen offenlegen, die st\u00e4rksten Einw\u00e4nde erzwingen, pr\u00fcfen was sich mit Daten entkr\u00e4ften l\u00e4sst \u2014 und am Ende f\u00fcnf S\u00e4tze, die du selbst sagst.",
                  "cta": "SCHREIB MIR GEGENREDE"})

Q = ("Quelle: Gallup / Lumina Foundation, \u201eAI Is Changing Hiring, but Human Skills Still "
     "Valued Most\u201c, ver\u00f6ffentlicht am 02.12.2026. Befragt wurden 2.500 US-Personal"
     "entscheider per Web vom 05. bis 18.08.2026; Opt-in-Panel, ohne Quoten, ungewichtet, "
     "keine Fehlermarge ausgewiesen. Anteil \u201esehr wichtig\u201c bei einer Einstiegsbesetzung: "
     "Kommunikation 83 %, sachlicher Austausch 69 %, kritisches Denken 68 %, "
     "Anpassungsf\u00e4higkeit 65 %, Fachwissen 54 %, Zusammenarbeit 53 %, Datenkompetenz 41 %, "
     "KI-Werkzeuge nutzen 30 %. 48 % finden kritisches Denken schwer oder sehr schwer zu "
     "besetzen.")

E = ("Einordnung: US-Daten, nicht Deutschland \u2014 und gefragt wurde nach Einstiegsstellen, "
     "nicht nach der Mitte der Laufbahn. Das Panel ist selbst gew\u00e4hlt und ungewichtet, eine "
     "Fehlermarge weist Gallup ausdr\u00fccklich nicht aus. Es ist au\u00dferdem eine Auskunft "
     "dar\u00fcber, was Arbeitgeber sagen \u2014 nicht dar\u00fcber, wen sie am Ende bef\u00f6rdern. Die "
     "Rangfolge ist \u00fcbertragbar, die Prozentwerte sind es nicht.")

Q_KURZ = ("Quelle: Gallup / Lumina Foundation, \u201eAI Is Changing Hiring, but Human Skills "
          "Still Valued Most\u201c, 02.12.2026. 2.500 US-Personalentscheider, Erhebung 05. bis "
          "18.08.2026, Opt-in-Panel, ungewichtet, ohne Fehlermarge. US-Daten und "
          "Einstiegsstellen \u2014 die Rangfolge ist \u00fcbertragbar, die Prozentwerte nicht.")

TAGS_A = "#kiimjob #jobsicherheit #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """30 Prozent der Arbeitgeber halten \u201eKI-Werkzeuge nutzen\u201c f\u00fcr sehr wichtig bei einer Neueinstellung. Acht F\u00e4higkeiten standen zur Wahl.

Diese landete auf Platz acht.

Bevor du daraus schlie\u00dft, dass du dir die M\u00fche sparen kannst: Was auf Platz eins steht, ist die eigentlich gute Nachricht. Es hat mit Technik nichts zu tun \u2014 und es ist etwas, das du heute schon kannst.

Um 10 Uhr steht die ganze Reihenfolge. Um 14 Uhr die vier Prompts, mit denen du sie f\u00fcr dich nutzt.

""" + Q_KURZ + """

""" + TAGS_S

CAP_2 = """Du lernst KI, damit dich niemand ersetzen kann. Arbeitgeber setzen genau das auf den letzten Platz.

Gallup hat im Auftrag der Lumina Foundation 2.500 Personalentscheider acht F\u00e4higkeiten bewerten lassen. Gefragt war, welche davon bei einer Neueinstellung sehr wichtig sind.

Ergebnis: \u201eKI-Werkzeuge effektiv nutzen\u201c kam mit 30 Prozent auf Platz acht von acht. Ganz oben stehen Kommunikation (83 %), sachlicher Austausch (69 %), kritisches Denken (68 %) und Anpassungsf\u00e4higkeit (65 %).

Das klingt zuerst wie eine Absage an alles, was du dir gerade beibringst. Ist es aber nicht. Es hei\u00dft: Das Bedienen wird inzwischen vorausgesetzt \u2014 und deshalb tr\u00e4gt es dich nicht mehr. Getragen wirst du von dem, was du um das Ergebnis herum tust.

Und das ist knapp: 48 Prozent sagen, kritisches Denken sei schwer bis sehr schwer zu besetzen. Es ist die gesuchteste und zugleich seltenste F\u00e4higkeit der ganzen Liste.

Wer ein KI-Ergebnis vorlegen und dabei sagen kann, worauf es beruht und wo es d\u00fcnn wird, liefert genau das \u2014 sichtbar, in jeder Besprechung.

""" + Q + """

""" + E + """

Folgen f\u00fcr einen Workflow pro Tag.

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag, 4. Januar um 9 Uhr, bevor du die erste Vorlage des Jahres abschickst \u2014 dann brauchst du genau diese vier Prompts.

Du legst ein KI-Ergebnis vor und kippst bei der ersten R\u00fcckfrage. Nicht, weil es falsch war. Weil du nicht sagen konntest, worauf es beruht.

Arbeitgeber bewerten \u201eKI-Werkzeuge nutzen\u201c auf Platz acht von acht (30 %). Kritisches Denken steht auf Platz drei (68 %) \u2014 und 48 Prozent sagen, es sei schwer bis sehr schwer zu besetzen. Bedienen ist kein Vorsprung mehr. Begr\u00fcnden ist einer.

Die Gegenrede-Karte, vier Prompts:

1. Annahmen offenlegen: \u201eAuf welchen drei Annahmen steht dieses Ergebnis? Benenne sie einzeln.\u201c

2. Gegenrede erzwingen: \u201eArgumentiere jetzt gegen dein eigenes Ergebnis. Die drei st\u00e4rksten Einw\u00e4nde, die in meiner Besprechung kommen.\u201c

3. Pr\u00fcfliste bauen: \u201eWelche dieser Einw\u00e4nde kann ich mit Daten entkr\u00e4ften, welche nicht? Sag mir, was ich vorher nachsehen muss.\u201c

4. \u00dcbergabe: \u201eFasse es in f\u00fcnf S\u00e4tzen, die ich selbst sage: Ergebnis, Annahme, st\u00e4rkster Einwand, meine Antwort, offene Frage.\u201c

Prompt 2 ist der Kern. Ohne ihn pr\u00fcfst du nur, ob dir das Ergebnis gef\u00e4llt \u2014 und das tut es immer. Prompt 3 verhindert, dass du die Gegenrede ungepr\u00fcft \u00fcbernimmst.

Wer den st\u00e4rksten Einwand schon kennt, wird nicht gepr\u00fcft. Der wird gefragt.

""" + Q_KURZ + """

""" + TAGS_B

CAP_4 = """Was machst du mit einem KI-Ergebnis, bevor du es weitergibst?

1 \u2014 Lesen und abschicken
2 \u2014 \u00dcberfliegen und korrigieren
3 \u2014 Gegenrede erzwingen, dann abschicken

Antworte mit 1, 2 oder 3. Nur bei 3 entsteht das, was Arbeitgeber am schwersten finden: 48 Prozent nennen kritisches Denken schwer bis sehr schwer zu besetzen.

Um 20 Uhr kommt die Vorlage dazu.

""" + TAGS_S

CAP_5 = """Schreib mir GEGENREDE und du bekommst die Vorlage in die DM.

Die Gegenrede-Karte: vier Prompts f\u00fcr jedes KI-Ergebnis, das du weitergibst. Die Annahmen offenlegen, die st\u00e4rksten Einw\u00e4nde erzwingen, pr\u00fcfen was sich mit Daten entkr\u00e4ften l\u00e4sst \u2014 und am Ende f\u00fcnf S\u00e4tze, die du selbst sagst.

Danach ist die Frage aus der Besprechung keine \u00dcberraschung mehr.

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

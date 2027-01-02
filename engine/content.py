# -*- coding: utf-8 -*-
# Tagesausgabe 2027-01-02 (Samstag) - Saeule: UNERSETZBAR-FRAMING
# Quelle: Gallup / Lumina Foundation, "AI Is Changing Hiring, but Human Skills
# Still Valued Most", 02.12.2026 (news.gallup.com/poll/716915). 2.500 US-
# Personalentscheider, Weberhebung 05.-18.08.2026, Opt-in-Panel (TestSet),
# ohne Quoten, ungewichtet, KEINE Fehlermarge. Rangfolge "sehr wichtig" bei
# einer Einstiegsbesetzung: Kommunikation 83, sachlicher Austausch 69,
# kritisches Denken 68, Anpassungsfaehigkeit 65, Fachwissen 54,
# Zusammenarbeit 53, Datenkompetenz 41, KI-Werkzeuge nutzen 30 (Platz 8/8).
# 48 % finden kritisches Denken schwer/sehr schwer (40 + 8). 68 % sagen, KI
# habe die gesuchten Faehigkeiten veraendert (26 "viel" + 42 "etwas").
# Abgrenzung zu den letzten Tagen: KEINE Uebergabe-/Briefing-Karte (01.01.,
# Supercut), kein Gehalts-/Stellenanzeigen-Winkel (22.12., PwC), kein
# Verheimlichen-Winkel (26.12.), kein Skill-Erosion-Winkel (27.12.).
# Heute geht es nicht darum, die KI besser zu briefen, sondern darum, ihr
# Ergebnis verteidigen zu koennen - Gegenrede statt Auftrag.

NB = "\u00a0"

SRC_G = ("Gallup / Lumina Foundation, 02.12.2026 \u00b7 2.500 US-Personal"
         "entscheider, Erhebung 05.\u201318.08.2026")
SRC_G2 = ("US-Befragung, nicht Deutschland \u00b7 Einstiegsstellen, nicht "
          "Mitte der Laufbahn \u00b7 Opt-in-Panel, ungewichtet, ohne Fehlermarge")

STORY_1 = [
    {"k": "kicker", "t": "SAMSTAG \u00b7 09 UHR"},
    {"k": "num", "t": "30" + NB + "%", "s": 195, "c": (77, 212, 200)},
    {"k": "numsub", "t": "halten \u201eKI-Werkzeuge nutzen\u201c f\u00fcr sehr wichtig bei einer Neueinstellung.", "s": 46},
    {"k": "body", "t": "Acht F\u00e4higkeiten standen zur Wahl. Diese landete auf Platz acht. Was auf Platz eins steht, hat mit Technik nichts zu tun \u2013 und ist die eigentlich gute Nachricht f\u00fcr dich."},
    {"k": "src", "t": SRC_G},
    {"k": "gap", "s": 12},
    {"k": "cta", "t": "Um 10 Uhr steht die ganze Reihenfolge"},
]

REEL_A = [
    [{"k": "kicker", "t": "SAMSTAG"},
     {"k": "big", "t": "Du lernst KI, damit dich niemand ersetzen kann.", "s": 92}],
    [{"k": "kicker", "t": "ARBEITGEBER SORTIEREN ANDERS"},
     {"k": "big", "t": "Von acht F\u00e4higkeiten steht genau die auf dem letzten Platz.", "s": 84}],
    [{"k": "kicker", "t": "GEMESSEN"},
     {"k": "num", "t": "30" + NB + "%", "s": 150},
     {"k": "numsub", "t": "halten \u201eKI-Werkzeuge nutzen\u201c f\u00fcr sehr wichtig \u2013 Platz 8 von 8.", "s": 44},
     {"k": "body", "t": "Gallup hat 2.500 Personalentscheider acht F\u00e4higkeiten bewerten lassen. Das Bedienen der Werkzeuge kam zuletzt."},
     {"k": "src", "t": SRC_G}],
    [{"k": "kicker", "t": "UND GANZ OBEN"},
     {"k": "calc", "t": [["Kommunikation", "83" + NB + "%", (77, 212, 200)],
                         ["Sachlicher Austausch", "69" + NB + "%", None],
                         ["Kritisches Denken", "68" + NB + "%", None],
                         ["Anpassungsf\u00e4higkeit", "65" + NB + "%", None]], "s": 50},
     {"k": "body", "t": "Kritisches Denken ist zugleich das, was am schwersten zu finden ist: 48 % sagen schwer bis sehr schwer.", "s": 42},
     {"k": "src", "t": SRC_G}],
    [{"k": "kicker", "t": "EHRLICH DAZU"},
     {"k": "big", "t": "Das sind US-Daten \u2013 und es geht um Einstiegsstellen.", "s": 76},
     {"k": "body", "t": "Nicht Deutschland, nicht die Mitte der Laufbahn. Das Panel ist selbst gew\u00e4hlt, ungewichtet, ohne Fehlermarge. Und gefragt wurde, was Arbeitgeber sagen, nicht was sie tats\u00e4chlich bef\u00f6rdern.", "s": 40},
     {"k": "src", "t": SRC_G2}],
    [{"k": "kicker", "t": "MEINE EINORDNUNG"},
     {"k": "big", "t": "Das Werkzeug wird vorausgesetzt. Gebraucht wird, wer das Ergebnis verantwortet.", "s": 70},
     {"k": "gap", "s": 14},
     {"k": "cta", "t": "Folgen f\u00fcr einen Workflow pro Tag"}],
]

REEL_B = [
    [{"k": "kicker", "t": "SAMSTAG \u00b7 14 UHR"},
     {"k": "big", "t": "Du legst ein KI-Ergebnis vor \u2013 und kippst bei der ersten R\u00fcckfrage.", "s": 80}],
    [{"k": "kicker", "t": "GENAU DAS SIEHT DEIN CHEF"},
     {"k": "big", "t": "Nicht, womit du es gemacht hast. Ob du daf\u00fcr geradestehst.", "s": 84}],
    [{"k": "kicker", "t": "GEMESSEN"},
     {"k": "num", "t": "48" + NB + "%", "s": 150},
     {"k": "numsub", "t": "finden kritisches Denken schwer bis sehr schwer zu besetzen.", "s": 46},
     {"k": "body", "t": "\u201eKI-Werkzeuge nutzen\u201c steht dagegen auf Platz 8 von 8 (30 %). Bedienen ist kein Vorsprung mehr. Begr\u00fcnden ist einer."},
     {"k": "src", "t": SRC_G}],
    [{"k": "kicker", "t": "DIE MECHANIK"},
     {"k": "big", "t": "Lass die KI gegen ihr eigenes Ergebnis antreten \u2013 bevor es jemand anderes tut.", "s": 72},
     {"k": "body", "t": "Du pr\u00fcfst nicht, ob es sch\u00f6n klingt. Du holst dir die Einw\u00e4nde, die in der Besprechung kommen, vorher ins Chatfenster."}],
    [{"k": "kicker", "t": "DIE VIER PROMPTS"},
     {"k": "steps", "t": [
         "\u00a71 Annahmen: \u201eAuf welchen drei",
         "   Annahmen steht dieses Ergebnis?\u201c",
         "\u00a72 Gegenrede: \u201eArgumentiere gegen",
         "   dein Ergebnis. Die drei st\u00e4rksten",
         "   Einw\u00e4nde aus meiner Besprechung.\u201c",
         "\u00a73 Pr\u00fcfliste: \u201eWelche davon kann ich",
         "   mit Daten entkr\u00e4ften, welche",
         "   nicht? Was muss ich nachsehen?\u201c",
         "\u00a74 \u00dcbergabe: \u201eF\u00fcnf S\u00e4tze, die ich",
         "   selbst sage: Ergebnis, Annahme,",
         "   Einwand, meine Antwort, offene",
         "   Frage.\u201c",
     ], "s": 31},
     {"k": "body", "t": "Prompt 2 ist der Kern. Ohne ihn pr\u00fcfst du nur, ob dir das Ergebnis gef\u00e4llt \u2013 und das tut es immer.", "s": 34}],
    [{"k": "kicker", "t": "MEINE EINORDNUNG"},
     {"k": "big", "t": "Wer den st\u00e4rksten Einwand schon kennt, wird nicht gepr\u00fcft. Der wird gefragt.", "s": 66},
     {"k": "gap", "s": 10},
     {"k": "save", "t": "Sicher dir das f\u00fcr Montag, 9 Uhr \u2013 vor der ersten Vorlage des Jahres", "lab": "Lesezeichen", "s": 34}],
]

STORY_2 = [
    {"k": "kicker", "t": "KURZE FRAGE"},
    {"k": "big", "t": "Was machst du mit einem KI-Ergebnis, bevor du es weitergibst?", "s": 80},
    {"k": "gap", "s": 18},
    {"k": "rows", "t": ["Lesen und abschicken",
                        "\u00dcberfliegen und korrigieren",
                        "Gegenrede erzwingen, dann abschicken"], "s": 34},
    {"k": "gap", "s": 10},
    {"k": "cta", "t": "Antworte mit 1, 2 oder 3"},
]

STORY_3 = [
    {"k": "kicker", "t": "SAMSTAGABEND"},
    {"k": "big", "t": "Die Gegenrede-Karte als fertige Vorlage.", "s": 84},
    {"k": "body", "t": "Vier Prompts, nach denen du ein KI-Ergebnis vorlegst und jede R\u00fcckfrage beantwortest \u2013 auch die, an die du selbst nicht gedacht h\u00e4ttest."},
    {"k": "gap", "s": 16},
    {"k": "cta", "t": "Schreib mir GEGENREDE als DM"},
]

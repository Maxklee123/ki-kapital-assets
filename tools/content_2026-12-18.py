# -*- coding: utf-8 -*-
# Inhalt 18.12.2026 (Freitag) - Saeule: JOB-WORKFLOWS
# Kernbefund: Der KI-Zeitgewinn ist echt, wird aber teilweise zurueckgebucht.
# Workday-Studie "Beyond Productivity: Measuring the Real Value of AI",
# erhoben von Hanover Research im November 2025: 3.200 Vollzeit-Angestellte in
# Firmen ab 100 Mio. USD Umsatz, die KI aktiv nutzen, Nordamerika/APAC/EMEA.
# Ergebnis: 85 % sparen 1 bis 7 Stunden pro Woche - aber "nearly 40 % of AI
# time savings are lost to rework, including correcting errors, rewriting
# content, verifying outputs". Nur 14 % erzielen durchgaengig klar positive
# Netto-Ergebnisse. 77 % pruefen KI-Arbeit genauso streng wie Menschenarbeit
# oder strenger. Die 25-34-Jaehrigen stellen 46 % derer mit der meisten
# Nacharbeit.
# Quelle geprueft: Workday-Primaerseite newsroom.workday.com/2026-01-14-... und
# die wortgleiche Pressemitteilung als PDF auf investor.workday.com
# (s21.q4cdn.com). Alle Zahlen - 40 / 85 / 14 / 77 / 46 / 3.200 - woertlich
# aus der Primaerquelle, nicht aus Sekundaerberichten.
# EHRLICHKEIT: Selbstauskunft aus einer Umfrage, keine Messung von Arbeitszeit.
# Nur Grossunternehmen ab 100 Mio. USD Umsatz, nur aktive KI-Nutzer - wer KI
# gar nicht nutzt, kommt nicht vor. Feldzeit November 2025, also ueber ein Jahr
# alt. Auftraggeber ist Workday und verkauft selbst KI-Software; das ist ein
# Interessenkonflikt und steht so in Frame 5 und in der Caption.
# Abgrenzung zu den Vortagen: 17.12. Ramp-Firmendaten/Kapazitaet, 16.12.
# Schulung/Zeitersparnis, 15.12. Schatten-KI, 14.12. Gallup-Zeitgefaelle,
# 13.12. OECD-Stellenabbau, 12.12. Befoerderung/Handschrift, 11.12. KI-Agenten,
# 10.12. IAB-Beschaeftigung. Heute erstmals: die PRUEFKOSTEN des Zeitgewinns -
# nicht wie viel KI spart, sondern wie viel davon beim Nachpruefen zurueckgeht.
# Verwandt, aber nicht gleich: 11.09.2026 lief die Glean-Zahl (11 h gespart,
# 6,4 h Botsitting). Dort war die Mechanik "Beaufsichtigen", heute ist sie
# "Abnahme vorher definieren, damit nicht alles gelesen werden muss".
DATE = "2026-12-18"
PILLAR = "JOB-WORKFLOWS"

NB = "\u00a0"

SRC = ("Workday & Hanover Research, \u201eBeyond Productivity: Measuring the Real "
       "Value of AI\u201c \u00b7 3.200 Angestellte \u00b7 Feldzeit Nov 2025")
SRC2 = ("Selbstauskunft, keine Messung \u00b7 nur Grossunternehmen und aktive "
        "KI-Nutzer \u00b7 Auftraggeber verkauft KI-Software")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du sparst mit KI jede Woche Stunden.",
                "green_text": "Fast 40 % davon gibst du sofort wieder her."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Du z\u00e4hlst, was du sparst. Nicht, was du reparierst.",
                "body": "Der Zeitgewinn ist echt. Er wird nur **zur\u00fcckgebucht** \u2014 beim Fehler suchen, Umschreiben und Nachpr\u00fcfen.",
                "src": SRC,
                "size": 62}),
    ("number", {"kick": "DIE ZAHL",
                "big": "40" + NB + "%",
                "caption": "des Zeitgewinns geht in Nacharbeit zur\u00fcck",
                "body": "**3.200** Angestellte, die KI aktiv nutzen: **85" + NB + "%** sparen 1 bis 7 Stunden pro Woche \u2014 und verlieren fast **40" + NB + "%** davon wieder an Fehlerkorrektur, Umschreiben und Nachpr\u00fcfen.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Nur 14 von 100 stehen unterm Strich klar im Plus.",
                "body": "**77" + NB + "%** pr\u00fcfen KI-Arbeit **genauso streng** wie Menschenarbeit \u2014 oder strenger. Die Nacharbeit ist kein Anf\u00e4ngerfehler. Sie ist eingebaut.",
                "src": SRC,
                "size": 60}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Der Hebel ist nicht der Prompt f\u00fcr den Text. Es ist die Abnahme davor.",
                "body": "Ehrlich bleibt: **Selbstauskunft**, keine Messung. Nur Gro\u00dfunternehmen, nur aktive KI-Nutzer, erhoben **November 2025** \u2014 und der Auftraggeber verkauft selbst KI.",
                "src": SRC2,
                "size": 56}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du pr\u00fcfst den KI-Entwurf, indem du ihn ganz liest.",
                "green_text": "Genau das ist die Nacharbeit."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Du suchst Fehler, ohne zu wissen, wo sie stehen.",
                "body": "Der Entwurf klingt an jeder Stelle **gleich sicher.** Also liest du alles \u2014 auch die H\u00e4lfte, die l\u00e4ngst stimmt.",
                "src": SRC,
                "size": 62}),
    ("number", {"kick": "DIE ZAHL",
                "big": "40" + NB + "%",
                "caption": "des Zeitgewinns flie\u00dft zur\u00fcck",
                "body": "**85" + NB + "%** sparen 1 bis 7 Stunden die Woche \u2014 fast **40" + NB + "%** davon geht an Fehlerkorrektur, Umschreiben und **Nachpr\u00fcfen.** Das Pr\u00fcfen ist der Teil, den du selbst steuerst.",
                "src": SRC}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Sag vorher, was fertig hei\u00dft. Dann musst du nicht alles lesen.",
                "body": "Wer **vor** dem Entwurf die Abnahme-Kriterien festlegt und jede Erg\u00e4nzung **markieren** l\u00e4sst, pr\u00fcft nur noch die Markierungen.",
                "src": SRC,
                "size": 56}),
    ("steps",  {"kick": "DIE ABNAHME-ZEILE \u2014 4 SCHRITTE",
                "title": "Einmal bauen, bei jedem Entwurf benutzen",
                "steps": [
                    "Abnahme zuerst: **\u201eIch brauche [Ergebnis] f\u00fcr [Empf\u00e4nger]. Nenn mir die 5 Kriterien, an denen er entscheidet, ob das brauchbar ist. Nur die Liste \u2014 noch keinen Text.\u201c**",
                    "Material abgrenzen: **\u201eHier ist mein Material: [einf\u00fcgen]. Schreib den Entwurf ausschlie\u00dflich daraus. Alles, was du erg\u00e4nzen musst, markierst du mit [ANNAHME].\u201c**",
                    "Selbstabnahme: **\u201ePr\u00fcf deinen eigenen Entwurf gegen die 5 Kriterien. Je Kriterium: erf\u00fcllt oder nicht erf\u00fcllt \u2014 und an welcher Stelle.\u201c**",
                    "Restliste: **\u201eGib mir die k\u00fcrzeste Liste dessen, was nur ich entscheiden kann: Zahlen, Namen, Zusagen. H\u00f6chstens 5 Punkte.\u201c**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Du brauchst das beim n\u00e4chsten Entwurf.",
                "save_title": "Sicher dir das f\u00fcr Montag, 9 Uhr",
                "save_sub": "Wenn der erste KI-Entwurf vor dir liegt."}),
]

STORY_1 = ("teaser", {"kick": "FREITAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "Fast 40 % deines KI-Zeitgewinns flie\u00dft zur\u00fcck in Nacharbeit",
                      "body": "**3.200** Angestellte, die KI aktiv nutzen: **85" + NB + "%** sparen 1 bis 7 Stunden pro Woche. Fast **40" + NB + "%** davon geht wieder drauf \u2014 Fehler korrigieren, umschreiben, nachpr\u00fcfen. Nur **14" + NB + "%** stehen unterm Strich klar im Plus. Um 10 Uhr steht, was daraus f\u00fcr dich folgt.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wo geht dein KI-Zeitgewinn wieder hin?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute Abend schicke ich dir die Vorlage dazu.",
                        "options": ["Fehler suchen und korrigieren",
                                    "Den Text komplett umschreiben",
                                    "Jede Aussage einzeln nachpr\u00fcfen"],
                        "badge": "40 % des Zeitgewinns, nicht 4 %"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Abnahme-Zeile",
                  "keyword": "ABNAHME",
                  "body": "Vier Zeilen, mit denen du vor dem Entwurf festlegst, was fertig hei\u00dft \u2014 und danach nur noch die Markierungen pr\u00fcfst statt den ganzen Text.",
                  "cta": "SCHREIB MIR ABNAHME"})

Q = ("Quelle: Workday, \u201eBeyond Productivity: Measuring the Real Value of AI\u201c, erhoben von "
     "Hanover Research im November 2025, ver\u00f6ffentlicht am 14.01.2026. 3.200 Vollzeit-Angestellte "
     "in Firmen ab 100 Mio. USD Umsatz, die KI aktiv nutzen; Nordamerika, APAC und EMEA.")

E = ("Einordnung: Das ist eine Umfrage, keine Messung \u2014 die Leute sch\u00e4tzen ihre eigene Zeit. "
     "Befragt wurden nur Gro\u00dfunternehmen und nur aktive KI-Nutzer. Die Feldzeit war November 2025, "
     "also \u00fcber ein Jahr her. Und der Auftraggeber verkauft selbst KI-Software.")

TAGS_A = "#kiimjob #jobangst #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """Fast 40 Prozent deines KI-Zeitgewinns flie\u00dft zur\u00fcck in Nacharbeit.

3.200 Angestellte, die KI aktiv nutzen: 85 Prozent sparen damit 1 bis 7 Stunden pro Woche.

Fast 40 Prozent dieser Ersparnis geht wieder weg \u2014 Fehler korrigieren, Text umschreiben, Aussagen nachpr\u00fcfen.

Unterm Strich klar im Plus stehen nur 14 Prozent.

Um 10 Uhr steht im Reel, was daraus f\u00fcr dich folgt.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du sparst mit KI jede Woche Stunden. Fast 40 Prozent davon gibst du sofort wieder her.

Der Zeitgewinn ist nicht erfunden. 85 Prozent der Befragten sparen 1 bis 7 Stunden pro Woche. Nur wird ein gro\u00dfer Teil davon zur\u00fcckgebucht.

Fast 40 Prozent der eingesparten Zeit geht laut der Studie in Nacharbeit: Fehler korrigieren, Inhalte umschreiben, Ergebnisse nachpr\u00fcfen.

Und jetzt der Teil, der das Bild dreht: Nur 14 Prozent der Angestellten kommen mit KI durchg\u00e4ngig klar im Plus raus. 77 Prozent pr\u00fcfen KI-Arbeit genauso streng wie die Arbeit von Menschen \u2014 oder strenger.

Die Nacharbeit ist also kein Anf\u00e4ngerfehler, den man sich abgew\u00f6hnt. Sie ist in der Arbeitsweise eingebaut.

Was ich daraus lese: Der Hebel liegt nicht im besseren Prompt f\u00fcr den Text. Er liegt in der Abnahme davor \u2014 darin, vorher festzulegen, woran du erkennst, dass der Entwurf brauchbar ist.

Um 14 Uhr steht, wie du das in vier Zeilen machst.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag um 9 \u2014 wenn der erste KI-Entwurf vor dir liegt und du nicht wei\u00dft, wo du pr\u00fcfen sollst.

Du pr\u00fcfst den KI-Entwurf, indem du ihn ganz liest. Genau das ist die Nacharbeit.

Der Entwurf klingt an jeder Stelle gleich sicher. Also liest du alles, auch die H\u00e4lfte, die l\u00e4ngst stimmt.

Die Zahl dahinter: 85 Prozent sparen mit KI 1 bis 7 Stunden pro Woche \u2014 fast 40 Prozent davon flie\u00dft zur\u00fcck in Fehlerkorrektur, Umschreiben und Nachpr\u00fcfen. Das Nachpr\u00fcfen ist der einzige dieser drei Posten, den du selbst steuerst.

Der Trick ist, die Abnahme vor den Entwurf zu ziehen. Wer vorher festlegt, was fertig hei\u00dft, und jede Erg\u00e4nzung markieren l\u00e4sst, pr\u00fcft am Ende nur die Markierungen.

Die Abnahme-Zeile, vier Schritte:

1. Abnahme zuerst: \u201eIch brauche [Ergebnis] f\u00fcr [Empf\u00e4nger]. Nenn mir die 5 Kriterien, an denen er entscheidet, ob das brauchbar ist. Nur die Liste \u2014 noch keinen Text.\u201c

2. Material abgrenzen: \u201eHier ist mein Material: [einf\u00fcgen]. Schreib den Entwurf ausschlie\u00dflich daraus. Alles, was du erg\u00e4nzen musst, markierst du mit [ANNAHME].\u201c

3. Selbstabnahme: \u201ePr\u00fcf deinen eigenen Entwurf gegen die 5 Kriterien. Je Kriterium: erf\u00fcllt oder nicht erf\u00fcllt \u2014 und an welcher Stelle.\u201c

4. Restliste: \u201eGib mir die k\u00fcrzeste Liste dessen, was nur ich entscheiden kann: Zahlen, Namen, Zusagen. H\u00f6chstens 5 Punkte.\u201c

Schritt 2 ist der, den die meisten weglassen. Ohne die Markierungspflicht liest du wieder alles.

""" + Q + """

""" + TAGS_B

CAP_4 = """Wo geht dein KI-Zeitgewinn wieder hin?

1 \u2014 Fehler suchen und korrigieren
2 \u2014 Den Text komplett umschreiben
3 \u2014 Jede Aussage einzeln nachpr\u00fcfen

Tippe die Zahl in die DM. Heute Abend um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: Laut der Studie geht fast 40 Prozent der mit KI eingesparten Zeit genau an diese drei Posten zur\u00fcck. Nur 14 Prozent der Befragten stehen unterm Strich klar im Plus.

""" + TAGS_S

CAP_5 = """Schreib mir ABNAHME und du bekommst die Vorlage in die DM.

Vier Zeilen, mit denen du vor dem Entwurf festlegst, was fertig hei\u00dft \u2014 und danach nur noch die markierten Stellen pr\u00fcfst statt den ganzen Text.

Der Gedanke dahinter: 85 Prozent sparen mit KI 1 bis 7 Stunden pro Woche, aber fast 40 Prozent davon flie\u00dft zur\u00fcck in Fehlerkorrektur, Umschreiben und Nachpr\u00fcfen. Das Pr\u00fcfen ist der Posten, den du selbst in der Hand hast.

Montag fr\u00fch liegt der n\u00e4chste Entwurf vor dir. Bis dahin hast du die vier Zeilen.

Schreib ABNAHME.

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

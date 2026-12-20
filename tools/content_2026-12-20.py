# -*- coding: utf-8 -*-
# Inhalt 20.12.2026 (Sonntag) - Saeule: AENGSTE ENTKRAEFTEN
# Kernbefund: Die Angst der KI-exponierten Beschaeftigten ist seit Ende 2022
# messbar auseinandergelaufen - ihre tatsaechliche Lage am Arbeitsmarkt nicht.
# New York Fed, Survey of Consumer Expectations, Januar 2013 bis Juni 2026,
# veroeffentlicht am 16.12.2026 in Liberty Street Economics
# ("AI Exposure and the Rise of Labor Market Pessimism", Johnson / Kosar /
# Lee / Montalbano / van der Klaauw). Zahlen woertlich aus der Primaerquelle:
# Stand Juni 2026 liegt die 12-Monats-Erwartung, selbst entlassen zu werden,
# bei stark Exponierten fast 3 Prozentpunkte bzw. 28 % hoeher als bei gering
# Exponierten; auf eine steigende US-Arbeitslosenquote in 12 Monaten legen sie
# ueber 16 Prozentpunkte bzw. 53 % mehr Wahrscheinlichkeit. Vor 2022 gab es
# keine durchgaengige Abweichung; die Luecke oeffnete sich nach ChatGPT und
# weitete sich nach Claude Code. Exposition = O*NET-Score 0-100, Anteil der
# Aufgaben, die KI in hoechstens der halben Zeit ohne Qualitaetsverlust
# mittragen koennte; "stark exponiert" = ab Median.
# Gegenzahl aus dem Anthropic Economic Index (Bericht "Undercurrents",
# 15./16.12.2026, Quellen BEA/CES/CPS, BLS-Stand November 2026): der Abstand
# der Arbeitslosenquote zwischen staerker und weniger exponierten
# Beschaeftigten liegt seit 2022 unveraendert bei rund -1 Prozentpunkt (also
# NIEDRIGER bei den Exponierten), die Reallohn-Entwicklung beider Gruppen
# lief im Gleichschritt, Arbeitslosenquote 4,0 %.
# EHRLICHKEIT: Der SCE misst ERWARTUNGEN, keine Entlassungen - der Beitrag
# laesst ausdruecklich offen, ob die Angst berechtigt ist, und misst selbst
# keine realisierten Kuendigungen. Umfrageteilnehmer bewerten den
# Gesamtarbeitsmarkt bekanntlich pessimistischer als die eigene Stelle. Bei
# BERUFSEINSTEIGERN in exponierten Berufen ist die Einstellung laut beiden
# Berichten tatsaechlich schwaecher - das wird nicht weggeredet. Und die
# Gegenzahl stammt von einem KI-Hersteller, der ein Interesse am Befund
# "keine Jobverluste" hat. Steht so in Frame 5 und in der Caption.
# Abgrenzung zu den Vortagen: 19.12. Bain/Messgeraet (UNERSETZBAR),
# 18.12. Workday/Nacharbeit (JOB), 17.12. Ramp-Firmendaten (AENGSTE: zahlen
# Firmen mit KI mehr Koepfe?), 16.12. Schulung, 15.12. Schatten-KI,
# 14.12. Gallup, 13.12. OECD/Stellenabbau + Luecken-Liste (AENGSTE).
# Heute erstmals: nicht die Arbeitsmarktlage, sondern die DIFFERENZ zwischen
# Angst und Lage - und als Workflow die Gegenprobe am eigenen Haus statt
# einer weiteren Aufgabenliste.
DATE = "2026-12-20"
PILLAR = "AENGSTE"

NB = "\u00a0"

SRC = ("New York Fed \u00b7 Survey of Consumer Expectations 2013\u20132026 \u00b7 "
       "Liberty Street Economics, 16.12.2026")
SRC2 = ("Erwartungen, keine Messung \u00b7 bei Berufseinsteigern ist die Einstellung "
        "wirklich schw\u00e4cher \u00b7 Gegenzahl vom KI-Hersteller selbst")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du liest jede KI-Meldung und rechnest sie auf deinen Job hoch.",
                "green_text": "Deine Angst w\u00e4chst schneller als dein Risiko."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Angst f\u00fchlt sich an wie Information. Sie ist eine Erwartung.",
                "body": "Seit Ende 2022 l\u00e4uft die Erwartung der KI-n\u00e4chsten Berufe von allen anderen weg. **Ihre Lage** am Arbeitsmarkt tut das nicht \u2014 und vor 2022 gab es den Abstand gar nicht.",
                "src": SRC,
                "size": 58}),
    ("number", {"kick": "DIE ZAHL",
                "big": "+53" + NB + "%",
                "caption": "mehr Angst vor steigender Arbeitslosigkeit",
                "body": "13 Jahre Befragung der New York Fed: Wer in einem stark KI-exponierten Beruf arbeitet, legt **16 Prozentpunkte** mehr Wahrscheinlichkeit auf eine steigende Arbeitslosenquote \u2014 und rechnet **28" + NB + "%** eher mit der eigenen K\u00fcndigung.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Gemessen liegt ihre Arbeitslosigkeit einen Punkt NIEDRIGER.",
                "body": "Dieser Abstand ist seit **2022 unver\u00e4ndert,** und die Reall\u00f6hne beider Gruppen liefen im Gleichschritt. Gestiegen ist bisher die Erwartung \u2014 nicht die Entlassung.",
                "src": SRC,
                "size": 54}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Keine Entwarnung. Nur ein anderer Ort f\u00fcr deine Energie.",
                "body": "Ehrlich bleibt: Das sind **Erwartungen,** keine Z\u00e4hlung von K\u00fcndigungen. Bei **Berufseinsteigern** in exponierten Berufen ist die Einstellung wirklich schw\u00e4cher. Und die Gegenzahl kommt von einem KI-Hersteller.",
                "src": SRC2,
                "size": 52}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du pr\u00fcfst nie nach, ob die Schlagzeile f\u00fcr deine Firma gilt.",
                "green_text": "Deshalb f\u00fchlt sie sich wie dein Risiko an."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Die Zahl, die dich betrifft, steht in keiner Studie.",
                "body": "Sie steht in deinem Haus: in den Stellenanzeigen deiner Abteilung, in dem, was dieses Jahr **nicht** mehr zu tun war. Das liest niemand f\u00fcr dich nach.",
                "src": SRC,
                "size": 58}),
    ("number", {"kick": "DIE ZAHL",
                "big": "28" + NB + "%",
                "caption": "h\u00f6here K\u00fcndigungs-Erwartung \u2014 bei gleicher Lage",
                "body": "So viel eher rechnen stark KI-exponierte Besch\u00e4ftigte mit der eigenen K\u00fcndigung. Gemessen ist ihre Arbeitslosigkeit **seit 2022 unver\u00e4ndert** niedriger. Zwischen beidem liegt genau **eine Gegenprobe.**",
                "src": SRC}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Nicht beruhigen lassen. Nachrechnen \u2014 am eigenen Haus.",
                "body": "Drei Fakten aus deiner Abteilung schlagen jede Prognose: **wer** wurde eingestellt, **welche Aufgabe** ist still verschwunden, **was** steht neu in den Ausschreibungen.",
                "src": SRC,
                "size": 54}),
    ("steps",  {"kick": "DIE GEGENPROBE \u2014 4 SCHRITTE",
                "title": "Einmal 15 Minuten \u2014 und die Angst hat eine Zahl",
                "steps": [
                    "Angst pr\u00fcfbar machen: **\u201eIch habe Angst vor Folgendem: [einf\u00fcgen]. Mach daraus drei Aussagen, die man an Zahlen meiner Firma pr\u00fcfen kann \u2014 je mit der n\u00f6tigen Zahl.\u201c**",
                    "Belege holen: **\u201eHier die Stellenanzeigen meiner Abteilung aus 12 Monaten: [einf\u00fcgen]. Welche Aufgaben kommen seltener vor, welche neu? Nur Beobachtung, keine Deutung.\u201c**",
                    "Dich einordnen: **\u201eHier meine Aufgaben und das Ergebnis aus Schritt 2: [einf\u00fcgen]. Welche davon schrumpfen \u2014 und welche wachsende ber\u00fchre ich schon?\u201c**",
                    "Daraus eine Frage machen: **\u201eFormulier zwei S\u00e4tze f\u00fcr meine F\u00fchrungskraft: sachlich, ohne Angst, mit einem konkreten Vorschlag, wo ich hineinwachse.\u201c**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Du brauchst das, bevor die n\u00e4chste Meldung kommt.",
                "save_title": "Sicher dir das f\u00fcr Montag, 9 Uhr",
                "save_sub": "Erster Blick: die Ausschreibungen deiner Abteilung."}),
]

STORY_1 = ("teaser", {"kick": "SONNTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "Die Angst ist um 53 % gestiegen. Die Arbeitslosigkeit nicht.",
                      "body": "13 Jahre Befragung der New York Fed, ausgewertet am 16. Dezember: Besch\u00e4ftigte in stark KI-exponierten Berufen legen **16 Prozentpunkte** mehr Wahrscheinlichkeit auf eine steigende Arbeitslosenquote und rechnen **28" + NB + "%** eher mit der eigenen K\u00fcndigung. Gemessen liegt ihre Arbeitslosenquote rund **einen Punkt niedriger** \u2014 unver\u00e4ndert seit 2022. Um 10 Uhr steht, was daraus folgt.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Worauf st\u00fctzt sich deine Sorge um deinen Job gerade?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute Abend um 20 Uhr kommt die Vorlage dazu.",
                        "options": ["Auf Schlagzeilen und Studien",
                                    "Auf ein Gef\u00fchl im Team",
                                    "Auf Zahlen aus meiner eigenen Firma"],
                        "badge": "28 % mehr Angst, gemessen kein Unterschied"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Gegenprobe",
                  "keyword": "GEGENPROBE",
                  "body": "Vier Zeilen, die aus \u201eirgendwann trifft es mich\u201c drei pr\u00fcfbare Aussagen machen \u2014 und am Ende zwei S\u00e4tze f\u00fcr das n\u00e4chste Gespr\u00e4ch mit deiner F\u00fchrungskraft.",
                  "cta": "SCHREIB MIR GEGENPROBE"})

Q = ("Quelle: New York Fed, \u201eAI Exposure and the Rise of Labor Market Pessimism\u201c, "
     "Liberty Street Economics vom 16.12.2026, auf Basis der Survey of Consumer Expectations "
     "(Januar 2013 bis Juni 2026). Vergleichszahlen zur gemessenen Arbeitslosigkeit und zu den "
     "Reall\u00f6hnen: Anthropic Economic Index \u201eUndercurrents\u201c, 16.12.2026, auf Basis von "
     "BEA, CES und CPS, BLS-Stand November 2026.")

E = ("Einordnung: Der Survey misst Erwartungen, nicht K\u00fcndigungen \u2014 die Autoren lassen "
     "ausdr\u00fccklich offen, ob die Sorge berechtigt ist, und Befragte bewerten den Arbeitsmarkt "
     "insgesamt seit jeher pessimistischer als die eigene Stelle. Beim Berufseinstieg in "
     "exponierten Berufen ist die Einstellung tats\u00e4chlich schw\u00e4cher. Und die Gegenzahl "
     "stammt von einem KI-Hersteller, der an diesem Befund ein Interesse hat.")

TAGS_A = "#kiimjob #jobangst #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """Die Angst ist um 53 Prozent gestiegen. Die Arbeitslosigkeit nicht.

13 Jahre Befragung der New York Fed, ausgewertet am 16. Dezember: Besch\u00e4ftigte in stark KI-exponierten Berufen legen 16 Prozentpunkte mehr Wahrscheinlichkeit darauf, dass die Arbeitslosenquote in zw\u00f6lf Monaten steigt.

Mit der eigenen K\u00fcndigung rechnen sie 28 Prozent eher als Besch\u00e4ftigte in wenig exponierten Berufen.

Gemessen liegt ihre Arbeitslosenquote rund einen Punkt niedriger \u2014 und dieser Abstand ist seit 2022 unver\u00e4ndert.

Gestiegen ist also die Erwartung, nicht die Entlassung. Vor 2022 gab es den Abstand zwischen beiden Gruppen gar nicht.

Um 10 Uhr steht im Reel, was daraus f\u00fcr dich folgt.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du liest jede KI-Meldung und rechnest sie auf deinen Job hoch. Deine Angst w\u00e4chst schneller als dein Risiko.

Die New York Fed befragt seit 2013 dieselben Haushalte zu ihren Erwartungen. Sortiert man sie danach, wie stark KI die Aufgaben ihres Berufs \u00fcbernehmen k\u00f6nnte, zeigt sich ein Abstand, den es vor Ende 2022 nicht gab.

Stand Juni 2026: Stark exponierte Besch\u00e4ftigte legen 16 Prozentpunkte mehr Wahrscheinlichkeit auf eine steigende Arbeitslosenquote \u2014 53 Prozent mehr als die Vergleichsgruppe. Die Erwartung, selbst entlassen zu werden, liegt 28 Prozent h\u00f6her.

Und jetzt der Teil, der das Bild dreht: Gemessen liegt die Arbeitslosenquote genau dieser Gruppe rund einen Prozentpunkt NIEDRIGER als die der wenig exponierten \u2014 unver\u00e4ndert seit 2022. Auch die Reall\u00f6hne beider Gruppen liefen im Gleichschritt.

Gestiegen ist bisher die Erwartung. Nicht die Entlassung.

Das ist keine Entwarnung, sondern eine Verschiebung: Die Energie, die in das Hochrechnen von Schlagzeilen geht, fehlt an der einzigen Stelle, die du beeinflussen kannst \u2014 deiner eigenen Abteilung.

Um 14 Uhr steht, wie du in 15 Minuten aus der Sorge drei pr\u00fcfbare Aussagen machst.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag um 9 \u2014 wenn du als Erstes in die Stellenanzeigen deiner eigenen Abteilung schaust.

Du pr\u00fcfst nie nach, ob die Schlagzeile f\u00fcr deine Firma gilt. Deshalb f\u00fchlt sie sich wie dein Risiko an.

Die Zahl, die dich wirklich betrifft, steht in keiner Studie. Sie steht in deinem Haus: in den Ausschreibungen deiner Abteilung und in dem, was dieses Jahr still nicht mehr zu tun war.

Die Zahl dahinter: Stark KI-exponierte Besch\u00e4ftigte rechnen 28 Prozent eher mit der eigenen K\u00fcndigung. Gemessen ist ihre Arbeitslosigkeit seit 2022 unver\u00e4ndert niedriger als die der wenig exponierten. Zwischen Gef\u00fchl und Lage liegt genau eine Gegenprobe \u2014 die macht niemand f\u00fcr dich.

Die Gegenprobe, vier Schritte:

1. Angst pr\u00fcfbar machen: \u201eIch habe Angst vor Folgendem: [einf\u00fcgen]. Mach daraus drei Aussagen, die man an Zahlen meiner Firma pr\u00fcfen kann \u2014 je mit der n\u00f6tigen Zahl.\u201c

2. Belege holen: \u201eHier die Stellenanzeigen meiner Abteilung aus 12 Monaten: [einf\u00fcgen]. Welche Aufgaben kommen seltener vor, welche neu? Nur Beobachtung, keine Deutung.\u201c

3. Dich einordnen: \u201eHier meine Aufgaben und das Ergebnis aus Schritt 2: [einf\u00fcgen]. Welche davon schrumpfen \u2014 und welche wachsende ber\u00fchre ich schon?\u201c

4. Daraus eine Frage machen: \u201eFormulier zwei S\u00e4tze f\u00fcr meine F\u00fchrungskraft: sachlich, ohne Angst, mit einem konkreten Vorschlag, wo ich hineinwachse.\u201c

Schritt 4 ist der, den die meisten weglassen. Ohne ihn hast du eine ruhigere Woche \u2014 aber niemand wei\u00df, dass du die wachsende Seite schon kennst.

""" + Q + """

""" + TAGS_B

CAP_4 = """Worauf st\u00fctzt sich deine Sorge um deinen Job gerade?

1 \u2014 Auf Schlagzeilen und Studien
2 \u2014 Auf ein Gef\u00fchl im Team
3 \u2014 Auf Zahlen aus meiner eigenen Firma

Tippe die Zahl in die DM. Heute Abend um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: Besch\u00e4ftigte in stark KI-exponierten Berufen rechnen 28 Prozent eher mit der eigenen K\u00fcndigung als wenig exponierte \u2014 gemessen ist ihre Arbeitslosigkeit seit 2022 unver\u00e4ndert niedriger. Wer bei 1 oder 2 steht, liegt also nicht falsch. Er hat nur noch keine eigene Zahl.

""" + TAGS_S

CAP_5 = """Schreib mir GEGENPROBE und du bekommst die Vorlage in die DM.

Vier Zeilen, die aus \u201eirgendwann trifft es mich\u201c drei pr\u00fcfbare Aussagen machen \u2014 und am Ende zwei S\u00e4tze f\u00fcr das n\u00e4chste Gespr\u00e4ch mit deiner F\u00fchrungskraft.

Der Gedanke dahinter: Die Erwartung, entlassen zu werden, liegt in stark KI-exponierten Berufen 28 Prozent h\u00f6her. Die gemessene Arbeitslosigkeit dieser Gruppe liegt seit 2022 unver\u00e4ndert niedriger. Die Differenz ist keine Beruhigung \u2014 sie ist eine Einladung, die eigene Lage einmal selbst nachzurechnen.

Montag fr\u00fch liegen die Ausschreibungen deiner Abteilung einen Klick entfernt. Bis dahin hast du die vier Zeilen.

Schreib GEGENPROBE.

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

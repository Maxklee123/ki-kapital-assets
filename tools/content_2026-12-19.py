# -*- coding: utf-8 -*-
# Inhalt 19.12.2026 (Samstag) - Saeule: UNERSETZBAR
# Kernbefund: Firmen sagen, sie wollen KI-Koennen - aber sie haben kein
# Messgeraet dafuer. Die Luecke zwischen "wird verlangt" und "wird gesehen"
# ist der ganze Hebel: dein KI-Koennen wird nicht entdeckt, es muss gezeigt
# werden - und zwar in der einen Form, die sie selbst als wertvoll benennen:
# Urteil ueber KI-Ergebnisse, nicht Bedienung des Werkzeugs.
# Quelle: Bain & Company, "People & Organization Survey on AI and the
# Workforce", August 2026, n = 610 Fuehrungskraefte in Firmen ab 5.000
# Mitarbeitern, die KI bereits einsetzen. Veroeffentlicht Mitte Dezember 2026.
# Primaerquelle geprueft: bain.com Pressemitteilung
# "po-survey-on-ai-and-the-workforce" und die Insight-Seite
# "Learning How to Learn Again: AI's Missing ROI" (dort steht die
# Methodenzeile woertlich: "Bain People & Organization Survey on AI and the
# Workforce, August 2026 (n=610)").
# Zahlen woertlich aus der Primaerquelle: 74 % groesseres Gewicht auf
# KI-Faehigkeiten beim Einstellen; 26 % pruefen Urteil und Aufsicht ueber KI
# ausdruecklich; 11 % messen die vorhandenen Faehigkeiten verlaesslich;
# 1 % haben volle Sicht auf Rollen, Faehigkeiten und KI-Nutzung; 44 % der
# Arbeit laeuft heute mit KI, erwartet 72 % in drei Jahren; 83 % setzen KI
# breit ein. NICHT verwendet: die 60-%-Zahl zu "human judgment" - die steht
# nur in einem Sekundaerbericht und war auf keiner Bain-Seite zu bestaetigen.
# EHRLICHKEIT: Selbstauskunft von Fuehrungskraeften, keine Messung. Nur
# Konzerne ab 5.000 Mitarbeitern, die KI schon nutzen - Mittelstand und
# Nicht-Nutzer kommen nicht vor. Feldzeit August 2026. Und Bain verkauft
# selbst Transformationsberatung, verdient also an genau dem Umbau, den die
# Studie nahelegt. Steht so in Frame 5 und in der Caption.
# Abgrenzung zu den Vortagen: 18.12. Workday/Nacharbeit (40 % des Zeitgewinns),
# 17.12. Ramp-Firmendaten, 16.12. Schulung, 15.12. Schatten-KI, 14.12. Gallup,
# 13.12. OECD-Stellenabbau, 12.12. Befoerderung/Handschrift, 11.12. KI-Agenten,
# 05.12. PwC-Lohnaufschlag (UNERSETZBAR). Heute erstmals: das fehlende
# MESSGERAET - nicht ob KI-Koennen zaehlt, sondern dass niemand es erfasst.
# Klar abgegrenzt vom 05.12.: dort war die Frage "wird KI-Koennen bezahlt",
# heute ist sie "wird KI-Koennen ueberhaupt bemerkt".
DATE = "2026-12-19"
PILLAR = "UNERSETZBAR"

NB = "\u00a0"

SRC = ("Bain & Company, \u201ePeople & Organization Survey on AI and the "
       "Workforce\u201c \u00b7 610 F\u00fchrungskr\u00e4fte \u00b7 Feldzeit August 2026")
SRC2 = ("Selbstauskunft von F\u00fchrungskr\u00e4ften \u00b7 nur Konzerne ab 5.000 "
        "Mitarbeitern mit KI \u00b7 Bain verkauft Transformationsberatung")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du wartest darauf, dass jemand dein KI-K\u00f6nnen bemerkt.",
                "green_text": "Es gibt niemanden, der danach schaut."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Du h\u00e4ltst dein K\u00f6nnen f\u00fcr sichtbar. Die Firma hat daf\u00fcr kein Messger\u00e4t.",
                "body": "Verlangt wird KI-Kompetenz \u00fcberall. **Erfasst** wird sie fast nirgends \u2014 und was nicht erfasst wird, f\u00e4llt bei Bef\u00f6rderung und Umbau einfach nicht auf.",
                "src": SRC,
                "size": 58}),
    ("number", {"kick": "DIE ZAHL",
                "big": "11" + NB + "%",
                "caption": "der Firmen messen, was ihre Leute k\u00f6nnen",
                "body": "**610** F\u00fchrungskr\u00e4fte in Konzernen, die KI einsetzen: **74" + NB + "%** achten beim Einstellen st\u00e4rker auf KI-F\u00e4higkeiten \u2014 aber nur **11" + NB + "%** k\u00f6nnen die F\u00e4higkeiten der eigenen Leute verl\u00e4sslich messen.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Genau 1 von 100 Firmen sieht, wer was kann.",
                "body": "**26" + NB + "%** pr\u00fcfen je ausdr\u00fccklich, ob jemand KI-Ergebnisse **beurteilen** kann. Die F\u00e4higkeit, die sie selbst als wertvoll benennen, wird also bei drei Vierteln nie abgefragt.",
                "src": SRC,
                "size": 56}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Nicht dein K\u00f6nnen ist das Problem. Der fehlende Nachweis ist es.",
                "body": "Ehrlich bleibt: **Selbstauskunft** von F\u00fchrungskr\u00e4ften, keine Messung. Nur Konzerne ab **5.000** Mitarbeitern, die KI schon nutzen \u2014 und Bain verkauft den Umbau, den die Studie nahelegt.",
                "src": SRC2,
                "size": 54}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du schreibst \u201eKI-Kenntnisse\u201c in deine Unterlagen.",
                "green_text": "Das pr\u00fcft niemand nach."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "K\u00f6nnen behauptet sich nicht. Es muss an einem Ergebnis h\u00e4ngen.",
                "body": "\u201eIch nutze KI\u201c sagt inzwischen jeder. Es trennt dich von **niemandem** \u2014 und belegt nichts, was jemand nachpr\u00fcfen k\u00f6nnte.",
                "src": SRC,
                "size": 58}),
    ("number", {"kick": "DIE ZAHL",
                "big": "26" + NB + "%",
                "caption": "pr\u00fcfen je, ob du KI-Ergebnisse beurteilst",
                "body": "**74" + NB + "%** achten beim Einstellen auf KI-F\u00e4higkeiten, nur **11" + NB + "%** messen vorhandene \u00fcberhaupt. Die L\u00fccke dazwischen f\u00fcllt niemand f\u00fcr dich \u2014 **du** f\u00fcllst sie.",
                "src": SRC}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Nicht erz\u00e4hlen, dass du KI nutzt. Zeigen, wo du sie gestoppt hast.",
                "body": "Der Nachweis ist nie das Werkzeug. Es ist die **Korrektur:** die Stelle, an der du einen KI-Fehler gefunden und daraus eine Regel gemacht hast.",
                "src": SRC,
                "size": 56}),
    ("steps",  {"kick": "DIE URTEILS-NOTIZ \u2014 4 SCHRITTE",
                "title": "Einmal in 15 Minuten gebaut, das ganze Jahr belegbar",
                "steps": [
                    "Fundstelle festhalten: **\u201eIch habe in diesem KI-Entwurf folgende Stelle korrigiert: [einf\u00fcgen]. Formulier in einem Satz, worin der Fehler bestand \u2014 sachlich, ohne Wertung.\u201c**",
                    "Muster suchen: **\u201eHier sind meine letzten f\u00fcnf Korrekturen: [einf\u00fcgen]. Welche eine Fehlerart kommt am h\u00e4ufigsten vor? Nur die eine, mit Begr\u00fcndung in zwei S\u00e4tzen.\u201c**",
                    "Regel daraus machen: **\u201eMach aus diesem Muster eine Pr\u00fcfregel in einem Satz, die ein Kollege ohne Vorwissen sofort anwenden kann.\u201c**",
                    "Sichtbar machen, ohne anzugeben: **\u201eFormulier zwei S\u00e4tze f\u00fcr meinen Wochenbericht: was ich gepr\u00fcft habe und welche Regel daraus wurde. Kein Eigenlob, nur das Ergebnis.\u201c**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Du brauchst das beim n\u00e4chsten Jahresgespr\u00e4ch.",
                "save_title": "Sicher dir das f\u00fcr Montag, 9 Uhr",
                "save_sub": "Beim ersten KI-Entwurf der Woche angewendet."}),
]

STORY_1 = ("teaser", {"kick": "SAMSTAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "Nur 11 % der Firmen k\u00f6nnen messen, was ihre Leute k\u00f6nnen",
                      "body": "**610** F\u00fchrungskr\u00e4fte in Konzernen, die KI einsetzen: **74" + NB + "%** achten beim Einstellen st\u00e4rker auf KI-F\u00e4higkeiten. Nur **11" + NB + "%** messen die vorhandenen verl\u00e4sslich, nur **1" + NB + "%** hat volle Sicht darauf, wer was kann. Um 10 Uhr steht, was daraus f\u00fcr dich folgt.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Woran w\u00fcrde dein Chef merken, dass du mit KI umgehen kannst?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute Abend schicke ich dir die Vorlage dazu.",
                        "options": ["Er w\u00fcrde es gar nicht merken",
                                    "Ich habe es mal im Gespr\u00e4ch erw\u00e4hnt",
                                    "An einem Ergebnis, das er gesehen hat"],
                        "badge": "26 % pr\u00fcfen es je, 74 % verlangen es"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Urteils-Notiz",
                  "keyword": "URTEIL",
                  "body": "Vier Zeilen, mit denen aus deinen KI-Korrekturen eine Pr\u00fcfregel wird \u2014 und zwei S\u00e4tze f\u00fcr den Wochenbericht, die belegen statt zu behaupten.",
                  "cta": "SCHREIB MIR URTEIL"})

Q = ("Quelle: Bain & Company, \u201ePeople & Organization Survey on AI and the Workforce\u201c, "
     "Feldzeit August 2026, 610 F\u00fchrungskr\u00e4fte in Unternehmen ab 5.000 Mitarbeitern, die KI "
     "bereits einsetzen. Ver\u00f6ffentlicht Mitte Dezember 2026.")

E = ("Einordnung: Das ist die Selbstauskunft von F\u00fchrungskr\u00e4ften, keine Messung. Befragt wurden "
     "nur Konzerne ab 5.000 Mitarbeitern, die KI schon einsetzen \u2014 Mittelstand und Nicht-Nutzer "
     "kommen darin nicht vor. Die Feldzeit war August 2026. Und Bain verkauft selbst die "
     "Transformationsberatung, die aus solchen Befunden folgt.")

TAGS_A = "#kiimjob #jobangst #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """Nur 11 Prozent der Firmen k\u00f6nnen messen, was ihre eigenen Leute k\u00f6nnen.

610 F\u00fchrungskr\u00e4fte in Konzernen, die KI bereits einsetzen: 74 Prozent achten beim Einstellen st\u00e4rker auf KI-F\u00e4higkeiten.

Nur 11 Prozent messen die F\u00e4higkeiten verl\u00e4sslich, die im Haus schon da sind. Genau 1 Prozent hat volle Sicht darauf, wer was kann.

Verlangt wird es also \u00fcberall. Gesehen wird es fast nirgends.

Um 10 Uhr steht im Reel, was daraus f\u00fcr dich folgt.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du wartest darauf, dass jemand dein KI-K\u00f6nnen bemerkt. Es gibt niemanden, der danach schaut.

74 Prozent der befragten F\u00fchrungskr\u00e4fte achten beim Einstellen st\u00e4rker auf KI-F\u00e4higkeiten. Die Nachfrage ist also echt.

Nur: 11 Prozent der Firmen k\u00f6nnen die F\u00e4higkeiten ihrer vorhandenen Leute verl\u00e4sslich messen. Und genau 1 Prozent hat volle Sicht darauf, wer welche Rolle ausf\u00fcllt und wo KI \u00fcberhaupt genutzt wird.

Und jetzt der Teil, der das Bild dreht: Nur 26 Prozent pr\u00fcfen ausdr\u00fccklich, ob jemand KI-Ergebnisse beurteilen und beaufsichtigen kann. Die F\u00e4higkeit, die sie selbst als die wertvolle benennen, wird bei drei Vierteln nie abgefragt.

Das ist keine schlechte Nachricht. Es ist eine L\u00fccke, in die du hineinarbeiten kannst: Dein K\u00f6nnen wird nicht entdeckt, es wird gezeigt \u2014 und der Nachweis daf\u00fcr ist nicht das Werkzeug, sondern dein Urteil dar\u00fcber.

Um 14 Uhr steht, wie du diesen Nachweis in vier Zeilen baust.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag um 9 \u2014 wenn der erste KI-Entwurf der Woche vor dir liegt und du ihn sowieso korrigierst.

Du schreibst \u201eKI-Kenntnisse\u201c in deine Unterlagen. Das pr\u00fcft niemand nach.

\u201eIch nutze KI\u201c sagt inzwischen jeder. Es trennt dich von niemandem und belegt nichts.

Die Zahl dahinter: 74 Prozent achten beim Einstellen auf KI-F\u00e4higkeiten, aber nur 11 Prozent der Firmen messen die vorhandenen \u00fcberhaupt, und nur 26 Prozent pr\u00fcfen je, ob jemand KI-Ergebnisse beurteilen kann. Die L\u00fccke dazwischen f\u00fcllt niemand f\u00fcr dich.

Der Nachweis ist nie das Werkzeug. Es ist die Korrektur: die Stelle, an der du einen KI-Fehler gefunden und daraus eine Regel gemacht hast. Das kann ein Kollege nachlesen, eine Behauptung nicht.

Die Urteils-Notiz, vier Schritte:

1. Fundstelle festhalten: \u201eIch habe in diesem KI-Entwurf folgende Stelle korrigiert: [einf\u00fcgen]. Formulier in einem Satz, worin der Fehler bestand \u2014 sachlich, ohne Wertung.\u201c

2. Muster suchen: \u201eHier sind meine letzten f\u00fcnf Korrekturen: [einf\u00fcgen]. Welche eine Fehlerart kommt am h\u00e4ufigsten vor? Nur die eine, mit Begr\u00fcndung in zwei S\u00e4tzen.\u201c

3. Regel daraus machen: \u201eMach aus diesem Muster eine Pr\u00fcfregel in einem Satz, die ein Kollege ohne Vorwissen sofort anwenden kann.\u201c

4. Sichtbar machen, ohne anzugeben: \u201eFormulier zwei S\u00e4tze f\u00fcr meinen Wochenbericht: was ich gepr\u00fcft habe und welche Regel daraus wurde. Kein Eigenlob, nur das Ergebnis.\u201c

Schritt 4 ist der, den die meisten weglassen. Ohne ihn hast du eine gute Notiz, die niemand sieht.

""" + Q + """

""" + TAGS_B

CAP_4 = """Woran w\u00fcrde dein Chef merken, dass du mit KI umgehen kannst?

1 \u2014 Er w\u00fcrde es gar nicht merken
2 \u2014 Ich habe es mal im Gespr\u00e4ch erw\u00e4hnt
3 \u2014 An einem Ergebnis, das er gesehen hat

Tippe die Zahl in die DM. Heute Abend um 20 Uhr schicke ich dir die Vorlage dazu.

Hintergrund: 74 Prozent der befragten F\u00fchrungskr\u00e4fte achten beim Einstellen auf KI-F\u00e4higkeiten, aber nur 26 Prozent pr\u00fcfen je, ob jemand KI-Ergebnisse beurteilen kann. Wer auf Platz 1 oder 2 steht, ist damit nicht schlechter \u2014 nur unsichtbar.

""" + TAGS_S

CAP_5 = """Schreib mir URTEIL und du bekommst die Vorlage in die DM.

Vier Zeilen, mit denen aus deinen KI-Korrekturen eine Pr\u00fcfregel wird \u2014 und zwei S\u00e4tze f\u00fcr den Wochenbericht, die belegen statt zu behaupten.

Der Gedanke dahinter: 74 Prozent der Firmen achten beim Einstellen auf KI-F\u00e4higkeiten, nur 11 Prozent k\u00f6nnen die vorhandenen messen. Dein K\u00f6nnen wird nicht entdeckt. Es wird gezeigt.

Montag fr\u00fch liegt der n\u00e4chste KI-Entwurf vor dir. Bis dahin hast du die vier Zeilen.

Schreib URTEIL.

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

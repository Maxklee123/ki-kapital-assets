# -*- coding: utf-8 -*-
# Inhalt 01.01.2027 (Freitag, Neujahr) - Saeule: JOB-WORKFLOWS
# Kernbefund: Der teuerste Teil der KI-Nutzung ist nicht das Pruefen des
# Ergebnisses, sondern das ERKLAEREN der Aufgabe - und zwar jedes Mal von
# vorn. 72 % der befragten Agenten-Nutzer haben im zurueckliegenden Monat
# mindestens eine Aufgabe doch selbst gemacht, weil das Erklaeren laenger
# gedauert haette als das Tun. Am schwersten uebertragbar ist dabei nicht
# die Anweisung, sondern der Hintergrund: 55 % nennen "warum etwas wichtig
# ist und was schon versucht wurde", 40 % die hausinternen Regeln, 35 % die
# Ausnahmen. Daraus der Workflow "Die Uebergabe-Karte": das Briefing EINMAL
# schreiben, als Textbaustein behalten und jedes Mal oben drueber einsetzen,
# statt es jedes Mal neu zu erzaehlen.
#
# Quelle geprueft an zwei unabhaengigen Wiedergaben der Primaermitteilung
# (Business-Wire-Presseerklaerung auf Yahoo Finance sowie UC Today):
# Supercut, "Briefing AI Agents: We show people, we tell agents",
# Business Wire, 17.11.2026, Barcelona. Befragt wurden 547 berufstaetige
# Erwachsene in den USA und Grossbritannien, die KI-Agenten in ihren
# Arbeitswerkzeugen nutzen; Erhebung vom 21.10. bis 02.11.2026 per
# KI-moderierter Interviews, finanziert von Supercut.
# Entnommene Werte: 72 % haben im zurueckliegenden Monat eine Aufgabe selbst
# erledigt, statt sie zu uebergeben; 44 % brauchen fuenf Minuten oder mehr
# je neuem Auftrag; Median 12 von 40 Wochenstunden fuer Briefen und Pruefen
# (rund 30 %); 45 % brauchen fuers Briefen mehr Zeit als zu Beginn, 47 %
# fuers Pruefen weniger; am schwersten uebertragbar: Hintergrundwissen 55 %,
# Konventionen und Regeln 40 %, Ausnahmen 35 %, visuelle Informationen 35 %;
# 78 % zeigen es einem Kollegen persoenlich, 82 % tippen es einem Agenten,
# 56 % nur getippt, 14 % geben ein Video; 49 % geben eine Aufgabe eher einem
# Agenten als einem Kollegen.
#
# EHRLICHKEIT (Frame 5 von Reel A, dazu Einordnung in jeder laengeren Caption):
# (1) INTERESSENKONFLIKT, der oben steht: Supercut verkauft einen
# Bildschirmrekorder fuer Arbeitskommunikation. Die Studie wurde von Supercut
# finanziert und kommt zu dem Schluss, dass Zeigen besser ist als Tippen -
# also genau zum eigenen Produkt. Das entwertet die Zahlen nicht, es
# verlangt aber, den Befund ohne die Produktaussage zu nehmen.
# (2) Selbstauskunft aus KI-moderierten Interviews, kein Messwert; die
# 12 Stunden sind ein Median aus Schaetzungen der Befragten.
# (3) n = 547, USA und Grossbritannien, und ausschliesslich Menschen, die
# bereits KI-AGENTEN in ihren Arbeitswerkzeugen nutzen - keine deutschen
# Angestellten, keine normalen Chat-Nutzer. Die Groessenordnung ist
# uebertragbar, die Prozentwerte sind es nicht.
# (4) Kein Forschungsinstitut benannt; es gibt keine oeffentliche
# Methodenbeschreibung ueber die Presseerklaerung hinaus.
#
# QUELLEN-ABGRENZUNG: Supercut kommt hier erstmals vor. Zuletzt verwendet
# und hier nicht wiederholt: DIW/SOEP (31.12.), Harris Poll/Workday (30.12.),
# IW Koeln (29.12.), Dillon u.a./Microsoft (28.12.), Shen/Tamkin (27.12.),
# The Leadership Quarterly (26.12.), Stepstone (25.12.), IAB (24.12.),
# AKAD/Buero-Kaizen (23.12.), PwC/HiBob/Randstad (22.12.), ActivTrak
# (21.12.), New York Fed (20.12.), Bain (19.12.), Gallup (14.12.),
# Adecco (11.12.), IU Internationale Hochschule (10.11. - die am 29.12.2026
# erneut durch die Presse gegangene IU-Studie "KI in der Arbeitswelt" ist
# DIESELBE Erhebung vom 31.03.-14.04.2026 und damit kein neuer Datensatz).
# AUSDRUECKLICH GEPRUEFT UND VERWORFEN: Ricoh Europe / Opinion Matters
# ("15 bzw. 16 Stunden Verwaltungsaufwand je Woche") - inhaltlich passend,
# aber Feldzeit November 2025 und damit kein aktueller Datensatz.
#
# WINKEL-ABGRENZUNG: Erstmals geht es um das BRIEFING als eigenen
# Arbeitsschritt, der jedes Mal weggeworfen wird. Getrennt vom 18.12.
# (Pruefen des fertigen Entwurfs - dort nach der Abgabe, hier davor), vom
# 21.12. (Hin- und Herspringen zwischen Aufgabe und KI-Tab), vom 25.12.
# (die KI soll zurueckfragen - dort fragt das Werkzeug, hier liefert der
# Mensch ungefragt den Hintergrund nach), vom 30.12. (Aufraeumen der Daten
# vor der Frage) und vom 31.12. (WELCHE wiederkehrende Aufgabe man waehlt -
# heute: wie man sie EINMAL so uebergibt, dass die Uebergabe bleibt).
# Neue Stellgroesse: das Briefing wird zu einem aufbewahrten Textbaustein
# statt zu einer jedes Mal neu erzaehlten Geschichte.
DATE = "2027-01-01"
PILLAR = "JOB-WORKFLOWS"

NB = "\u00a0"

SRC = ("Supercut, \u201eBriefing AI Agents\u201c, 17.11.2026 \u00b7 "
       "547" + NB + "Agenten-Nutzer, USA/UK")
SRC2 = ("Supercut, 17.11.2026 \u00b7 am schwersten \u00fcbertragbar: "
        "Hintergrundwissen, Regeln, Ausnahmen")
SRC3 = ("vom Anbieter finanziert \u00b7 Selbstauskunft, KI-moderierte Interviews \u00b7 "
        "n=547, nur Agenten-Nutzer in USA/UK")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du hast letzten Monat etwas selbst gemacht, weil Erkl\u00e4ren l\u00e4nger gedauert h\u00e4tte als Tun.",
                "green_text": "Das ist gemessen worden. Es ist der Normalfall, nicht dein Fehler."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Nicht das Pr\u00fcfen kostet die Zeit. Das Erkl\u00e4ren kostet sie.",
                "body": "Befragt wurden **547" + NB + "Berufst\u00e4tige,** die KI-Agenten in ihren Arbeitswerkzeugen nutzen \u2014 danach, wie sie Aufgaben \u00fcbergeben. Nicht, was sie von KI halten.",
                "src": SRC,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "72" + NB + "%",
                "caption": "machten es im letzten Monat doch selbst",
                "body": "Weil das Erkl\u00e4ren l\u00e4nger gedauert h\u00e4tte als die Aufgabe. **44" + NB + "%** brauchen f\u00fcr einen neuen Auftrag **f\u00fcnf Minuten oder mehr.**",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER \u00dcBERRASCHT",
                "headline": "Das Pr\u00fcfen wird leichter. Das Erkl\u00e4ren wird schwerer.",
                "body": "**47" + NB + "%** brauchen fürs Pr\u00fcfen **weniger** Zeit als zu Beginn \u2014 **45" + NB + "%** f\u00fcrs Erkl\u00e4ren **mehr.** Zusammen gehen **12 von 40 Wochenstunden** daf\u00fcr drauf. Der Engpass ist gewandert, und kaum jemand hat ihn mitverschoben.",
                "src": SRC,
                "size": 50}),
    ("text",   {"kick": "WAS DAS HEISST \u2014 UND WAS NICHT",
                "headline": "Die Studie kommt von einem, der Bildschirm-Aufnahmen verkauft.",
                "body": "Sie ist **vom Anbieter finanziert** und endet beim eigenen Produkt. Es ist **Selbstauskunft,** n=547, **USA und UK,** nur Agenten-Nutzer. Die Gr\u00f6\u00dfenordnung ist \u00fcbertragbar \u2014 die Prozentzahlen sind es nicht.",
                "src": SRC3,
                "size": 48}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du erkl\u00e4rst der KI jedes Mal von vorn, was die Aufgabe ist. Jedes Mal.",
                "green_text": "Einem neuen Kollegen w\u00fcrdest du es genau einmal erkl\u00e4ren."}),
    ("text",   {"kick": "DIE L\u00dcCKE",
                "headline": "Ein Kollege lernt dazu. Dein Chatfenster nicht.",
                "body": "Du tippst die Aufgabe, bekommst etwas Halbfertiges, besserst nach \u2014 und n\u00e4chste Woche f\u00e4ngst du bei null an. Die Arbeit, die du hineinsteckst, wird beim Schlie\u00dfen des Fensters **weggeworfen.**",
                "src": SRC,
                "size": 54}),
    ("number", {"kick": "DIE ZAHL",
                "big": "55" + NB + "%",
                "caption": "nennen den Hintergrund als das Schwerste",
                "body": "Nicht die Anweisung \u2014 **warum** etwas wichtig ist und was schon versucht wurde. Dahinter: **40" + NB + "%** die hausinternen Regeln, **35" + NB + "%** die Ausnahmen.",
                "src": SRC2}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Das Briefing einmal schreiben \u2014 und aufheben.",
                "body": "Genau die drei Dinge, die am schwersten r\u00fcberkommen, \u00e4ndern sich fast nie: Hintergrund, Regeln, Ausnahmen. Also geh\u00f6ren sie in einen **Textbaustein,** den du oben drauf setzt, nicht in eine Erz\u00e4hlung, die du jedes Mal neu h\u00e4ltst.",
                "src": SRC2,
                "size": 50}),
    ("steps",  {"kick": "DIE \u00dcBERGABE-KARTE \u2014 4 SCHRITTE",
                "title": "Einmal 15 Minuten \u2014 danach steht es im Auftrag",
                "steps": [
                    "Bedarf abfragen: **\u201e[Aufgabe] kommt bei mir jede Woche wieder. Welche Angaben brauchst du, um sie ohne R\u00fcckfrage richtig zu machen?\u201c**",
                    "Hintergrund nachliefern: **\u201eWof\u00fcr das Ergebnis gebraucht wird, wer es liest, was letztes Mal falsch war: [...]. Was lernst du daraus \u00fcber meinen Ma\u00dfstab?\u201c**",
                    "Regeln festschreiben: **\u201eFeste Regeln: [...]. Drei F\u00e4lle, in denen es anders l\u00e4uft: [...]. Mach daraus eine Pr\u00fcfliste f\u00fcr jedes Mal.\u201c**",
                    "Karte erzeugen: **\u201eFasse alles zu einem Auftragstext zusammen, \u00fcber den ich n\u00e4chstes Mal nur die neuen Daten setze. H\u00f6chstens 15 Zeilen.\u201c**",
                ],
                "src": SRC2}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Am Montag um 9 erkl\u00e4rst du es sonst wieder von vorn.",
                "save_title": "Sicher dir das f\u00fcr Montag, 4. Januar, 9 Uhr",
                "save_sub": "Vier Zeilen, die aus jedem Mal ein einziges Mal machen."}),
]

STORY_1 = ("teaser", {"kick": "FREITAG \u00b7 HEUTE UM 10 UHR",
                      "headline": "72 % haben es im letzten Monat doch selbst gemacht",
                      "body": "Nicht aus Misstrauen \u2014 weil das **Erkl\u00e4ren** l\u00e4nger gedauert h\u00e4tte als die Aufgabe. Befragt wurden **547" + NB + "Berufst\u00e4tige,** die KI-Agenten im Job nutzen. **44" + NB + "%** brauchen f\u00fcr einen neuen Auftrag f\u00fcnf Minuten oder mehr. Um 10 Uhr steht die ganze Zahl, um 14 Uhr die 15 Minuten dagegen.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Wie oft erkl\u00e4rst du der KI dieselbe Aufgabe neu?",
                        "sub": "Tippe die Zahl in die DM \u2014 heute um 20 Uhr kommt die Vorlage dagegen.",
                        "options": ["Jedes Mal von vorn",
                                    "Ich kopiere mir was zusammen",
                                    "Ich habe einen festen Textbaustein"],
                        "badge": "72 % machten es im letzten Monat lieber selbst"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die \u00dcbergabe-Karte",
                  "keyword": "UEBERGABE",
                  "body": "Vier Zeilen f\u00fcr eine Aufgabe, die jede Woche wiederkommt: abfragen, was die KI wissen muss, den Hintergrund nachliefern, Regeln und Ausnahmen festschreiben \u2014 und das Ganze zu einem Auftragstext verdichten, den du ab dann nur noch oben drauf setzt.",
                  "cta": "SCHREIB MIR UEBERGABE"})

Q = ("Quelle: Supercut, \u201eBriefing AI Agents: We show people, we tell agents\u201c, "
     "Presseerkl\u00e4rung \u00fcber Business Wire vom 17.11.2026. Befragt wurden 547 berufst\u00e4tige "
     "Erwachsene in den USA und Gro\u00dfbritannien, die KI-Agenten in ihren Arbeitswerkzeugen "
     "nutzen; Erhebung vom 21.10. bis 02.11.2026. Werte: 72 % haben im zur\u00fcckliegenden Monat "
     "eine Aufgabe selbst erledigt, statt sie zu \u00fcbergeben; 44 % brauchen f\u00fcnf Minuten oder "
     "mehr je neuem Auftrag; Median 12 von 40 Wochenstunden f\u00fcr Briefen und Pr\u00fcfen; "
     "am schwersten \u00fcbertragbar: Hintergrundwissen 55 %, Regeln 40 %, Ausnahmen 35 %.")

E = ("Einordnung: Die Studie wurde von Supercut finanziert \u2014 einem Anbieter von "
     "Bildschirm-Aufnahmen f\u00fcr Arbeitskommunikation \u2014 und kommt zu dem Schluss, dass Zeigen "
     "besser wirkt als Tippen, also zum eigenen Produkt. Die Zahlen beruhen auf Selbstauskunft "
     "in KI-moderierten Interviews, nicht auf Messung; die 12 Stunden sind ein Median aus "
     "Sch\u00e4tzungen. Befragt wurden 547 Personen in den USA und Gro\u00dfbritannien, und "
     "ausschlie\u00dflich solche, die bereits KI-Agenten in ihren Arbeitswerkzeugen einsetzen \u2014 "
     "keine deutschen Angestellten und keine normalen Chat-Nutzer. Die Gr\u00f6\u00dfenordnung ist "
     "\u00fcbertragbar, die Prozentwerte sind es nicht.")

Q_KURZ = ("Quelle: Supercut, \u201eBriefing AI Agents\u201c, Presseerkl\u00e4rung vom 17.11.2026. "
          "547 berufst\u00e4tige Erwachsene in den USA und Gro\u00dfbritannien, die KI-Agenten im Job "
          "nutzen, Erhebung 21.10. bis 02.11.2026. Am schwersten \u00fcbertragbar: "
          "Hintergrundwissen 55 %, Regeln 40 %, Ausnahmen 35 %. Vom Anbieter finanziert, "
          "Selbstauskunft \u2014 die Gr\u00f6\u00dfenordnung ist \u00fcbertragbar, die Prozentwerte nicht.")

TAGS_A = "#kiimjob #produktivitaet #15minutenvorsprung"
TAGS_B = "#kiimjob #prompt #15minutenvorsprung"
TAGS_S = "#kiimjob #15minutenvorsprung"

CAP_1 = """72 Prozent haben im letzten Monat eine Aufgabe doch selbst gemacht. Nicht aus Misstrauen \u2014 weil Erkl\u00e4ren l\u00e4nger gedauert h\u00e4tte als Tun.

Befragt wurden 547 Berufst\u00e4tige, die KI-Agenten in ihren Arbeitswerkzeugen nutzen. Also Menschen, die es eigentlich k\u00f6nnen.

44 Prozent brauchen f\u00fcr einen neuen Auftrag f\u00fcnf Minuten oder mehr. Bei einer Aufgabe, die zehn Minuten dauert, rechnet sich das nie.

Wenn du das kennst: Es ist kein Anf\u00e4ngerfehler. Es ist der Normalfall.

Um 10 Uhr steht die ganze Zahl. Um 14 Uhr die 15 Minuten, mit denen du es genau einmal erkl\u00e4rst.

""" + Q + """

""" + TAGS_S

CAP_2 = """Du hast letzten Monat etwas selbst gemacht, weil Erkl\u00e4ren l\u00e4nger gedauert h\u00e4tte als Tun. Das ist gemessen worden.

Befragt wurden 547 Berufst\u00e4tige, die KI-Agenten in ihren Arbeitswerkzeugen nutzen \u2014 danach, wie sie Aufgaben \u00fcbergeben. Nicht danach, was sie von KI halten.

72 Prozent haben im zur\u00fcckliegenden Monat mindestens eine Aufgabe doch selbst erledigt. 44 Prozent brauchen f\u00fcr einen neuen Auftrag f\u00fcnf Minuten oder mehr.

Der Teil, der \u00fcberrascht: 47 Prozent brauchen f\u00fcrs Pr\u00fcfen des Ergebnisses inzwischen weniger Zeit als am Anfang \u2014 aber 45 Prozent f\u00fcrs Erkl\u00e4ren mehr. Zusammen gehen 12 von 40 Wochenstunden daf\u00fcr drauf.

Der Engpass ist also gewandert: weg vom Ergebnis, hin zur \u00dcbergabe. Die meisten arbeiten noch am alten.

Was das hei\u00dft: Wer KI schneller machen will, muss nicht besser pr\u00fcfen lernen, sondern einmal sauber \u00fcbergeben.

Um 14 Uhr kommen die 15 Minuten daf\u00fcr.

""" + Q + """

""" + E + """

""" + TAGS_A

CAP_3 = """\u00d6ffne das am Montag, 4. Januar um 9 Uhr, bevor du die Aufgabe zum ersten Mal in diesem Jahr erkl\u00e4rst \u2014 dann brauchst du genau diese vier Zeilen.

Du erkl\u00e4rst der KI jedes Mal von vorn, was die Aufgabe ist. Einem neuen Kollegen w\u00fcrdest du es genau einmal erkl\u00e4ren. Der Unterschied: Der Kollege lernt dazu, dein Chatfenster nicht.

Was am schwersten r\u00fcberkommt, ist dabei nicht die Anweisung. 55 Prozent der Befragten nennen den Hintergrund \u2014 warum etwas wichtig ist und was schon versucht wurde. Dahinter: 40 Prozent die hausinternen Regeln, 35 Prozent die Ausnahmen.

Und genau diese drei Dinge \u00e4ndern sich fast nie. Sie geh\u00f6ren deshalb in einen Textbaustein, nicht in eine Erz\u00e4hlung.

Die \u00dcbergabe-Karte, vier Schritte:

1. Bedarf abfragen: \u201e[Aufgabe] kommt bei mir jede Woche wieder. Welche Angaben brauchst du, um sie ohne R\u00fcckfrage richtig zu machen?\u201c

2. Hintergrund nachliefern: \u201eWof\u00fcr das Ergebnis gebraucht wird, wer es liest, was letztes Mal falsch war: [...]. Was lernst du daraus \u00fcber meinen Ma\u00dfstab?\u201c

3. Regeln festschreiben: \u201eFeste Regeln: [...]. Drei F\u00e4lle, in denen es anders l\u00e4uft: [...]. Mach daraus eine Pr\u00fcfliste f\u00fcr jedes Mal.\u201c

4. Karte erzeugen: \u201eFasse alles zu einem Auftragstext zusammen, \u00fcber den ich n\u00e4chstes Mal nur die neuen Daten setze. H\u00f6chstens 15 Zeilen.\u201c

Schritt 2 ist der wichtige. Ohne ihn bekommst du etwas, das formal richtig ist und trotzdem am Zweck vorbeigeht \u2014 und schreibst es wieder selbst.

""" + Q_KURZ + """

""" + TAGS_B

CAP_4 = """Wie oft erkl\u00e4rst du der KI dieselbe Aufgabe neu?

1 \u2014 Jedes Mal von vorn
2 \u2014 Ich kopiere mir was zusammen
3 \u2014 Ich habe einen festen Textbaustein

Tippe die Zahl in die DM. Heute um 20 Uhr schicke ich dir die Vorlage dagegen.

Hintergrund: 72 Prozent der befragten Agenten-Nutzer haben im zur\u00fcckliegenden Monat eine Aufgabe doch selbst gemacht, weil das Erkl\u00e4ren l\u00e4nger gedauert h\u00e4tte. 44 Prozent brauchen f\u00fcnf Minuten oder mehr je neuem Auftrag.

Wer bei 1 steht, macht nichts falsch. Er zahlt die Erkl\u00e4rung nur jede Woche noch einmal.

""" + TAGS_S

CAP_5 = """Schreib mir UEBERGABE und du bekommst die Vorlage in die DM.

Vier Zeilen f\u00fcr eine Aufgabe, die jede Woche wiederkommt: erst abfragen, was die KI \u00fcberhaupt von dir wissen muss. Dann den Hintergrund nachliefern \u2014 wof\u00fcr das Ergebnis gebraucht wird und was beim letzten Mal falsch war. Dann Regeln und Ausnahmen festschreiben. Und am Ende das Ganze zu einem Auftragstext verdichten, den du ab dann nur noch oben drauf setzt.

Der Gedanke dahinter: Am schwersten zu \u00fcbergeben ist nicht die Anweisung, sondern der Hintergrund \u2014 55 Prozent der Befragten nennen genau den. Regeln 40 Prozent, Ausnahmen 35 Prozent. Alle drei \u00e4ndern sich fast nie.

Einmal aufschreiben schl\u00e4gt also zw\u00f6lfmal erz\u00e4hlen.

Am Montag um 9 brauchst du sie. Bis dahin hast du die vier Zeilen.

Schreib UEBERGABE.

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

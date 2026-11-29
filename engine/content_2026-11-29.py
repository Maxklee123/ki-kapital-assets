# -*- coding: utf-8 -*-
# Inhalt 29.11.2026 (Sonntag) - Saeule: AENGSTE ENTKRAEFTEN
# Kernbefund: 29,1 % der beruflich KI-Nutzenden in Deutschland arbeiten mit
# Tools, die der Arbeitgeber nie bereitgestellt hat ("Schatten-KI"). Der
# counterintuitive Teil: am haeufigsten sind es NICHT Regelbrecher am Rand,
# sondern Beschaeftigte, deren Arbeitgeber KI-Kompetenz ausdruecklich foerdert
# (44,5 % gegen 21,3 % ohne jede Foerderung, multivariat +19,9 Prozentpunkte).
# Entkraeftete Angst: "Bei KI haenge ich hinter meinem Betrieb zurueck" /
# "Wer KI nutzt, macht etwas Unerlaubtes." Umgekehrt: die Beschaeftigten sind
# schneller als die Betriebe, die Luecke ist eine Bereitstellungs-, keine
# Kompetenzluecke.
# Quelle geprueft: IW Koeln, IW-Kurzbericht Nr. 63/2026, "Schatten-KI:
# Beschaeftigte sind schneller als ihre Betriebe", Barbara Engels / Andrea
# Hammermann, 19.09.2026, DOI 10.67087/19.21441. PDF direkt gelesen.
# Gegengeprueft bei Haufe (24.11.2026): alle sechs verwendeten Prozentwerte
# (29,1 / 38,4 / 20,7 / 34,6 / 33,5-25,5 / 44,5-21,3) wortgleich bestaetigt.
# EHRLICHKEIT: Selbstauskunft, keine Systemdaten; Querschnitt, keine
# Wirkrichtung (sagen die Autorinnen selbst); "nicht bereitgestellt" ist nicht
# gleich heimlich oder verboten; die 29,1 % gelten unter KI-Nutzenden, nicht
# unter allen Beschaeftigten. Steht so in src-Zeile und Caption.
# Abgrenzung zu den Vortagen: 28.11. HiBob-Raster (Befoerderung), 27.11.
# Beschluss-Zeile, 26.11. Epoch/Ipsos Aufgabenwechsel, 22.11. Fed-Boston
# Stoppuhr-Probe, 19.11. Goldman Arbeitsmarkt, 15.11. IAB. Heute erstmals:
# EINGABESEITE statt Ausgabeseite - was darf ueberhaupt in die KI hinein.
DATE = "2026-11-29"
PILLAR = "AENGSTE ENTKRAEFTEN"

NB = " "  # geschuetztes Leerzeichen haelt Zahl und Einheit zusammen

SRC = ("IW Köln, Kurzbericht 63/2026 „Schatten-KI“ · 19.09.2026 · "
       "n" + NB + "=" + NB + "2.793 beruflich KI-Nutzende")
SRC2 = ("IW-Beschäftigtenbefragung 2026 · Feld März/April 2026, knapp 5.000 "
        "Befragte · Selbstauskunft, Querschnitt")

TAKT = [0.7, 1.3, 3.4, 3.5, 3.5, 3.6]

# ---------------------------------------------------------------- REEL A 10:00
REEL_A = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du denkst, bei KI hängst du hinter deinem Betrieb.",
                "green_text": "Es ist genau umgekehrt."}),
    ("text",   {"kick": "DER DENKFEHLER",
                "headline": "Die Lücke ist keine Kompetenzlücke.",
                "body": "Sie ist eine **Bereitstellungslücke.** Die Tools sind längst bei den Leuten — bevor sie im Betrieb angekommen sind.",
                "src": SRC}),
    ("number", {"kick": "DIE ZAHL",
                "big": "29,1" + NB + "%",
                "caption": "nutzen nicht bereitgestellte KI-Tools",
                "body": "So viele der beruflich KI-Nutzenden in Deutschland nutzen KI, die ihr **Arbeitgeber nie bereitgestellt** hat. Knapp drei von zehn.",
                "src": SRC}),
    ("text",   {"kick": "UND JETZT DER TEIL, DER ÜBERRASCHT",
                "headline": "Das sind nicht die Regelbrecher am Rand.",
                "body": "Wo der Arbeitgeber KI-Kompetenz ausdrücklich **fördert**, sind es **44,5" + NB + "%.** Wo er nichts tut, nur 21,3" + NB + "%. Die Neugier wächst da, wo sie erlaubt ist.",
                "src": SRC}),
    ("text",   {"kick": "WER SCHON VORNE LÄUFT",
                "headline": "Niemand in dieser Zahl hat auf eine Freigabe gewartet.",
                "body": "Unter 30: **38,4" + NB + "%.** Über 55: 20,7" + NB + "%. Kleiner Betrieb: 33,5" + NB + "%, Konzern: 25,5" + NB + "%. Führungskräfte: 34,6" + NB + "%. Es ist keine Randgruppe.",
                "src": SRC2}),
    ("cta",    {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "statement": "Jeden Tag ein Workflow, der im Job sichtbar wird.",
                "cta": "FOLGEN"}),
]

# ---------------------------------------------------------------- REEL B 14:00
REEL_B = [
    ("hook",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "white_text": "Du traust dich nicht, echte Arbeit in die KI zu geben.",
                "green_text": "Mit einer Regel musst du das auch nicht."}),
    ("text",   {"kick": "DIE LÜCKE",
                "headline": "Niemand sagt dir, was rein darf. Also lässt du es ganz.",
                "body": "Heikel ist selten das Tool. Heikel ist der **Inhalt.** Ohne eigene Eingaberegel bleiben nur zwei Wege: alles reinwerfen oder gar nichts.",
                "src": SRC}),
    ("number", {"kick": "DIE ZAHL",
                "big": "44,5" + NB + "%",
                "caption": "nutzen KI außerhalb der Firmen-Tools",
                "body": "Dort, wo der Arbeitgeber KI-Kompetenz **fördert**, arbeiten 44,5" + NB + "% mit nicht bereitgestellten Tools — gegen 21,3" + NB + "% ohne Förderung. Die Regeln hinken der Nutzung hinterher. Überall.",
                "src": SRC}),
    ("text",   {"kick": "DIE MECHANIK",
                "headline": "Du brauchst keine Firmenrichtlinie. Du brauchst Platzhalter.",
                "body": "Namen, Beträge, Kundennummern raus — **Platzhalter rein.** Die Aufgabe bleibt dieselbe, der Inhalt wird harmlos. Die Liste dafür baust du **einmal.**",
                "src": SRC}),
    ("steps",  {"kick": "DIE EINGABEREGEL — 4 SCHRITTE",
                "title": "Einmal bauen, danach jeden Montag benutzen",
                "steps": [
                    "Eigene Liste: **„Ich arbeite in [Rolle] und bearbeite regelmäßig [Dokumententyp]. Nenne die typischen Angaben darin, die personenbezogen oder vertraulich sind — je mit einem Platzhalter-Vorschlag.“**",
                    "Findbar machen: **„Schreib dazu eine Suchliste: woran erkenne ich jede Angabe im Text – Format, Schlüsselwort, Muster – damit ich sie in zwei Minuten per Suchfunktion finde?“**",
                    "Entschärft arbeiten: **„Hier ist mein Text mit Platzhaltern. Aufgabe: [...]. Frag nach, falls ein Platzhalter inhaltlich nötig wäre.“**",
                    "Zurücksetzen: **„Liste am Ende alle Stellen im Ergebnis auf, an denen ich die echten Angaben wieder einsetzen muss.“**",
                ],
                "src": SRC}),
    ("save",   {"kick": "DER 15-MINUTEN-VORSPRUNG",
                "headline": "Du brauchst das am Montag, nicht jetzt.",
                "save_title": "Sicher dir das für Montag, 9 Uhr",
                "save_sub": "Wenn die erste echte Datei vor dir liegt."}),
]

# ---------------------------------------------------------------- STORIES
STORY_1 = ("teaser", {"kick": "SONNTAG · HEUTE UM 10 UHR",
                      "headline": "Knapp 3 von 10 arbeiten mit KI, die keiner freigegeben hat",
                      "body": "**29,1" + NB + "%** der beruflich KI-Nutzenden in Deutschland benutzen Tools, die ihr Arbeitgeber nie bereitgestellt hat. Die unbequeme zweite Zahl: am häufigsten sind es die, deren Betrieb KI ausdrücklich **fördert.** Um 10 Uhr steht, was das für dich heißt.",
                      "src": SRC})

STORY_4 = ("question", {"kick": "EINE FRAGE",
                        "headline": "Hat dein Betrieb schriftliche Regeln für KI?",
                        "sub": "Tippe die Zahl in die DM — heute Abend schicke ich dir die Vorlage dazu.",
                        "options": ["Ja, schriftlich und allen bekannt",
                                    "Es wird geredet, aber nichts steht fest",
                                    "Keine Ahnung — ich frage lieber nicht"],
                        "badge": "29,1 % nutzen KI ohne Freigabe"})

STORY_5 = ("dm", {"kick": "VORLAGE PER DM",
                  "headline": "Die Eingaberegel",
                  "keyword": "SCHLEUSE",
                  "body": "Vier Zeilen, mit denen du einmal festlegst, was bei dir nie in eine KI kopiert wird — und danach echte Arbeit reingeben kannst.",
                  "cta": "SCHREIB MIR SCHLEUSE"})

# ---------------------------------------------------------------- CAPTIONS
Q = """Quelle: Institut der deutschen Wirtschaft (IW) Köln, IW-Kurzbericht Nr. 63/2026, „Schatten-KI: Beschäftigte sind schneller als ihre Betriebe“, Barbara Engels und Andrea Hammermann, veröffentlicht am 19.09.2026. Grundlage: IW-Beschäftigtenbefragung 2026, Feldzeit März/April 2026, knapp 5.000 Beschäftigte in Deutschland, gewichtet; die Schatten-KI-Werte beruhen auf n = 2.793 beruflich KI-Nutzenden. Gegengeprüft bei Haufe am 24.11.2026."""

E = """Einordnung: Selbstauskunft, keine Systemdaten. Querschnitt — der Zusammenhang zwischen Arbeitgeber-Förderung und Nutzung nicht bereitgestellter Tools ist robust, aber keine Ursache; die Autorinnen sagen das ausdrücklich. „Nicht bereitgestellt“ heißt nicht automatisch heimlich oder verboten, sondern außerhalb der betrieblichen Kontrolle. Und die 29,1 Prozent gelten unter denen, die KI beruflich nutzen — nicht unter allen Beschäftigten."""

CAP_1 = """Knapp 3 von 10 arbeiten mit KI, die ihr Arbeitgeber nie freigegeben hat.

Genau 29,1 Prozent — unter den Beschäftigten in Deutschland, die KI beruflich nutzen.

Die unbequemere Zahl ist die zweite: Am häufigsten sind es nicht die Regelbrecher am Rand, sondern die, deren Betrieb KI-Kompetenz ausdrücklich fördert.

Um 10 Uhr steht im Reel, was das für dich heißt.

Quelle: IW Köln, IW-Kurzbericht Nr. 63/2026, „Schatten-KI“, 19.09.2026. IW-Beschäftigtenbefragung 2026, Feld März/April 2026, n = 2.793 beruflich KI-Nutzende. Selbstauskunft.

#kiimjob #zukunftsangst #15minutenvorsprung"""

CAP_2 = """Du denkst, bei KI hängst du hinter deinem Betrieb zurück. Es ist genau umgekehrt.

Das Institut der deutschen Wirtschaft hat im März und April 2026 knapp 5.000 Beschäftigte in Deutschland befragt. Unter denen, die KI beruflich nutzen, sagen 29,1 Prozent: Ich arbeite mit Tools, die mein Arbeitgeber nicht bereitgestellt hat.

Knapp drei von zehn — quer durch alle Branchen.

Der Titel der Studie sagt den Rest: Beschäftigte sind schneller als ihre Betriebe. Die Lücke, die du spürst, ist keine Kompetenzlücke. Sie ist eine Bereitstellungslücke.

Und dann kommt die Zahl, die das Bild vom heimlichen Regelbrecher zerlegt. Wo der Arbeitgeber KI-Kompetenz ausdrücklich fördert, arbeiten 44,5 Prozent mit nicht bereitgestellten Tools. Wo es gar keine Förderung gibt, nur 21,3 Prozent. Mehr als doppelt so viele — auch nach Herausrechnen von Alter, Bildung, Führungsverantwortung und Betriebsgröße.

Neugier wächst also da, wo sie erlaubt ist. Nicht im Verborgenen.

Wie breit das längst ist, zeigen die übrigen Werte: unter 30 Jahren 38,4 Prozent, über 55 noch 20,7 Prozent. Kleine Betriebe 33,5 Prozent, Unternehmen ab 250 Beschäftigten 25,5 Prozent. Führungskräfte 34,6 Prozent.

Keine dieser Gruppen hat auf eine Freigabe gewartet. Das ist die Entwarnung — und der unangenehme Teil: Wenn alle schon loslaufen, ist Abwarten die einzige Entscheidung, die dich zurückwirft.

Um 14 Uhr kommt die Regel, mit der du echte Arbeit in eine KI geben kannst.

Quelle: IW Köln, IW-Kurzbericht Nr. 63/2026, „Schatten-KI: Beschäftigte sind schneller als ihre Betriebe“, Barbara Engels und Andrea Hammermann, 19.09.2026. IW-Beschäftigtenbefragung 2026, Feld März/April 2026, knapp 5.000 Beschäftigte, gewichtet; Schatten-KI-Werte auf Basis n = 2.793 KI-Nutzende. Gegengeprüft bei Haufe, 24.11.2026.

Einordnung: Selbstauskunft, keine Systemdaten. Querschnitt — der Zusammenhang ist robust, aber keine Ursache; das sagen die Autorinnen selbst. „Nicht bereitgestellt“ heißt nicht heimlich oder verboten, sondern außerhalb der betrieblichen Kontrolle. Die 29,1 Prozent gelten unter KI-Nutzenden, nicht unter allen Beschäftigten.

Folgen für einen Workflow pro Tag.

#kiimjob #zukunftsangst #15minutenvorsprung"""

CAP_3 = """Öffne das am Montag um 9, wenn die erste echte Datei vor dir liegt — dann brauchst du genau diese vier Zeilen.

Du traust dich nicht, echte Arbeit in die KI zu geben. Mit einer Regel musst du das auch nicht.

Heikel ist selten das Tool. Heikel ist der Inhalt: der Kundenname, der Betrag, die Personalnummer. Und weil dir niemand sagt, was rein darf, bleiben nur zwei Wege — alles reinwerfen oder gar nichts. Beides ist schlecht.

Dass die Regeln hinterherhinken, ist kein Einzelfall. Wo Arbeitgeber KI-Kompetenz fördern, arbeiten 44,5 Prozent mit Tools, die der Betrieb nicht bereitgestellt hat — ohne Förderung 21,3 Prozent. Die Nutzung ist schneller als jede Richtlinie.

Also baust du deine eigene. Einmal, in einer Viertelstunde:

1. "Ich arbeite in [Rolle] und bearbeite regelmäßig [Dokumententyp]. Nenne die typischen Angaben darin, die personenbezogen oder vertraulich sind — je mit einem Platzhalter-Vorschlag."
2. "Schreib dazu eine Suchliste: woran erkenne ich jede Angabe im Text – Format, Schlüsselwort, Muster – damit ich sie in zwei Minuten per Suchfunktion finde?"
3. "Hier ist mein Text mit Platzhaltern. Aufgabe: [...]. Frag nach, falls ein Platzhalter inhaltlich nötig wäre."
4. "Liste am Ende alle Stellen im Ergebnis auf, an denen ich die echten Angaben wieder einsetzen muss."

Zeile 2 ist der Kern. Eine Liste, die du nicht findest, benutzt du nicht — deshalb lässt du dir zu jeder Angabe sagen, woran du sie im Text erkennst. Danach ist Entschärfen eine Suchfunktion, keine Konzentrationsleistung.

Zeile 3 ist der Punkt, an dem die Angst aufhört: Was du reingibst, enthält keine echten Daten mehr. Die Aufgabe bleibt dieselbe.

Einmal gebaut, gilt die Liste für jede Datei, die danach kommt.

Quelle: IW Köln, IW-Kurzbericht Nr. 63/2026, „Schatten-KI“, Engels/Hammermann, 19.09.2026. IW-Beschäftigtenbefragung 2026, Feld März/April 2026, n = 2.793 beruflich KI-Nutzende.

Einordnung: Selbstauskunft, Querschnitt ohne Nachweis einer Ursache. Ersetzt keine Rechtsberatung und keine Richtlinie deines Betriebs — frag im Zweifel nach, was dort gilt.

#kiimjob #prompt #15minutenvorsprung"""

CAP_4 = """Hat dein Betrieb schriftliche Regeln für KI?

1 Ja, schriftlich und allen bekannt
2 Es wird geredet, aber nichts steht fest
3 Keine Ahnung — ich frage lieber nicht

Tippe die Zahl in die DM — heute Abend schicke ich dir die Vorlage dazu.

29,1 Prozent der beruflich KI-Nutzenden in Deutschland arbeiten mit Tools, die ihr Arbeitgeber nicht bereitgestellt hat. Die Nutzung ist schneller als die Regeln — fast überall.

#kiimjob #zukunftsangst #15minutenvorsprung"""

CAP_5 = """Die Eingaberegel als fertige Vorlage.

Vier Zeilen, mit denen du einmal festlegst, was bei dir nie in eine KI kopiert wird — und mit denen du danach echte Arbeit reingeben kannst, ohne dass dir unwohl wird.

Namen, Beträge, Kundennummern raus, Platzhalter rein. Die Aufgabe bleibt dieselbe, der Inhalt wird harmlos.

Dauert einmal eine Viertelstunde und gilt danach für jede Datei.

Schreib mir SCHLEUSE als DM, dann schicke ich sie dir.

#kiimjob #prompt #15minutenvorsprung"""

SLOTS = {
    "1": {"time": "09:00", "format": "Story",  "frames": [STORY_1], "caption": CAP_1},
    "2": {"time": "10:00", "format": "Reel A", "frames": REEL_A,    "caption": CAP_2},
    "3": {"time": "14:00", "format": "Reel B", "frames": REEL_B,    "caption": CAP_3},
    "4": {"time": "15:00", "format": "Story",  "frames": [STORY_4], "caption": CAP_4},
    "5": {"time": "20:00", "format": "Story",  "frames": [STORY_5], "caption": CAP_5},
}

for _s, _v in SLOTS.items():
    assert len(_v["caption"]) <= 2200, ("Caption slot-%s zu lang: %d" % (_s, len(_v["caption"])))

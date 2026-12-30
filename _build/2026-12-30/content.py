# -*- coding: utf-8 -*-
DATUM = "2026-12-30"
DATUM_DE = "30.12.2026"
SAEULE = "Job-Workflows (Mittwoch)"
THEMA = "Die Copy-Paste-Stunden - der Auftrag, der drei Exporte in eine saubere Tabelle zwingt"
QUELLE_KURZ = "Harris Poll / Workday 2026"
QUELLE_LANG = ("Quelle: Harris Poll im Auftrag von Workday, \u201eThe Copy/Paste Economy\u201c, "
               "6.100 Besch\u00e4ftigte aus Finanzen, HR, IT und Operations (davon 200 aus Deutschland), "
               "Befragung 2. bis 24. M\u00e4rz 2026. Die Stichprobe umfasst nur KI-Nutzende in "
               "Organisationen ab 500 Mitarbeitenden.")
SRC_BAR = "HARRIS POLL / WORKDAY 2026 \u00b7 N=6.100"
HASHTAGS = "#kiimjob #promptvorlage #15minutenvorsprung"
HASHTAGS_STORY = "#kiimjob #15minutenvorsprung"

# ---------------------------------------------------------------- REEL A
REEL_A = [
 {"t":"hook","kicker":"DER 15-MINUTEN-VORSPRUNG","title":"DU WARST *BESCHAEFTIGT*.",
  "sub":"Und trotzdem nichts fertig geworden.","slot":"reelA"},
 {"t":"lines","kicker":"DER GRUND","h1":"Es liegt nicht an deinem Tempo.",
  "lead":"Es liegt an dem, was <b>zwischen</b> deinen Aufgaben passiert."},
 {"t":"bignum","big":"7","unit":"STUNDEN","label":"PRO WOCHE \u2014 JEDER F\u00dcNFTE BESCH\u00c4FTIGTE",
  "lead":"So viel Zeit geht daf\u00fcr drauf, Informationen <b>zwischen Systemen zu verschieben "
         "und umzuformatieren</b>. Nicht f\u00fcr die Arbeit. F\u00fcr den Transport.","src":SRC_BAR},
 {"t":"lines","kicker":"SO SIEHT DAS AUS","h1":"Kopieren. Einf\u00fcgen. Nachsortieren.",
  "lead":"Export aus System A. Export aus System B. Spalten angleichen, Datumsformat "
         "korrigieren, Dubletten suchen \u2014 und erst dann f\u00e4ngt das Denken an."},
 {"t":"stats","kicker":"UND DESHALB","h2":"Der Tag ist voll, das Ergebnis d\u00fcnn.",
  "rows":[("Deutschland: 7+ Stunden pro Woche","22\u00a0%"),
          ("Viel Betrieb, wenig Fortschritt","78\u00a0%"),
          ("Entscheidungen verz\u00f6gert","66\u00a0%")],"src":SRC_BAR},
 {"t":"cta","kicker":"MEINE EINORDNUNG","h1":"Wer diese Stunden zur\u00fcckholt, arbeitet nicht schneller \u2014 er arbeitet sichtbar.",
  "cta":"FOLGEN","ctasub":"Ein Workflow pro Tag."},
]

# ---------------------------------------------------------------- REEL B
REEL_B = [
 {"t":"hook","kicker":"DER 15-MINUTEN-VORSPRUNG","title":"DU SORTIERST *VON HAND*.",
  "sub":"Drei Exporte, eine Tabelle. Jeden Monat.","slot":"reelB"},
 {"t":"lines","kicker":"DER DENKFEHLER","h1":"Du r\u00e4umst auf, bevor du fragst.",
  "lead":"Genau das ist der Schritt, den du <b>abgeben</b> kannst."},
 {"t":"bignum","big":"7","unit":"STUNDEN","label":"PRO WOCHE \u2014 JEDER F\u00dcNFTE BESCH\u00c4FTIGTE",
  "lead":"Verschieben und Umformatieren von Informationen zwischen Systemen. "
         "In Deutschland sagen das <b>22 Prozent</b>.","src":SRC_BAR},
 {"t":"lines","kicker":"DIE REGEL","h1":"Roh \u00fcbergeben. Zielstruktur ansagen.",
  "lead":"Nicht vorsortieren, nicht sch\u00f6nmachen. Du kippst alles unver\u00e4ndert rein "
         "und sagst, wie das Ergebnis aussehen soll."},
 {"t":"rows","kicker":"DER AUFTRAG \u00b7 4 ZEILEN","h2":"So \u00fcbergibst du drei Exporte",
  "rows":[("Hier sind <b>drei Exporte aus verschiedenen Systemen</b>, unver\u00e4ndert eingef\u00fcgt. "
           "\u00c4ndere nichts, ohne es zu melden."),
          ("Bau daraus <b>eine Tabelle</b> mit diesen Spalten: [Spalten]. Datum als TT.MM.JJJJ, "
           "Betr\u00e4ge in Euro mit zwei Stellen."),
          ("Wo zwei Quellen sich <b>widersprechen</b>: beide Werte nebeneinander zeigen und "
           "markieren. Nicht raten, nicht gl\u00e4tten."),
          ("Gib mir am Ende eine <b>Pr\u00fcfliste</b>: was du zusammengef\u00fchrt hast, was fehlt, "
           "was ich gegenlesen muss.")]},
 {"t":"save","kicker":"F\u00dcR DEN N\u00c4CHSTEN MONATSABSCHLUSS","h1":"Sicher dir das f\u00fcr Montag, 9 Uhr.",
  "ctasub":"Dann liegen die Exporte vor dir."},
]

# ---------------------------------------------------------------- STORIES
STORY1 = {"kicker":"STUDIE \u00b7 "+DATUM_DE,"title":"*7 STUNDEN* PRO WOCHE",
          "sub":"Nicht f\u00fcr die Arbeit. F\u00fcr den Transport.","src":SRC_BAR,
          "foot":"10:00 UHR IM REEL \u2192"}
STORY2 = {"kicker":"KURZE FRAGE","title":"WIE VIEL GEHT *BEI DIR* DRAUF?",
          "sub":"A = unter 2 Stunden.  B = mehr als 5.","src":"",
          "foot":"ANTWORTE MIT A ODER B \u2192"}
STORY3 = {"kicker":"PROMPT-VORLAGE","title":"SCHREIB MIR *ABGLEICH*",
          "sub":"Die 4 Zeilen kommen in die DM.","src":"",
          "foot":"DM \u00b7 STICHWORT ABGLEICH \u2192"}

CAP_STORY1 = f"""7 Stunden pro Woche.

So viel Zeit verliert jeder f\u00fcnfte Besch\u00e4ftigte damit, Informationen zwischen Systemen zu verschieben und umzuformatieren. In Deutschland sagen das 22 Prozent.

Das ist keine Arbeit. Das ist Transport.

Um 10 Uhr im Reel: warum der volle Tag nichts mit deinem Tempo zu tun hat.

{QUELLE_LANG}

{HASHTAGS_STORY}"""

CAP_REEL_A = f"""Du warst den ganzen Dezember besch\u00e4ftigt. Fertig geworden ist wenig.

Das liegt nicht an deinem Tempo. Es liegt an dem, was zwischen deinen Aufgaben passiert: Export aus dem einen System, Export aus dem anderen, Spalten angleichen, Datumsformat korrigieren, Dubletten suchen.

Jeder f\u00fcnfte Besch\u00e4ftigte verliert damit mehr als 7 Stunden pro Woche \u2014 fast einen ganzen Arbeitstag, der nur aus Verschieben und Umformatieren besteht. In Deutschland sagen das 22 Prozent.

Dazu passt der Rest der Befragung: 78 Prozent kennen Tage, an denen sie viel zu tun hatten und trotzdem nicht vorangekommen sind. Bei 66 Prozent verz\u00f6gern sich Entscheidungen, weil Informationen unklar oder verstreut sind.

Wer diese Stunden zur\u00fcckholt, arbeitet nicht schneller. Er arbeitet sichtbar \u2014 weil zum ersten Mal Zeit f\u00fcr das Ergebnis bleibt statt f\u00fcr den Transport dorthin.

Um 14 Uhr zeige ich den Auftrag, mit dem du drei Exporte in eine saubere Tabelle zwingst.

{QUELLE_LANG}

{HASHTAGS}"""

CAP_REEL_B = f"""\u00d6ffne das am Montag um 9 \u2014 dann liegen die Exporte vor dir und du brauchst genau diese vier Zeilen.

Du r\u00e4umst auf, bevor du fragst. Genau das ist der Schritt, den du abgeben kannst.

Jeder f\u00fcnfte Besch\u00e4ftigte verliert mehr als 7 Stunden pro Woche mit Verschieben und Umformatieren zwischen Systemen. In Deutschland sind es 22 Prozent. Der Grund ist fast nie fehlende Technik, sondern dass niemand dem Werkzeug sagt, wie das Ergebnis aussehen soll.

Also kippst du alles roh rein und gibst die Zielstruktur vor \u2014 vier Zeilen, jedes Mal dieselben:

1. "Hier sind drei Exporte aus verschiedenen Systemen, unver\u00e4ndert eingef\u00fcgt. \u00c4ndere nichts, ohne es zu melden."

2. "Bau daraus eine Tabelle mit diesen Spalten: [deine Spalten]. Datum als TT.MM.JJJJ, Betr\u00e4ge in Euro mit zwei Stellen."

3. "Wo zwei Quellen sich widersprechen: zeig beide Werte nebeneinander und markiere sie. Nicht raten, nicht gl\u00e4tten."

4. "Gib mir am Ende eine Pr\u00fcfliste: was du zusammengef\u00fchrt hast, was fehlt, was ich gegenlesen muss."

Zeile 3 ist die wichtige. Ohne sie bekommst du eine Tabelle, die sauber aussieht und an zwei Stellen geraten ist.

Aufwand beim ersten Mal: 15 Minuten. Danach kopierst du die vier Zeilen vor jeden Abschluss.

{QUELLE_LANG}

{HASHTAGS}"""

CAP_STORY2 = f"""Wie viele Stunden gehen bei dir pro Woche f\u00fcrs Umformatieren drauf?

A = unter 2 Stunden. B = mehr als 5.

Antworte auf diese Story mit A oder B. Im Schnitt verliert jeder f\u00fcnfte Besch\u00e4ftigte mehr als 7 Stunden \u2014 die meisten halten das f\u00fcr normale Arbeit.

{HASHTAGS_STORY}"""

CAP_STORY3 = f"""Schreib mir ABGLEICH und du bekommst die vier Zeilen in die DM.

Sie zwingen drei Exporte aus verschiedenen Systemen in eine saubere Tabelle: roh \u00fcbergeben, Zielstruktur ansagen, Widerspr\u00fcche markieren lassen statt still gl\u00e4tten, Pr\u00fcfliste anfordern.

Jeder f\u00fcnfte Besch\u00e4ftigte verliert \u00fcber 7 Stunden pro Woche mit genau dieser Handarbeit.

Schreib ABGLEICH.

{HASHTAGS_STORY}"""

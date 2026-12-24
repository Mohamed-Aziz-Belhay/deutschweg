"""B1.1: first half of B1. The final test is internal, not an official telc exam."""
from .dsl import grammars, mock, speakings, texts, writings
from .helpers import vocab

GRAMMAR = grammars("b1g", 1, [
 ("Le prétérit des verbes", "Simple past", "Récit écrit : verbes faibles -te (machte), forts avec changement de voyelle (ging, kam, sah).", "Written narrative: weak verbs take -te (machte), strong verbs change vowel (ging, kam, sah).", "Er ging nach Hause. / Sie arbeitete viel.",
  ["Er ___ um acht Uhr. | kam | kommte | gekommen", "Sie ___ den ganzen Tag. | arbeitete | arbeitet gehabt | arbeitte", "Wir ___ den Film. | sahen | sehten | gesehen"]),
 ("Le plus-que-parfait et nachdem", "Past perfect and nachdem", "nachdem + plus-que-parfait (hatte/war + participe), puis prétérit.", "nachdem + past perfect (hatte/war + participle), then simple past.", "Nachdem er gegessen hatte, ging er.",
  ["Nachdem ich gefrühstückt ___, fuhr ich los. | hatte | habe | war", "Nachdem sie angekommen ___, rief sie an. | war | hatte | ist", "___ er das Buch gelesen hatte, gab er es zurück. | Nachdem | Bevor | Während"]),
 ("Les propositions relatives", "Relative clauses", "Le pronom prend le genre du nom et le cas de sa fonction : der, die, das, den, dem.", "The pronoun takes the noun's gender and its case in the clause: der, die, das, den, dem.", "Der Mann, der dort steht. / Die Frau, der ich helfe.",
  ["Das ist der Kollege, ___ ich gestern getroffen habe. | den | der | dem", "Die Wohnung, ___ sehr hell ist, ist frei. | die | der | das", "Das Kind, ___ ich helfe, ist klein. | dem | das | den"]),
 ("obwohl et trotzdem", "obwohl and trotzdem", "obwohl : subordonnée (verbe à la fin). trotzdem : phrase principale (verbe juste après).", "obwohl: subordinate clause (verb last). trotzdem: main clause (verb next).", "Obwohl er krank ist, arbeitet er. / Er ist krank, trotzdem arbeitet er.",
  ["___ es regnet, joggt sie. | Obwohl | Trotzdem | Weil", "Es regnet, ___ joggt sie. | trotzdem | obwohl | weil", "Obwohl er wenig Zeit ___, hilft er. | hat | haben | habe"]),
 ("Le futur avec werden", "Future with werden", "werden + infinitif : projet, promesse ou supposition.", "werden + infinitive: plan, promise or guess.", "Ich werde dich anrufen.",
  ["Nächstes Jahr ___ ich studieren. | werde | wurde | bin", "Er wird bald ___. | kommen | kommt | gekommen", "Du ___ das schaffen! | wirst | wird | wirdst"]),
 ("Le génitif et wegen, trotz", "Genitive with wegen, trotz", "des/eines + -s au masculin et neutre ; der/einer au féminin.", "des/eines + -s for masculine and neuter; der/einer for feminine.", "wegen des Wetters / trotz der Arbeit",
  ["wegen ___ Regens | des | dem | den", "trotz ___ Verspätung | der | des | dem", "das Auto meines ___ | Vaters | Vater | Vatern"]),
 ("Le passif au présent", "Present passive", "werden + participe II : l'action compte plus que l'auteur.", "werden + past participle: the action matters more than the doer.", "Das Haus wird gebaut.",
  ["Die Pakete ___ heute geliefert. | werden | wird | sind geworden", "Hier wird nicht ___. | geraucht | rauchen | raucht", "Der Kunde ___ von mir beraten. | wird | ist werden | werde"]),
 ("Les infinitives avec zu", "Infinitive clauses with zu", "Après versuchen, anfangen, Lust haben, es ist wichtig : zu + infinitif ; um … zu exprime le but.", "After versuchen, anfangen, Lust haben, es ist wichtig: zu + infinitive; um … zu expresses purpose.", "Ich versuche, früh aufzustehen. / Ich lerne, um in Wien zu arbeiten.",
  ["Ich habe keine Lust, ___. | zu kochen | kochen | zu koche", "Er versucht, früh ___. | aufzustehen | zu aufstehen | aufstehen zu", "Ich spare, ___ ein Auto zu kaufen. | um | für | damit"]),
])

LESEN = texts("b1l", 1, [
 ("Homeoffice", "Seit zwei Jahren arbeitet Frau Demir drei Tage pro Woche zu Hause. Sie spart dadurch fast zwei Stunden Fahrzeit am Tag. Allerdings vermisst sie manchmal die Gespräche mit den Kollegen. Deshalb möchte sie nicht vollständig von zu Hause arbeiten.", ["Was ist für Frau Demir ein Vorteil? | Weniger Fahrzeit | Mehr Gehalt | Weniger Arbeit", "Was möchte sie nicht? | Nur zu Hause arbeiten | Ins Büro fahren | Mit Kollegen sprechen"]),
 ("Reparieren statt wegwerfen", "In vielen Städten gibt es Reparaturcafés. Dort helfen Freiwillige kostenlos, kaputte Geräte zu reparieren. Die Besucher sollen nicht nur warten, sondern selbst mitmachen. Ersatzteile muss man allerdings selbst bezahlen.", ["Was ist kostenlos? | Die Hilfe | Die Ersatzteile | Neue Geräte", "Was wird von den Besuchern erwartet? | Sie machen mit. | Sie spenden ein Gerät. | Sie bringen Essen."]),
 ("Ehrenamt", "Karim ist seit seiner Ankunft in Leipzig bei der freiwilligen Feuerwehr. Anfangs verstand er wenig, doch durch die Übungen lernte er schnell Deutsch. Heute erklärt er neuen Mitgliedern selbst, wie die Geräte funktionieren.", ["Wie hat Karim viel Deutsch gelernt? | Durch die Übungen | In einer Schule | Mit einer App", "Was macht er heute? | Er erklärt Neuen die Geräte. | Er leitet eine Sprachschule. | Er repariert Autos."]),
 ("Handyfreie Schule", "Eine Schule in Kassel verbietet Handys auch in den Pausen. Viele Schüler waren zuerst dagegen. Nach einem halben Jahr berichten die Lehrer, dass mehr miteinander gespielt und geredet wird. Ob die Noten besser werden, weiß man noch nicht.", ["Was hat sich geändert? | Die Schüler reden mehr miteinander. | Die Noten sind besser. | Die Pausen sind länger.", "Wie reagierten viele Schüler am Anfang? | Sie waren dagegen. | Sie waren begeistert. | Es war ihnen egal."]),
 ("Bewerbungstipps", "Informieren Sie sich vor dem Gespräch über die Firma. Kommen Sie etwa zehn Minuten früher, aber nicht eine halbe Stunde. Wer selbst Fragen stellt, zeigt Interesse. Nach dem Gehalt sollte man nicht sofort fragen.", ["Wann soll man da sein? | Etwa 10 Minuten früher | 30 Minuten früher | Genau pünktlich oder später", "Wie zeigt man Interesse? | Durch eigene Fragen | Durch die Frage nach dem Gehalt | Durch Schweigen"]),
 ("Stadtrad", "Die Stadt erweitert ihr Leihradsystem. Die ersten 30 Minuten sind für Studierende gratis, alle anderen zahlen einen Euro. Die Räder können an jeder Station zurückgegeben werden. Kritiker finden, dass es in den Vororten zu wenige Stationen gibt.", ["Wer fährt 30 Minuten gratis? | Studierende | Alle | Senioren", "Was wird kritisiert? | Zu wenige Stationen in den Vororten | Der hohe Preis | Die alten Räder"]),
])

HOEREN = texts("b1h", 1, [
 ("Interview", "Warum lernen Sie Deutsch? Eigentlich wegen meiner Arbeit. Ich bin Krankenpfleger und möchte in Deutschland arbeiten, obwohl mir der Abschied von meiner Familie schwerfallen wird.", ["Warum lernt er Deutsch? | Für die Arbeit | Für ein Studium | Für den Urlaub", "Was wird schwer für ihn? | Der Abschied von der Familie | Die Prüfung | Die Schichtarbeit"]),
 ("Durchsage", "Wegen eines technischen Problems endet dieser Zug in Hannover. Reisende nach Berlin steigen bitte in den Zug um sechzehn Uhr fünf auf Gleis neun um.", ["Wo endet der Zug? | In Hannover | In Berlin | In Hamburg", "Wann fährt der Anschlusszug? | 16:05 | 15:06 | 16:50"]),
 ("Gespräch unter Nachbarn", "Könnten Sie nächste Woche unsere Pflanzen gießen? Gern, aber am Freitag bin ich nicht da. Kein Problem, Freitag sind wir schon zurück.", ["Worum bittet die erste Person? | Pflanzen gießen | Die Katze füttern | Pakete annehmen", "Gibt es am Freitag ein Problem? | Nein, sie sind dann zurück. | Ja, niemand gießt. | Ja, sie kommen erst Sonntag."]),
 ("Radiobeitrag", "Immer mehr Menschen kochen mittags selbst und nehmen das Essen mit zur Arbeit. Laut unserer Umfrage tun sie das vor allem, um Geld zu sparen, erst danach kommt die Gesundheit.", ["Was ist der wichtigste Grund? | Geld sparen | Gesundheit | Zeit sparen"]),
 ("Ansage im Museum", "Fotografieren ist erlaubt, aber ohne Blitz. Die Führung beginnt in zehn Minuten am Haupteingang.", ["Was ist verboten? | Fotos mit Blitz | Alle Fotos | Führungen", "Wo beginnt die Führung? | Am Haupteingang | Im Café | Im ersten Stock"]),
 ("Arbeitsanweisung", "Bevor Sie die Maschine reinigen, muss sie ausgeschaltet werden. Erst danach dürfen Sie die Abdeckung öffnen.", ["Was macht man zuerst? | Die Maschine ausschalten | Die Abdeckung öffnen | Die Maschine reinigen"]),
])

SCHREIBEN = writings("b1s", 1, 80, [
 ("Meinung: Homeoffice", "In einem Forum wird über Homeoffice diskutiert. Schreiben Sie Ihre Meinung.", "Ihre Meinung; Vorteile und Nachteile; eigene Erfahrung", "Ich finde, dass Homeoffice eine gute Möglichkeit ist, obwohl es auch Nachteile hat. Ein großer Vorteil ist, dass man keine Zeit im Verkehr verliert. Außerdem kann man sich die Pausen besser einteilen. Allerdings fehlt oft der Kontakt zu den Kollegen, und manche Menschen arbeiten zu Hause zu lange. Ich selbst habe ein halbes Jahr von zu Hause gearbeitet. Am Anfang war ich begeistert, später habe ich das Büro vermisst. Deshalb wäre für mich eine Mischung aus beidem die beste Lösung."),
 ("Beschwerde", "Ein Online-Kurs funktioniert nicht wie versprochen. Schreiben Sie an den Anbieter.", "Was wurde versprochen?; Was ist das Problem?; Was erwarten Sie?", "Sehr geehrte Damen und Herren, vor zwei Wochen habe ich Ihren Deutschkurs gebucht. In der Anzeige stand, dass es jede Woche zwei Stunden mit einer Lehrerin gibt. Leider ist bis jetzt jede Stunde ausgefallen, und auf meine Nachrichten habe ich keine Antwort bekommen. Ich bin darüber sehr enttäuscht. So habe ich mir den Kurs wirklich nicht vorgestellt. Bitte bieten Sie mir bis nächsten Freitag neue Termine an. Andernfalls möchte ich mein Geld zurückbekommen. Mit freundlichen Grüßen, H. Brahmi"),
 ("E-Mail an einen Freund", "Ihr Freund möchte in Ihre Stadt ziehen. Geben Sie Rat.", "Wohnungssuche; Arbeit; Freizeit", "Lieber Sami, ich freue mich sehr, dass du herziehen möchtest. Mit der Wohnung solltest du früh anfangen, weil die Mieten hoch sind und viele Leute suchen. Am besten schaust du auch in den Vororten. Arbeit gibt es bei uns genug, besonders in Restaurants und in der Pflege. In deiner Freizeit kannst du am Fluss spazieren gehen oder in einem Verein Sport machen, dort lernt man sehr schnell nette Leute kennen. Ruf mich an, wenn du Fragen hast. Viele Grüße, Aymen"),
])

SPRECHEN = speakings("b1p", 1, [
 ("Über Erfahrungen sprechen", "Erzählen Sie von einem Erlebnis, das Sie nie vergessen werden.", "Vor einigen Jahren … / Nachdem ich … hatte, … / Am Ende …"),
 ("Kurzpräsentation", "Stellen Sie das Thema „Sport im Alltag“ vor: eigene Erfahrung, Lage in Ihrem Land, Meinung.", "Ich möchte über … sprechen. / In meinem Land … / Meiner Meinung nach …"),
 ("Gemeinsam planen", "Planen Sie ein Abschiedsfest für eine Kollegin.", "Was hältst du davon, wenn …? / Das ist eine gute Idee, aber … / Wer kümmert sich um …?"),
])

VOCAB = vocab("""
die Herausforderung|le défi|challenge
die Meinung|l'opinion|opinion
der Vorteil|l'avantage|advantage
der Nachteil|l'inconvénient|disadvantage
die Lösung|la solution|solution
die Gesellschaft|la société|society
die Regierung|le gouvernement|government
die Umfrage|le sondage|survey
das Ehrenamt|le bénévolat|volunteering
der Verein|l'association|club
die Entscheidung|la décision|decision
die Beziehung|la relation|relationship
die Zukunft|l'avenir|future
die Vergangenheit|le passé|past
die Ausstellung|l'exposition|exhibition
die Werbung|la publicité|advertising
die Ernährung|l'alimentation|nutrition
der Verkehr|la circulation|traffic
die Weiterbildung|la formation continue|further training
die Stelle|le poste|position
der Lebenslauf|le CV|CV
das Zeugnis|le diplôme, le bulletin|certificate
die Beschwerde|la réclamation|complaint
die Voraussetzung|la condition requise|requirement
sich entscheiden|se décider|to decide
sich beschweren|se plaindre|to complain
vorschlagen|proposer|to suggest
erreichen|atteindre|to reach
verbessern|améliorer|to improve
vermeiden|éviter|to avoid
teilnehmen|participer|to take part
sich gewöhnen|s'habituer|to get used to
unterstützen|soutenir|to support
zuverlässig|fiable|reliable
selbstständig|autonome|independent
allerdings|toutefois|however
außerdem|en outre|besides
die Herkunft|l'origine|origin
der Arbeitgeber|l'employeur|employer
die Verantwortung|la responsabilité|responsibility
die Möglichkeit|la possibilité|possibility
der Unterschied|la différence|difference
die Gewohnheit|l'habitude|habit
das Verhalten|le comportement|behaviour
die Bedingung|la condition|condition
die Entwicklung|le développement|development
der Einfluss|l'influence|influence
die Veranstaltung|l'événement|event
der Zweck|le but|purpose
die Bedeutung|la signification|meaning
die Schwierigkeit|la difficulté|difficulty
die Freiwilligkeit|le caractère volontaire|voluntariness
sich bemühen|s'efforcer|to make an effort
sich kümmern|s'occuper|to take care
berichten|rapporter|to report
verlangen|exiger|to demand
ablehnen|refuser|to refuse
zustimmen|approuver|to agree
überzeugen|convaincre|to convince
berücksichtigen|tenir compte de|to consider
abhängen|dépendre|to depend
nachhaltig|durable|sustainable
erfolgreich|qui réussit|successful
ausreichend|suffisant|sufficient
gemeinsam|ensemble|together
deutlich|net, clair|clear
inzwischen|entre-temps|meanwhile
trotzdem|quand même|nevertheless
""")

MOCKS = [
 mock("b1m1", [("Mailbox", "Guten Tag, hier Personalabteilung Berger. Ihr Gespräch müssen wir leider von Dienstag auf Donnerstag um elf verschieben.", ["Was passiert mit dem Gespräch? | Es wird verschoben. | Es fällt aus. | Es findet früher statt.", "Wann ist der neue Termin? | Donnerstag 11 Uhr | Dienstag 11 Uhr | Donnerstag 12 Uhr"]),
   ("Umfrage", "Ich fahre seit einem Jahr mit dem Rad zur Arbeit. Es dauert länger als mit dem Auto, aber ich bin danach viel wacher.", ["Was ist der Nachteil? | Es dauert länger. | Es ist teurer. | Sie wird müde."])],
  [("Tauschbörse", "Im Stadtteil gibt es eine Zeitbank: Wer anderen eine Stunde hilft, bekommt eine Stunde gut. Geld wird nicht bezahlt. Mitmachen kann jeder ab 18 Jahren.", ["Womit wird bezahlt? | Mit Zeit | Mit Geld | Mit Geschenken", "Wer darf mitmachen? | Erwachsene | Nur Rentner | Auch Kinder"]),
   ("Kantine", "Unsere Kantine bietet ab März jeden Tag ein vegetarisches Gericht an, nachdem sich viele Mitarbeiter das gewünscht hatten. Der Preis bleibt gleich.", ["Warum gibt es das neue Gericht? | Mitarbeiter wollten es. | Der Arzt empfahl es. | Fleisch ist zu teuer.", "Was ändert sich beim Preis? | Nichts | Er steigt. | Er sinkt."])],
  ("Absage und Vorschlag", "Sie können an einer Weiterbildung nicht teilnehmen. Schreiben Sie an die Leiterin.", "Entschuldigung; Grund; anderer Termin", "Sehr geehrte Frau Hoffmann, leider kann ich am Seminar am 8. März nicht teilnehmen, obwohl ich mich sehr darauf gefreut habe. An diesem Tag muss ich eine kranke Kollegin vertreten, und niemand sonst kann die Schicht übernehmen. Ich bitte Sie dafür um Entschuldigung. Gibt es im April oder Mai einen weiteren Termin? Falls ja, würde ich mich gern sofort anmelden. Könnten Sie mir außerdem die Unterlagen schicken, damit ich mich trotzdem gut vorbereiten kann? Mit freundlichen Grüßen, N. Chaabane"),
  ("Abschlusstest Sprechen", "Stellen Sie sich vor, geben Sie Ihre Meinung zum Thema „Handys in der Schule“ und planen Sie ein Treffen.", "Ich bin der Meinung, dass … / Einerseits …, andererseits … / Wie wäre es, wenn …?"), 80),
]

MOCKS.append(mock("b1m2", [("Ansage", "Liebe Fahrgäste, wegen eines Streiks fahren heute nur die U-Bahnen. Busse verkehren erst wieder ab morgen früh.", ["Was fährt heute? | Nur die U-Bahnen | Nur die Busse | Gar nichts", "Warum? | Wegen eines Streiks | Wegen eines Unfalls | Wegen des Wetters"]),
   ("Gespräch im Büro", "Hast du schon gehört? Frau Wolf geht im Sommer in Rente, und Jonas soll ihre Stelle übernehmen.", ["Was macht Frau Wolf im Sommer? | Sie geht in Rente. | Sie macht eine Weiterbildung. | Sie wechselt die Firma.", "Wer bekommt ihre Stelle? | Jonas | Ein neuer Kollege | Niemand"])],
  [("Schlaf", "Wer abends lange auf den Bildschirm schaut, schläft oft schlechter ein. Fachleute raten deshalb, das Handy eine Stunde vor dem Schlafen wegzulegen und lieber zu lesen.", ["Was raten die Fachleute? | Das Handy früher weglegen | Länger schlafen am Wochenende | Abends Sport machen", "Was ist das Problem? | Man schläft schlechter ein. | Man liest weniger gut. | Man wacht zu früh auf."]),
   ("Vereinsbrief", "Unser Gartenverein sucht Helfer für das Frühlingsfest. Besonders fehlen Leute, die beim Aufbau helfen. Wer mitmacht, isst an diesem Tag kostenlos.", ["Wer wird besonders gesucht? | Helfer für den Aufbau | Musiker | Köche", "Was bekommen die Helfer? | Kostenloses Essen | Geld | Pflanzen"])],
  ("Einladung zum Jubiläum", "Ihr ehemaliger Chef lädt Sie ein. Antworten Sie.", "Dank; Zusage oder Absage; Erinnerung", "Sehr geehrter Herr Fischer, vielen Dank für die Einladung zum Jubiläum der Firma. Ich komme sehr gern, obwohl ich an diesem Tag erst etwas später da sein kann, weil ich noch arbeiten muss. Ich erinnere mich oft an meine Zeit bei Ihnen. Besonders gut hat mir gefallen, dass die Kollegen mir geholfen haben, als ich neu war und noch wenig Deutsch sprach. Soll ich etwas für das Buffet mitbringen? Ich freue mich auf das Wiedersehen. Mit freundlichen Grüßen, W. Ben Salah"),
  ("Abschlusstest Sprechen", "Stellen Sie sich vor, berichten Sie über eine Weiterbildung und einigen Sie sich auf ein Geschenk.", "Ich habe gelernt, … zu … / Ich schlage vor, … / Einverstanden."), 80))

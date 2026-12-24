from .dsl import grammars, mock, speakings, texts, writings
from .helpers import vocab

GRAMMAR = grammars("a1g", 5, [
 ("La négation", "Negation", "nicht nie le verbe ou l'adjectif ; kein remplace ein devant un nom.", "nicht negates verbs and adjectives; kein replaces ein before a noun.", "Ich komme nicht. / Ich habe kein Auto.",
  ["Ich habe ___ Zeit. | keine | nicht | kein", "Das ist ___ gut. | nicht | kein | keine", "Er hat ___ Bruder. | keinen | nicht | keine"]),
 ("sein et haben", "sein and haben", "sein : bin, bist, ist, sind, seid, sind. haben : habe, hast, hat, haben, habt, haben.", "sein: bin, bist, ist, sind, seid, sind. haben: habe, hast, hat, haben, habt, haben.", "Ich bin müde. / Du hast Hunger.",
  ["Du ___ nett. | bist | ist | seid", "Ihr ___ zwei Kinder. | habt | haben | hat", "Wir ___ aus Tunis. | sind | seid | ist"]),
 ("Verbes à changement de voyelle", "Stem-changing verbs", "Avec du et er/sie/es : fahren → fährt, essen → isst, lesen → liest.", "With du and er/sie/es: fahren → fährt, essen → isst, lesen → liest.", "Er fährt Bus. / Du liest viel.",
  ["Sie ___ gern Fisch. | isst | esst | essen", "Du ___ schnell. | fährst | fahrst | fährt", "Er ___ ein Buch. | liest | lest | lesen"]),
 ("Les verbes séparables", "Separable verbs", "Le préfixe part à la fin : aufstehen → ich stehe … auf.", "The prefix goes to the end: aufstehen → ich stehe … auf.", "Ich stehe um 7 Uhr auf. / Er ruft mich an.",
  ["Der Zug kommt um 8 Uhr ___. | an | auf | zu", "Ich ___ am Samstag ein. | kaufe | einkaufe | kaufen", "Wann stehst du ___? | auf | an | aus"]),
 ("Les verbes de modalité", "Modal verbs", "können, müssen, möchten en 2e position ; l'infinitif à la fin.", "können, müssen, möchten in 2nd position; infinitive at the end.", "Ich kann gut kochen. / Wir möchten zahlen.",
  ["Ich ___ heute arbeiten. | muss | musst | müssen", "Er kann gut ___. | schwimmen | schwimmt | geschwommen", "___ du Tee? | Möchtest | Möchte | Möchten"]),
 ("L'impératif", "The imperative", "du : Komm! ihr : Kommt! Sie : Kommen Sie!", "du: Komm! ihr: Kommt! Sie: Kommen Sie!", "Mach bitte das Fenster zu! / Warten Sie!",
  ["___ Sie bitte Platz! | Nehmen | Nimm | Nehmt", "Anna, ___ bitte her! | komm | kommen | kommt", "Kinder, ___ leise! | seid | sei | sind"]),
 ("Les possessifs", "Possessives", "mein, dein, sein (à lui), ihr (à elle) ; -e au féminin et au pluriel.", "mein, dein, sein (his), ihr (her); -e for feminine and plural.", "mein Vater, meine Mutter / Das ist ihr Auto.",
  ["Das ist ___ Schwester. (ich) | meine | mein | meinen", "Tom sucht ___ Schlüssel (m, Akk.). | seinen | sein | ihre", "Lisa und ___ Mann. | ihr | sein | ihre"]),
 ("Prépositions de temps et de lieu", "Time and place prepositions", "um (heure), am (jour), im (mois, saison) ; in, aus, nach, zu.", "um (clock), am (day), im (month, season); in, aus, nach, zu.", "um 8 Uhr, am Montag, im Mai / Ich fahre nach Berlin.",
  ["Der Kurs beginnt ___ 9 Uhr. | um | am | im", "Ich habe ___ Juli Urlaub. | im | am | um", "Wir fliegen ___ Deutschland. | nach | zu | in"]),
])

LESEN = texts("a1l", 5, [
 ("Ein Zettel", "Mama, ich bin bei Jana. Wir lernen zusammen. Ich esse dort und komme um neun Uhr nach Hause. Kuss, Mia", ["Wo ist Mia? | Bei Jana | In der Schule | Zu Hause || ich bin bei Jana", "Wann kommt sie zurück? | Um 21 Uhr | Um 19 Uhr | Um 12 Uhr || um neun Uhr nach Hause"]),
 ("Sprachschule", "Deutschkurs A1: Montag und Mittwoch, 18 bis 20 Uhr. 12 Personen pro Kurs. Der Kurs kostet 120 Euro. Das Buch ist nicht inklusive.", ["Wie oft ist der Kurs pro Woche? | Zweimal | Einmal | Dreimal || Montag und Mittwoch", "Muss man das Buch extra kaufen? | Ja | Nein || Das Buch ist nicht inklusive"]),
 ("Speisekarte", "Mittagsangebot, 11 bis 14 Uhr: Suppe 4 Euro. Nudeln mit Gemüse 7,50 Euro. Hähnchen mit Reis 9 Euro. Wasser ist gratis.", ["Was kostet nichts? | Wasser | Die Suppe | Der Reis || Wasser ist gratis", "Sie haben kein Fleisch gern. Was nehmen Sie? | Nudeln mit Gemüse | Hähnchen mit Reis || Nudeln mit Gemüse"]),
 ("Eine Postkarte", "Liebe Oma, wir sind in Hammamet. Das Wetter ist super und das Meer ist warm. Papa schläft viel, ich schwimme jeden Tag. Bis Sonntag! Yassine", ["Wie ist das Wetter? | Sehr gut | Kalt | Es regnet || Das Wetter ist super", "Was macht Yassine jeden Tag? | Er schwimmt. | Er schläft. | Er kocht. || ich schwimme jeden Tag"]),
 ("Beim Hausarzt", "Praxis Dr. Sommer. Sprechzeiten: Montag bis Donnerstag 8–12 Uhr und 15–18 Uhr. Freitag nur 8–12 Uhr. Bitte bringen Sie Ihre Versichertenkarte mit.", ["Ist die Praxis am Freitag um 16 Uhr offen? | Nein | Ja || Freitag nur 8–12 Uhr", "Was soll man mitbringen? | Die Versichertenkarte | Ein Foto | Geld || Versichertenkarte"]),
 ("Kleinanzeige", "Verkaufe Kinderbett, weiß, fast neu, mit Matratze. 60 Euro. Bitte nur SMS an 0170 555 12.", ["Was wird verkauft? | Ein Kinderbett | Ein Sofa | Ein Kinderwagen || Kinderbett", "Wie soll man Kontakt aufnehmen? | Per SMS | Per E-Mail | Persönlich || nur SMS"]),
 ("Im Büro", "Hallo Herr Amri, der Drucker im zweiten Stock ist kaputt. Bitte benutzen Sie den Drucker im Erdgeschoss. Morgen kommt der Techniker. Gruß, Frau Lang", ["Welcher Drucker funktioniert? | Der im Erdgeschoss | Der im zweiten Stock || benutzen Sie den Drucker im Erdgeschoss", "Wer kommt morgen? | Der Techniker | Der Chef | Frau Lang || Morgen kommt der Techniker"]),
 ("Sportverein", "Fußball für Kinder von 6 bis 10 Jahren, jeden Samstag um 10 Uhr im Stadtpark. Die erste Stunde ist kostenlos.", ["Für wen ist das Angebot? | Für Kinder | Für Erwachsene | Für Senioren || Kinder von 6 bis 10", "Was kostet die erste Stunde? | Nichts | 6 Euro | 10 Euro || kostenlos"]),
])

HOEREN = texts("a1h", 5, [
 ("Nach dem Weg", "Entschuldigung, wo ist die Post? Gehen Sie geradeaus und dann die zweite Straße links.", ["Was sucht die Person? | Die Post | Die Bank | Den Bahnhof || wo ist die Post", "Wohin muss sie abbiegen? | Nach links | Nach rechts || die zweite Straße links"]),
 ("An der Kasse", "Das macht zusammen sechzehn Euro fünfzig. Zahlen Sie bar oder mit Karte? Mit Karte, bitte.", ["Wie viel kostet alles? | 16,50 € | 60,50 € | 17,60 € || sechzehn Euro fünfzig", "Wie zahlt die Person? | Mit Karte | Bar || Mit Karte, bitte"]),
 ("Die Familie", "Ich habe zwei Schwestern und einen Bruder. Mein Bruder ist acht Jahre alt.", ["Wie viele Geschwister hat die Person? | Drei | Zwei | Vier || zwei Schwestern und einen Bruder", "Wie alt ist der Bruder? | 8 | 18 | 3 || acht Jahre"]),
 ("Eine Verabredung", "Hast du am Freitag Zeit? Nein, da muss ich arbeiten. Aber am Sonntag geht es.", ["Wann treffen sie sich vielleicht? | Am Sonntag | Am Freitag | Am Montag || am Sonntag geht es"]),
 ("Durchsage im Bus", "Nächste Haltestelle: Rathausplatz. Umsteigen zur Straßenbahn Linie vier.", ["Welche Haltestelle kommt? | Rathausplatz | Hauptbahnhof | Schulstraße || Rathausplatz", "Zu welcher Linie kann man umsteigen? | Linie 4 | Linie 14 | Linie 40 || Linie vier"]),
 ("Wetter", "Heute ist es kalt und es schneit. Morgen scheint die Sonne.", ["Wie ist es heute? | Es schneit. | Es ist sonnig. | Es ist heiß. || es schneit"]),
 ("Telefonnummer", "Meine Nummer ist null eins sieben, drei vier, neun neun.", ["Welche Nummer ist richtig? | 017 34 99 | 071 43 99 | 017 43 66 || null eins sieben, drei vier, neun neun"]),
 ("Im Kleidergeschäft", "Der Pullover kostet dreißig Euro, aber heute gibt es zehn Euro Rabatt.", ["Was bezahlt man heute? | 20 € | 30 € | 10 € || dreißig Euro, zehn Euro Rabatt"]),
])

SCHREIBEN = writings("a1s", 4, 25, [
 ("Neue Nachbarn", "Sie sind neu im Haus. Schreiben Sie eine Nachricht an Ihre Nachbarn.", "Vorstellung; Wohnung; Einladung", "Hallo, ich heiße Nour und wohne jetzt im zweiten Stock. Ich komme aus Tunesien. Möchten Sie am Sonntag einen Kaffee bei mir trinken? Viele Grüße, Nour"),
 ("Kursanmeldung", "Schreiben Sie eine E-Mail an eine Sprachschule.", "Welcher Kurs?; Wann?; Preis?", "Guten Tag, ich möchte einen Deutschkurs A1 besuchen. Ich habe am Abend Zeit. Wann beginnt der Kurs und was kostet er? Mit freundlichen Grüßen, Omar Saidi"),
 ("Urlaubsgruß", "Schreiben Sie aus dem Urlaub an eine Freundin.", "Wo sind Sie?; Wetter; Was machen Sie?", "Liebe Sara, ich bin in Djerba. Das Wetter ist sehr schön und warm. Ich schwimme viel und esse Fisch. Am Freitag komme ich zurück. Liebe Grüße, Hedi"),
])

SPRECHEN = speakings("a1p", 4, [
 ("Thema Familie", "Erzählen Sie über Ihre Familie und stellen Sie zwei Fragen.", "Ich habe … / Mein Vater ist … / Hast du Geschwister?"),
 ("Thema Tagesablauf", "Was machen Sie morgens, mittags und abends?", "Ich stehe um … auf. / Am Mittag esse ich … / Am Abend …"),
 ("Im Café", "Bestellen Sie ein Getränk und etwas zu essen, dann bezahlen Sie.", "Ich hätte gern … / Ich nehme … / Die Rechnung, bitte."),
])

VOCAB = vocab("""
der Vater|le père|father
die Mutter|la mère|mother
der Mann|l'homme, le mari|man, husband
die Frau|la femme|woman, wife
der Freund|l'ami|friend
der Name|le nom|name
das Land|le pays|country
die Stadt|la ville|town
das Haus|la maison|house
das Bad|la salle de bain|bathroom
das Bett|le lit|bed
der Schrank|l'armoire|cupboard
das Fenster|la fenêtre|window
die Tür|la porte|door
der Kaffee|le café|coffee
der Tee|le thé|tea
der Käse|le fromage|cheese
das Fleisch|la viande|meat
der Fisch|le poisson|fish
das Gemüse|les légumes|vegetables
das Obst|les fruits|fruit
das Frühstück|le petit-déjeuner|breakfast
das Geld|l'argent|money
die Karte|la carte|card
der Bus|le bus|bus
das Fahrrad|le vélo|bicycle
die Haltestelle|l'arrêt|stop
die Post|la poste|post office
die Bank|la banque|bank
der Tag|le jour|day
die Woche|la semaine|week
der Monat|le mois|month
das Jahr|l'année|year
das Wochenende|le week-end|weekend
rot|rouge|red
blau|bleu|blue
groß|grand|big
klein|petit|small
neu|neuf|new
alt|vieux|old
teuer|cher|expensive
billig|bon marché|cheap
essen|manger|to eat
trinken|boire|to drink
schlafen|dormir|to sleep
lesen|lire|to read
schreiben|écrire|to write
hören|écouter|to hear
fahren|rouler, aller|to drive, go
gehen|aller à pied|to walk, go
""")

MOCKS = [
 mock("a1m2", [("Bahnhof", "Der Zug nach Köln kommt heute auf Gleis acht, nicht auf Gleis zwei.", ["Auf welchem Gleis kommt der Zug? | 8 | 2 | 18", "Wohin fährt er? | Nach Köln | Nach Bonn | Nach Kiel"]),
   ("Einladung am Telefon", "Hallo Ben, meine Party ist am Samstag um sieben. Bring bitte einen Salat mit.", ["Wann ist die Party? | Samstag | Sonntag | Freitag", "Was soll Ben mitbringen? | Einen Salat | Getränke | Brot"])],
  [("Nachricht", "Liebe Frau Ott, mein Sohn ist krank und kommt heute nicht in die Schule. Viele Grüße, A. Kaya", ["Wer ist krank? | Der Sohn | Frau Ott | Die Mutter", "Wohin geht er heute nicht? | In die Schule | Zum Arzt | Ins Büro"]),
   ("Schild", "Bibliothek: Dienstag bis Samstag 10–19 Uhr. Montag und Sonntag geschlossen.", ["Kann man am Montag Bücher holen? | Nein | Ja", "Bis wann ist am Samstag offen? | 19 Uhr | 10 Uhr | 18 Uhr"])],
  ("Termin beim Friseur", "Schreiben Sie an den Friseur.", "Wunschtag; Uhrzeit; Telefonnummer", "Guten Tag, ich möchte einen Termin am Freitag um 16 Uhr. Meine Telefonnummer ist 22 333 444. Vielen Dank und viele Grüße, Leila"),
  ("Prüfung Sprechen", "Stellen Sie sich vor, fragen Sie zum Thema Einkaufen und bitten Sie um Hilfe.", "Wo kaufst du ein? / Was kostet …? / Können Sie mir helfen?"), 25),
 mock("a1m3", [("Supermarkt", "Liebe Kunden, unser Markt schließt in zehn Minuten. Bitte gehen Sie zur Kasse.", ["Wann schließt der Markt? | In 10 Minuten | Um 10 Uhr | In 2 Minuten", "Wohin sollen die Kunden gehen? | Zur Kasse | Zum Parkplatz | Nach oben"]),
   ("Mailbox", "Hier ist Paul. Ich komme mit dem Auto und bin um halb drei da.", ["Wie kommt Paul? | Mit dem Auto | Mit dem Zug | Zu Fuß", "Wann ist er da? | 14:30 | 15:30 | 3:00 nachts"])],
  [("E-Mail", "Hallo Ali, ich habe zwei Karten für das Konzert am Sonntag. Kommst du mit? Du musst nichts bezahlen. Nina", ["Was hat Nina? | Zwei Konzertkarten | Ein Auto | Zwei Bücher", "Was muss Ali bezahlen? | Nichts | Eine Karte | Die Hälfte"]),
   ("Aushang", "Der Aufzug ist heute kaputt. Bitte nehmen Sie die Treppe.", ["Was funktioniert nicht? | Der Aufzug | Das Licht | Die Tür", "Was soll man nehmen? | Die Treppe | Den Bus | Den Aufzug"])],
  ("Geschenk", "Danken Sie einem Freund für sein Geschenk.", "Dank; Was gefällt Ihnen?; Treffen", "Lieber Karim, vielen Dank für das Buch. Es ist sehr interessant und die Bilder sind sehr schön. Treffen wir uns am Samstag? Liebe Grüße, Amal"),
  ("Prüfung Sprechen", "Stellen Sie sich vor, sprechen Sie über Ihre Wohnung und stellen Sie zwei Fragen.", "Meine Wohnung hat … / Wie groß ist …? / Wo wohnst du?"), 25),
]

MOCKS.append(mock("a1m4", [("Am Flughafen", "Der Flug nach Tunis startet um fünfzehn Uhr am Ausgang drei.", ["Wann startet der Flug? | 15 Uhr | 13 Uhr | 5 Uhr", "An welchem Ausgang? | 3 | 13 | 30"]),
   ("Beim Bäcker", "Ich nehme vier Brötchen und ein Brot, bitte. Das macht fünf Euro.", ["Wie viele Brötchen kauft die Person? | 4 | 5 | 1", "Was kostet alles? | 5 € | 4 € | 15 €"])],
  [("Zettel", "Liebe Sara, die Milch ist alle. Kaufst du bitte zwei Liter? Geld liegt auf dem Tisch. Papa", ["Was soll Sara kaufen? | Milch | Brot | Saft", "Wo ist das Geld? | Auf dem Tisch | Im Schrank | In der Tasche"]),
   ("Kino", "Kinotag am Dienstag: Alle Filme nur 6 Euro. Kinder unter 6 Jahren haben keinen Eintritt.", ["Wann ist es billiger? | Am Dienstag | Am Sonntag | Jeden Tag", "Was kostet ein Film am Kinotag für Erwachsene? | 6 € | 16 € | Nichts"])],
  ("Hilfe beim Umzug", "Bitten Sie einen Freund um Hilfe beim Umzug.", "Wann?; Was soll er tun?; Essen", "Lieber Paul, ich ziehe am Samstag um. Kannst du mir helfen? Wir müssen den Tisch und das Bett tragen. Danach gibt es Pizza für alle. Liebe Grüße, Sami"),
  ("Prüfung Sprechen", "Stellen Sie sich vor, fragen Sie nach der Uhrzeit und dem Weg.", "Wie spät ist es? / Wo ist …? / Danke schön!"), 25))

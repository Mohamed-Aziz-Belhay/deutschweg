from .dsl import grammars, mock, speakings, texts, writings
from .helpers import vocab

GRAMMAR = grammars("a2g", 6, [
 ("Prépositions mixtes", "Two-way prepositions", "in, an, auf… : accusatif pour un déplacement (wohin?), datif pour une position (wo?).", "in, an, auf…: accusative for movement (wohin?), dative for position (wo?).", "Ich gehe in die Küche. / Ich bin in der Küche.",
  ["Das Bild hängt an ___ Wand. | der | die | den", "Ich lege das Buch auf ___ Tisch. | den | dem | der", "Wir sind in ___ Schule. | der | die | das"]),
 ("Verbes réfléchis", "Reflexive verbs", "mich, dich, sich, uns, euch, sich.", "mich, dich, sich, uns, euch, sich.", "Ich freue mich. / Er interessiert sich für Sport.",
  ["Ich wasche ___. | mich | mir | sich", "Wir treffen ___ um acht. | uns | euch | sich", "Er erinnert ___ an mich. | sich | ihn | mich"]),
 ("wenn et als", "wenn and als", "als : une seule fois dans le passé. wenn : présent, futur ou répétition.", "als: once in the past. wenn: present, future or repetition.", "Als ich klein war, … / Wenn ich Zeit habe, …",
  ["___ ich ein Kind war, lebte ich in Gabès. | Als | Wenn | Wann", "___ es regnet, bleibe ich zu Hause. | Wenn | Als | Wann", "Ich freue mich, ___ du kommst. | wenn | als | wann"]),
 ("Konjunktiv II de politesse", "Polite subjunctive", "könnte, würde, hätte, sollte pour demander ou conseiller poliment.", "könnte, würde, hätte, sollte to ask or advise politely.", "Könnten Sie mir helfen? / Ich hätte gern Tee.",
  ["___ Sie mir bitte helfen? | Könnten | Konnten | Kannten", "Ich ___ gern einen Kaffee. | hätte | habe gehabt | hatte", "Du ___ zum Arzt gehen. | solltest | sollten | solltet"]),
 ("Le prétérit de sein, haben et modaux", "Past of sein, haben, modals", "war, hatte, konnte, musste, wollte, durfte.", "war, hatte, konnte, musste, wollte, durfte.", "Ich war krank. / Er musste arbeiten.",
  ["Gestern ___ ich keine Zeit. | hatte | habe | war", "Wir ___ letztes Jahr in Wien. | waren | hatten | sind", "Sie ___ nicht kommen. | konnte | kannte | können"]),
 ("La déclinaison de l'adjectif", "Adjective endings", "Après ein : ein neuer Job, eine neue Stelle, ein neues Auto ; après der/die/das : -e au nominatif.", "After ein: ein neuer Job, eine neue Stelle, ein neues Auto; after der/die/das: -e in the nominative.", "ein guter Film / die kleine Stadt",
  ["Das ist ein ___ Tag. | schöner | schöne | schönes", "Ich habe ein ___ Fahrrad. | neues | neuer | neue", "Die ___ Wohnung ist teuer. | große | großer | großes"]),
 ("Verbes avec préposition", "Verbs with prepositions", "warten auf, denken an, sich freuen auf, sprechen über, sich interessieren für.", "warten auf, denken an, sich freuen auf, sprechen über, sich interessieren für.", "Ich warte auf den Bus. / Sie denkt an dich.",
  ["Er wartet ___ seine Frau. | auf | für | an", "Ich interessiere mich ___ Musik. | für | über | auf", "Wir sprechen ___ den Urlaub. | über | für | an"]),
 ("deshalb, trotzdem, aber", "deshalb, trotzdem, aber", "Après deshalb et trotzdem le verbe vient tout de suite ; aber ne change pas l'ordre.", "After deshalb and trotzdem the verb comes next; aber keeps the word order.", "Ich bin krank, deshalb bleibe ich hier. / Es regnet, trotzdem gehe ich.",
  ["Ich bin müde, ___ gehe ich ins Bett. | deshalb | aber | weil", "Es ist kalt, ___ schwimmt er. | trotzdem | deshalb | denn", "Er ist arm, ___ er ist glücklich. | aber | trotzdem | weil"]),
])

LESEN = texts("a2l", 5, [
 ("Sicherheit im Lager", "Ab Montag müssen alle im Lager Sicherheitsschuhe und Warnwesten tragen. Die Westen bekommen Sie bei Herrn Roth. Die Schuhe kaufen Sie selbst, die Firma zahlt bis 60 Euro zurück.", ["Was bekommt man von Herrn Roth? | Die Warnweste | Die Schuhe | Das Geld", "Wie viel zahlt die Firma höchstens für die Schuhe? | 60 Euro | Alles | 16 Euro"]),
 ("E-Mail an die Eltern", "Liebe Eltern, am 12. Mai macht die Klasse 3b einen Ausflug in den Zoo. Treffpunkt ist um 8 Uhr an der Schule. Die Kinder brauchen ein Lunchpaket und 5 Euro für den Eintritt. Bei Regen gehen wir ins Museum.", ["Was passiert bei Regen? | Sie gehen ins Museum. | Der Ausflug fällt aus. | Sie bleiben in der Schule.", "Was müssen die Kinder mitbringen? | Essen und 5 Euro | Nur Geld | Einen Regenschirm"]),
 ("Stadtbibliothek", "Der Ausweis kostet 20 Euro im Jahr, für Schüler ist er gratis. Bücher kann man vier Wochen behalten und zweimal verlängern, auch online.", ["Wer bezahlt nichts? | Schüler | Senioren | Alle", "Wie lange darf man ein Buch ohne Verlängerung behalten? | Vier Wochen | Zwei Wochen | Ein Jahr"]),
 ("Blog: Mein erster Monat", "Seit einem Monat arbeite ich als Pflegehelferin in Bremen. Am Anfang war alles schwer, weil die Leute so schnell sprechen. Meine Kollegin Ute hilft mir sehr. Nur die Nachtschichten mag ich nicht.", ["Warum war der Anfang schwer? | Die Leute sprechen schnell. | Die Arbeit ist weit weg. | Sie hat keine Kollegen.", "Was gefällt ihr nicht? | Die Nachtschichten | Die Kollegin | Die Stadt"]),
 ("Fitnessstudio", "Neu: Monatskarte 25 Euro, ohne Vertrag. Wer sich bis 31. Januar anmeldet, bekommt den ersten Monat für 10 Euro. Kurse kosten extra.", ["Muss man einen Vertrag unterschreiben? | Nein | Ja", "Was ist nicht im Preis? | Die Kurse | Die Geräte | Der erste Monat"]),
 ("Zugverspätung", "Wegen Bauarbeiten fahren zwischen Ulm und Augsburg vom 3. bis 7. April keine Züge. Ersatzbusse fahren alle 30 Minuten vor dem Bahnhof ab. Die Fahrt dauert etwa 40 Minuten länger.", ["Warum fahren keine Züge? | Wegen Bauarbeiten | Wegen Schnee | Wegen eines Streiks", "Wo fahren die Busse ab? | Vor dem Bahnhof | Am Flughafen | Auf Gleis 3"]),
])

HOEREN = texts("a2h", 5, [
 ("Ansage der Firma", "Guten Tag, Sie rufen außerhalb unserer Öffnungszeiten an. Wir sind montags bis freitags von neun bis siebzehn Uhr erreichbar.", ["Wann kann man anrufen? | Montag bis Freitag, 9–17 Uhr | Jeden Tag | Nur vormittags"]),
 ("Kollegen", "Kannst du am Donnerstag meine Spätschicht übernehmen? Ich habe einen Termin beim Amt. Dafür arbeite ich am Samstag für dich.", ["Warum fragt die Person? | Sie hat einen Termin. | Sie ist krank. | Sie macht Urlaub.", "Was bietet sie an? | Samstag zu arbeiten | Geld | Freitag zu arbeiten"]),
 ("In der Apotheke", "Nehmen Sie die Tabletten dreimal am Tag nach dem Essen. Wenn das Fieber nach drei Tagen nicht weg ist, gehen Sie zum Arzt.", ["Wann nimmt man die Tabletten? | Nach dem Essen | Vor dem Essen | Nur abends", "Wann soll man zum Arzt? | Wenn das Fieber bleibt | Sofort | Nach einer Woche"]),
 ("Wohnungsbesichtigung", "Die Miete ist sechshundert Euro, dazu kommen hundertfünfzig Euro Nebenkosten.", ["Was bezahlt man pro Monat insgesamt? | 750 € | 600 € | 650 €"]),
 ("Radio: Verkehr", "Auf der Autobahn A8 Richtung München gibt es nach einem Unfall zehn Kilometer Stau.", ["Was ist der Grund für den Stau? | Ein Unfall | Eine Baustelle | Das Wetter", "Wie lang ist der Stau? | 10 km | 8 km | 18 km"]),
 ("Freizeitpläne", "Wollen wir ins Kino? Lieber nicht, ich habe den Film schon gesehen. Gehen wir doch schwimmen!", ["Was schlägt die zweite Person vor? | Schwimmen | Kino | Essen gehen"]),
])

SCHREIBEN = writings("a2s", 4, 40, [
 ("Krankmeldung", "Sie sind krank. Schreiben Sie an Ihren Chef.", "Was haben Sie?; Wie lange?; Attest", "Sehr geehrter Herr Weber, leider bin ich krank. Ich habe Fieber und starke Halsschmerzen. Der Arzt sagt, dass ich bis Freitag zu Hause bleiben muss. Das Attest schicke ich Ihnen heute. Mit freundlichen Grüßen, S. Jebali"),
 ("Einladung absagen", "Ein Kollege lädt Sie zum Grillen ein.", "Dank; Grund für die Absage; Vorschlag", "Hallo Jan, vielen Dank für deine Einladung zum Grillen. Leider kann ich am Samstag nicht kommen, weil meine Eltern aus Tunesien bei mir zu Besuch sind. Wollen wir nächste Woche zusammen essen gehen? Viele Grüße, Rim"),
 ("Nach einem Kurs fragen", "Schreiben Sie an eine Volkshochschule.", "Interesse; Termine und Preis; Ihr Niveau", "Sehr geehrte Damen und Herren, ich interessiere mich für einen Deutschkurs. Ich habe schon A1 gemacht und möchte jetzt A2 lernen. Am besten passt es mir am Abend. Wann beginnt der nächste Kurs und wie viel kostet er? Vielen Dank. Mit freundlichen Grüßen, M. Ferchichi"),
])

SPRECHEN = speakings("a2p", 4, [
 ("Gesundheit", "Was tun Sie für Ihre Gesundheit?", "Ich mache Sport, weil … / Ich esse wenig … / Man sollte …"),
 ("Wohnen", "Beschreiben Sie Ihre Wohnung und Ihre Traumwohnung.", "Meine Wohnung liegt … / Ich hätte gern … / Es wäre schön, …"),
 ("Ausflug planen", "Planen Sie mit einem Partner einen Ausflug: Ziel, Verkehrsmittel, Essen.", "Wie wäre es mit …? / Ich finde … besser. / Dann machen wir das so."),
])

VOCAB = vocab("""
die Ausbildung|la formation|training
der Chef|le patron|boss
die Besprechung|la réunion|meeting
der Urlaub|les congés|holiday
die Überstunde|l'heure supplémentaire|overtime
der Vertrag|le contrat|contract
das Attest|le certificat médical|medical certificate
das Fieber|la fièvre|fever
die Schmerzen|les douleurs|pain
die Tablette|le comprimé|tablet
die Versicherung|l'assurance|insurance
das Amt|l'administration|public office
das Formular|le formulaire|form
die Unterschrift|la signature|signature
der Ausweis|la pièce d'identité|ID card
die Nebenkosten|les charges|extra costs
die Heizung|le chauffage|heating
der Aufzug|l'ascenseur|lift
die Baustelle|le chantier|building site
der Stau|l'embouteillage|traffic jam
die Fahrkarte|le billet|ticket
der Ausflug|l'excursion|outing
die Unterkunft|l'hébergement|accommodation
das Gepäck|les bagages|luggage
die Umkleidekabine|la cabine d'essayage|fitting room
die Quittung|le reçu|receipt
der Rabatt|la remise|discount
die Nachbarin|la voisine|neighbour
der Müll|les déchets|rubbish
die Umwelt|l'environnement|environment
sich freuen|se réjouir|to be glad
sich ärgern|s'énerver|to get annoyed
erklären|expliquer|to explain
verschieben|reporter|to postpone
unterschreiben|signer|to sign
überweisen|virer|to transfer money
anmelden|inscrire|to register
kündigen|résilier, démissionner|to cancel, resign
anstrengend|fatigant|exhausting
zufrieden|satisfait|satisfied
""")

MOCKS = [
 mock("a2m2", [("Ansage im Kaufhaus", "Der kleine Leon sucht seine Mutter. Sie kann ihn an der Information im Erdgeschoss abholen.", ["Wer wird gesucht? | Leons Mutter | Leon | Eine Verkäuferin", "Wo ist Leon? | An der Information | Im ersten Stock | Am Eingang"]),
   ("Nachricht vom Kollegen", "Hallo Sonia, die Besprechung ist nicht um zehn, sondern schon um halb zehn, im Raum zwölf.", ["Wann beginnt die Besprechung? | 9:30 | 10:00 | 10:30", "Wo ist sie? | Raum 12 | Raum 2 | Raum 20"])],
  [("Aushang", "Die Kantine ist nächste Woche wegen Renovierung geschlossen. Belegte Brote gibt es am Automaten im ersten Stock.", ["Warum ist die Kantine zu? | Renovierung | Urlaub | Krankheit", "Wo bekommt man Brote? | Am Automaten | Beim Bäcker | In der Küche"]),
   ("E-Mail", "Hallo Ines, mein Flug hat Verspätung, ich lande erst um 23 Uhr. Bitte hol mich nicht ab, ich nehme ein Taxi. Lass den Schlüssel bei Frau Berger. Mona", ["Wie kommt Mona nach Hause? | Mit dem Taxi | Ines holt sie ab. | Mit dem Bus", "Wo soll der Schlüssel sein? | Bei Frau Berger | Unter der Matte | Am Flughafen"])],
  ("Kurs verpasst", "Sie haben den Kurs verpasst. Schreiben Sie an eine Kursteilnehmerin.", "Grund; Frage nach den Hausaufgaben; Treffen", "Liebe Dora, gestern konnte ich nicht zum Kurs kommen, weil ich im Büro viel länger arbeiten musste. Was habt ihr gemacht und welche Hausaufgaben gibt es? Können wir uns am Mittwoch vor dem Kurs treffen? Liebe Grüße, Salma"),
  ("Prüfung Sprechen", "Stellen Sie sich vor, sprechen Sie über Ihre Freizeit und planen Sie ein Abendessen.", "In meiner Freizeit … / Hast du Lust, …? / Ich bringe … mit."), 40),
 mock("a2m3", [("Wetter", "Am Wochenende wird es im Süden stürmisch. Im Norden bleibt es trocken, aber kühl.", ["Wo gibt es Sturm? | Im Süden | Im Norden | Überall", "Wie ist es im Norden? | Trocken und kühl | Warm | Regnerisch"]),
   ("Werkstatt", "Ihr Fahrrad ist erst am Freitag fertig, weil ein Teil fehlt. Es kostet fünfundvierzig Euro.", ["Warum dauert es länger? | Ein Teil fehlt. | Der Chef ist krank. | Es gibt viel Arbeit.", "Was kostet die Reparatur? | 45 € | 54 € | 40 €"])],
  [("Anzeige", "Familie sucht Babysitter für zwei Abende pro Woche. Sie sollten Nichtraucher sein und Erfahrung mit Kindern haben. 13 Euro pro Stunde.", ["Wie oft soll man kommen? | Zweimal pro Woche | Jeden Tag | Am Wochenende", "Was ist wichtig? | Erfahrung mit Kindern | Ein Auto | Ein Studium"]),
   ("Info vom Amt", "Ab Juni brauchen Sie für einen neuen Ausweis einen Termin. Termine gibt es nur online. Bringen Sie ein aktuelles Foto mit.", ["Wie bekommt man einen Termin? | Online | Telefonisch | Ohne Anmeldung", "Was muss man mitbringen? | Ein Foto | Eine Rechnung | Ein Zeugnis"])],
  ("Fundbüro", "Sie haben Ihre Tasche im Zug vergessen. Schreiben Sie an das Fundbüro.", "Wann und wo?; Wie sieht sie aus?; Was ist drin?", "Sehr geehrte Damen und Herren, ich habe gestern um 18 Uhr meine Tasche im Zug nach Mainz vergessen. Sie ist schwarz und klein. In der Tasche sind mein Ausweis und ein Buch. Haben Sie sie gefunden? Mit freundlichen Grüßen, A. Toumi"),
  ("Prüfung Sprechen", "Stellen Sie sich vor, erzählen Sie über Ihre Arbeit und machen Sie einen Termin aus.", "Meine Aufgaben sind … / Passt es dir am …? / Lieber am …"), 40),
]

MOCKS.append(mock("a2m4", [("Praxis", "Ihr Termin am Montag fällt aus, weil die Ärztin krank ist. Sie können am Mittwoch um acht Uhr kommen.", ["Warum fällt der Termin aus? | Die Ärztin ist krank. | Die Praxis zieht um. | Es ist ein Feiertag.", "Wann ist der neue Termin? | Mittwoch 8 Uhr | Montag 8 Uhr | Mittwoch 18 Uhr"]),
   ("Gespräch", "Wie war dein Urlaub? Schön, aber am zweiten Tag wurde mein Handy gestohlen.", ["Was ist im Urlaub passiert? | Das Handy wurde gestohlen. | Der Flug fiel aus. | Das Wetter war schlecht.", "Wann ist es passiert? | Am zweiten Tag | Am letzten Tag | Bei der Ankunft"])],
  [("Mülltrennung", "Ab Oktober wird die gelbe Tonne nur noch alle zwei Wochen geleert, immer donnerstags. Glas gehört nicht in die gelbe Tonne, sondern in den Container am Parkplatz.", ["Wie oft wird die gelbe Tonne geleert? | Alle zwei Wochen | Jede Woche | Einmal im Monat", "Wohin kommt Glas? | In den Container | In die gelbe Tonne | In den Restmüll"]),
   ("Angebot", "Sprachtandem: Ich spreche Deutsch und möchte Arabisch lernen. Ich habe mittwochs ab 19 Uhr Zeit. Am liebsten treffen wir uns in einem Café.", ["Was will die Person lernen? | Arabisch | Deutsch | Kochen", "Wo möchte sie sich treffen? | In einem Café | Online | Bei sich zu Hause"])],
  ("Paket beim Nachbarn", "Sie sind nicht zu Hause. Bitten Sie Ihren Nachbarn, ein Paket anzunehmen.", "Wann kommt das Paket?; Warum sind Sie weg?; Wann holen Sie es?", "Lieber Herr Klein, morgen kommt ein Paket für mich, aber ich muss den ganzen Tag arbeiten. Könnten Sie es bitte für mich annehmen? Ich hole es am Abend gegen 19 Uhr bei Ihnen ab. Vielen Dank und viele Grüße, Yosra"),
  ("Prüfung Sprechen", "Stellen Sie sich vor, sprechen Sie über das Einkaufen und vereinbaren Sie ein Treffen.", "Ich kaufe meistens … / Lieber online oder im Geschäft? / Treffen wir uns um …?"), 40))

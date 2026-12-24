from .helpers import q, text_item as t, writing as w, speaking as s, grammar as g, vocab

LEVEL = {
"vocab": vocab("""
die Familie|la famille|family
der Bruder|le frère|brother
die Schwester|la sœur|sister
die Eltern|les parents|parents
das Kind|l'enfant|child
der Beruf|le métier|job
die Arbeit|le travail|work
die Wohnung|l'appartement|flat
das Zimmer|la chambre, la pièce|room
die Küche|la cuisine|kitchen
der Tisch|la table|table
der Stuhl|la chaise|chair
das Brot|le pain|bread
das Wasser|l'eau|water
der Apfel|la pomme|apple
die Milch|le lait|milk
der Supermarkt|le supermarché|supermarket
der Preis|le prix|price
die Uhr|l'heure, la montre|clock
der Montag|le lundi|Monday
der Bahnhof|la gare|station
der Zug|le train|train
die Straße|la rue|street
der Arzt|le médecin|doctor
die Schule|l'école|school
kaufen|acheter|to buy
wohnen|habiter|to live
arbeiten|travailler|to work
lernen|apprendre|to learn
sprechen|parler|to speak
"""),
"grammar": [
 g("a1g1", "Le présent", "The present tense",
   "Radical + terminaisons : ich -e, du -st, er/sie/es -t, wir -en, ihr -t, sie -en.",
   "Stem + endings: ich -e, du -st, er/sie/es -t, wir -en, ihr -t, sie -en.",
   ["Ich wohne in Tunis.", "Du lernst Deutsch.", "Er arbeitet heute."],
   [q("Du ___ aus Tunesien.", ["kommst", "kommt", "komme"], 0, "Avec « du » : -st.", "With 'du': -st."),
    q("Meine Mutter ___ in Sousse.", ["wohnen", "wohnt", "wohnst"], 1, "3e personne du singulier : -t.", "3rd person singular: -t."),
    q("Wir ___ Deutsch.", ["lernt", "lerne", "lernen"], 2, "Avec « wir » : -en.", "With 'wir': -en.")]),
 g("a1g2", "Articles et genre", "Articles and gender",
   "der (masculin), die (féminin), das (neutre). Indéfini : ein, eine, ein.",
   "der (masculine), die (feminine), das (neuter). Indefinite: ein, eine, ein.",
   ["der Tisch – ein Tisch", "die Lampe – eine Lampe", "das Bett – ein Bett"],
   [q("___ Küche ist klein.", ["Der", "Die", "Das"], 1, "Küche est féminin.", "Küche is feminine."),
    q("Das ist ___ Zimmer.", ["ein", "eine", "einen"], 0, "Zimmer est neutre.", "Zimmer is neuter."),
    q("___ Zug kommt.", ["Die", "Das", "Der"], 2, "Zug est masculin.", "Zug is masculine.")]),
 g("a1g3", "L'accusatif", "The accusative",
   "Après haben, kaufen, brauchen… seul le masculin change : der → den, ein → einen.",
   "After haben, kaufen, brauchen… only the masculine changes: der → den, ein → einen.",
   ["Ich habe einen Bruder.", "Er kauft den Apfel."],
   [q("Ich brauche ___ Stuhl.", ["ein", "einen", "eine"], 1, "Stuhl est masculin → einen.", "Stuhl is masculine → einen."),
    q("Sie hat ___ Schwester.", ["einen", "ein", "eine"], 2, "Féminin : eine.", "Feminine: eine."),
    q("Wir kaufen ___ Brot.", ["das", "den", "der"], 0, "Le neutre ne change pas.", "Neuter does not change.")]),
 g("a1g4", "Questions", "Questions",
   "Question ouverte : mot en W + verbe + sujet. Question oui/non : le verbe en premier.",
   "Open question: W-word + verb + subject. Yes/no question: verb first.",
   ["Wo wohnst du?", "Kommst du heute?"],
   [q("___ heißt du?", ["Wo", "Wie", "Wer"], 1, "Wie heißt du? = comment tu t'appelles ?", "Wie heißt du? = what is your name?"),
    q("___ kommst du? – Aus Sfax.", ["Woher", "Wohin", "Wann"], 0, "Woher = d'où.", "Woher = where from."),
    q("Quelle phrase est correcte ?", ["Du sprichst Deutsch?", "Deutsch du sprichst?", "Sprichst du Deutsch?"], 2, "Verbe en première position.", "Verb comes first.")]),
],
"lesen": [
 t("a1l1", "Eine Nachricht", "Hallo Sami, ich komme heute nicht um 6 Uhr. Mein Bus ist zu spät. Ich bin um 7 Uhr bei dir. Bitte warte mit dem Essen! Lena",
   [q("Wann kommt Lena?", ["Um 6 Uhr", "Um 7 Uhr", "Morgen"], 1, "« Ich bin um 7 Uhr bei dir ».", "'Ich bin um 7 Uhr bei dir'."),
    q("Warum kommt sie später?", ["Der Bus ist zu spät.", "Sie arbeitet.", "Sie ist krank."], 0, "Le bus est en retard.", "The bus is late.")]),
 t("a1l2", "Ein Schild", "Bäckerei Sommer\nMontag bis Freitag: 7–18 Uhr\nSamstag: 7–13 Uhr\nSonntag geschlossen",
   [q("Sie möchten am Samstag um 15 Uhr Brot kaufen. Ist die Bäckerei offen?", ["Ja", "Nein"], 1, "Le samedi : jusqu'à 13 h.", "Saturday: until 1 pm."),
    q("Wann ist die Bäckerei geschlossen?", ["Am Montag", "Am Sonntag", "Am Freitag"], 1, "Sonntag geschlossen.", "Sonntag geschlossen.")]),
 t("a1l3", "Eine Anzeige", "Kleine Wohnung frei! 2 Zimmer, Küche, Bad, 40 m², 3. Stock. 450 Euro im Monat. Nähe Bahnhof. Rufen Sie ab 18 Uhr an.",
   [q("Wie viele Zimmer hat die Wohnung?", ["Drei", "Zwei", "Vier"], 1, "2 Zimmer (3. Stock = 3e étage).", "2 Zimmer (3. Stock = third floor)."),
    q("Wann soll man anrufen?", ["Ab 18 Uhr", "Bis 18 Uhr", "Am Morgen"], 0, "ab = à partir de.", "ab = from.")]),
 t("a1l4", "Mein Freund Karim", "Das ist Karim. Er ist 24 Jahre alt und kommt aus Tunesien. Er wohnt jetzt in Hamburg und arbeitet als Koch. Am Wochenende spielt er Fußball.",
   [q("Was ist Karim von Beruf?", ["Kellner", "Koch", "Lehrer"], 1, "« arbeitet als Koch ».", "'arbeitet als Koch'."),
    q("Wo wohnt er?", ["In Tunis", "In Berlin", "In Hamburg"], 2, "Il habite maintenant à Hambourg.", "He now lives in Hamburg.")]),
],
"hoeren": [
 t("a1h1", "Am Bahnhof", "Achtung an Gleis drei. Der Zug nach München fährt heute um vierzehn Uhr zehn von Gleis fünf.",
   [q("Von welchem Gleis fährt der Zug?", ["Gleis 3", "Gleis 5", "Gleis 10"], 1, "Changement : Gleis fünf.", "Changed to Gleis fünf."),
    q("Wohin fährt der Zug?", ["Nach München", "Nach Münster", "Nach Berlin"], 0, "nach München.", "nach München.")]),
 t("a1h2", "Im Supermarkt", "Liebe Kunden, heute kosten ein Kilo Äpfel nur ein Euro neunzig. Das Angebot gilt bis achtzehn Uhr.",
   [q("Was kostet ein Kilo Äpfel?", ["1,19 €", "1,90 €", "9,10 €"], 1, "ein Euro neunzig.", "ein Euro neunzig."),
    q("Bis wann gilt das Angebot?", ["Bis 8 Uhr", "Bis 18 Uhr", "Bis 19 Uhr"], 1, "achtzehn = 18.", "achtzehn = 18.")]),
 t("a1h3", "Eine Telefonansage", "Hallo, hier ist Frau Weber. Unser Termin ist nicht am Dienstag, sondern am Donnerstag um neun Uhr. Danke!",
   [q("Wann ist der Termin?", ["Dienstag, 9 Uhr", "Donnerstag, 9 Uhr", "Donnerstag, 10 Uhr"], 1, "nicht Dienstag, sondern Donnerstag.", "not Tuesday but Thursday.")]),
 t("a1h4", "Ein Gespräch", "Was möchtest du trinken? Einen Kaffee? Nein danke, ich trinke lieber einen Tee mit Zitrone.",
   [q("Was trinkt die Person?", ["Kaffee", "Tee", "Saft"], 1, "lieber einen Tee.", "lieber einen Tee.")]),
],
"schreiben": [
 w("a1s1", "Ein Formular", "Stellen Sie sich für eine Anmeldung im Deutschkurs vor.", ["Name und Alter", "Land und Wohnort", "Sprachen"], 20,
   "Ich heiße Amine Ben Ali und ich bin 25 Jahre alt. Ich komme aus Tunesien und wohne in Tunis. Ich spreche Arabisch, Französisch und ein bisschen Deutsch."),
 w("a1s2", "Eine Einladung", "Sie haben Geburtstag. Schreiben Sie an Ihren Freund Paul.", ["Warum schreiben Sie?", "Wann und wo ist die Party?", "Was soll Paul mitbringen?"], 25,
   "Lieber Paul, ich habe am Samstag Geburtstag und mache eine Party. Sie beginnt um 19 Uhr bei mir zu Hause. Bringst du bitte Getränke mit? Viele Grüße, Sara"),
 w("a1s3", "Ich komme zu spät", "Sie kommen nicht pünktlich zum Kurs. Schreiben Sie an Ihre Lehrerin.", ["Entschuldigung", "Grund", "Neue Uhrzeit"], 20,
   "Liebe Frau Klein, es tut mir leid, ich komme heute zu spät. Mein Zug hat Verspätung. Ich bin um 10 Uhr da. Viele Grüße, Ali"),
],
"sprechen": [
 s("a1p1", "Sich vorstellen", "Stellen Sie sich vor: Name, Alter, Land, Wohnort, Sprachen, Beruf, Hobby.", ["Ich heiße …", "Ich komme aus …", "Ich wohne in …", "Mein Hobby ist …"]),
 s("a1p2", "Fragen stellen: Essen", "Stellen Sie drei Fragen zum Thema Essen und antworten Sie.", ["Was isst du gern?", "Trinkst du Kaffee?", "Wann frühstückst du?"]),
 s("a1p3", "Bitten", "Bitten Sie höflich um drei Dinge (Stift, Wasser, Hilfe).", ["Kann ich bitte … haben?", "Gib mir bitte …", "Können Sie mir helfen?"]),
],
"mock": {
 "hoeren": [
  t("a1mh1", "Durchsage", "Liebe Fahrgäste, der Bus Nummer zwölf kommt heute zehn Minuten später.",
    [q("Welcher Bus kommt später?", ["Nummer 2", "Nummer 10", "Nummer 12"], 2, "Nummer zwölf.", "Nummer zwölf."),
     q("Wie viel später?", ["10 Minuten", "12 Minuten", "20 Minuten"], 0, "zehn Minuten.", "zehn Minuten.")]),
  t("a1mh2", "Anrufbeantworter", "Hallo Mira, hier ist Tom. Das Kino beginnt um zwanzig Uhr. Wir treffen uns um halb acht vor dem Kino.",
    [q("Wann treffen sie sich?", ["19:30", "20:00", "20:30"], 0, "halb acht = 7 h 30 (ici du soir).", "halb acht = 7:30 (evening)."),
     q("Wo treffen sie sich?", ["Im Café", "Vor dem Kino", "Zu Hause"], 1, "vor dem Kino.", "vor dem Kino.")])],
 "lesen": [
  t("a1ml1", "E-Mail", "Liebe Nadia, am Freitag habe ich frei. Wollen wir zusammen einkaufen gehen? Ich brauche neue Schuhe. Um 10 Uhr am Marktplatz? Deine Julia",
    [q("Wann hat Julia frei?", ["Am Montag", "Am Freitag", "Am Sonntag"], 1, "am Freitag.", "am Freitag."),
     q("Was braucht Julia?", ["Eine Jacke", "Schuhe", "Obst"], 1, "neue Schuhe.", "neue Schuhe.")]),
  t("a1ml2", "Aushang", "Das Schwimmbad ist vom 1. bis 15. August geschlossen. Ab 16. August sind wir wieder für Sie da.",
    [q("Kann man am 10. August schwimmen?", ["Ja", "Nein"], 1, "Fermé du 1er au 15.", "Closed from 1st to 15th."),
     q("Ab wann ist das Bad wieder offen?", ["1. August", "15. August", "16. August"], 2, "Ab 16. August.", "Ab 16. August.")])],
 "schreiben": w("a1ms", "Absage", "Ihre Freundin Eva lädt Sie ein. Sie können nicht kommen.", ["Dank", "Grund", "Neuer Vorschlag"], 25, "Liebe Eva, danke für die Einladung. Leider kann ich nicht kommen, denn ich muss lange arbeiten. Können wir uns am Sonntag treffen? Liebe Grüße, Ines"),
 "sprechen": s("a1mp", "Prüfung Sprechen", "Stellen Sie sich vor, stellen Sie zwei Fragen zum Thema Wochenende und machen Sie eine höfliche Bitte.", ["Ich heiße …", "Was machst du am Wochenende?", "Kannst du bitte …?"]),
},
}

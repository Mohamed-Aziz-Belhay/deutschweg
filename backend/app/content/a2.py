from .helpers import q, text_item as t, writing as w, speaking as s, grammar as g, vocab

LEVEL = {
"vocab": vocab("""
die Miete|le loyer|rent
der Vermieter|le propriétaire|landlord
der Umzug|le déménagement|move
die Bewerbung|la candidature|application
das Gehalt|le salaire|salary
der Kollege|le collègue|colleague
die Schicht|l'équipe, le poste (horaire)|shift
der Termin|le rendez-vous|appointment
die Gesundheit|la santé|health
die Erkältung|le rhume|cold
die Apotheke|la pharmacie|pharmacy
das Rezept|l'ordonnance, la recette|prescription, recipe
die Reise|le voyage|trip
die Verspätung|le retard|delay
der Flughafen|l'aéroport|airport
das Wetter|la météo|weather
die Kleidung|les vêtements|clothing
die Größe|la taille|size
die Rechnung|la facture, l'addition|bill
das Angebot|l'offre, la promotion|offer
die Einladung|l'invitation|invitation
die Erfahrung|l'expérience|experience
umziehen|déménager|to move house
sich bewerben|postuler|to apply
vereinbaren|convenir de|to arrange
absagen|annuler|to cancel
empfehlen|recommander|to recommend
sich erholen|se reposer|to recover
pünktlich|ponctuel|on time
günstig|bon marché|cheap
"""),
"grammar": [
 g("a2g1", "Le Perfekt", "The present perfect",
   "haben ou sein conjugué + participe II à la fin. sein pour le déplacement et le changement d'état.",
   "Conjugated haben or sein + past participle at the end. sein for movement and change of state.",
   ["Ich habe gearbeitet.", "Wir sind nach Sousse gefahren."],
   [q("Er ___ nach Berlin geflogen.", ["hat", "ist", "war"], 1, "Déplacement → sein.", "Movement → sein."),
    q("Ich habe das Buch ___.", ["gelesen", "gelest", "lesen"], 0, "lesen → gelesen.", "lesen → gelesen."),
    q("Wann ___ du aufgestanden?", ["hast", "bist", "wirst"], 1, "aufstehen → sein.", "aufstehen → sein.")]),
 g("a2g2", "Le datif", "The dative",
   "Après mit, nach, bei, seit, von, zu, aus : dem (m/n), der (f), den + -n (pl.).",
   "After mit, nach, bei, seit, von, zu, aus: dem (m/n), der (f), den + -n (pl.).",
   ["mit dem Bus", "bei der Arbeit", "mit den Kindern"],
   [q("Ich fahre mit ___ Zug.", ["den", "dem", "der"], 1, "mit + datif masculin.", "mit + masculine dative."),
    q("Sie kommt aus ___ Schweiz.", ["die", "dem", "der"], 2, "die Schweiz → aus der.", "die Schweiz → aus der."),
    q("Er hilft ___ Kollegen (Pl.).", ["die", "den", "der"], 1, "helfen + datif pluriel.", "helfen + dative plural.")]),
 g("a2g3", "weil et dass", "weil and dass",
   "Dans la subordonnée, le verbe conjugué va à la fin.", "In the subordinate clause the conjugated verb goes to the end.",
   ["Ich bleibe zu Hause, weil ich krank bin.", "Ich glaube, dass er kommt."],
   [q("Ich lerne Deutsch, weil …", ["ich will in Wien arbeiten.", "ich in Wien arbeiten will.", "will ich in Wien arbeiten."], 1, "Verbe conjugué à la fin.", "Conjugated verb at the end."),
    q("Er sagt, dass er keine Zeit ___.", ["hat", "haben", "habt"], 0, "3e personne : hat.", "3rd person: hat."),
    q("___ es regnet, nehme ich den Bus.", ["Dass", "Denn", "Weil"], 2, "Weil exprime la cause.", "Weil expresses cause.")]),
 g("a2g4", "Comparatif et superlatif", "Comparative and superlative",
   "Comparatif : -er + als. Superlatif : am …-sten. Irréguliers : gut, besser, am besten.",
   "Comparative: -er + als. Superlative: am …-sten. Irregular: gut, besser, am besten.",
   ["Berlin ist größer als Bonn.", "Das schmeckt am besten."],
   [q("Der Zug ist ___ als der Bus.", ["schnell", "schneller", "am schnellsten"], 1, "Comparatif + als.", "Comparative + als."),
    q("gut – besser – ___", ["am gutsten", "am besten", "am bessten"], 1, "Forme irrégulière.", "Irregular form."),
    q("Tee ist billiger ___ Kaffee.", ["wie", "als", "denn"], 1, "Après un comparatif : als.", "After a comparative: als.")]),
 g("a2g5", "Verbes de modalité", "Modal verbs",
   "können, müssen, dürfen, wollen, sollen, möchten : conjugués en 2e position, infinitif à la fin.",
   "können, müssen, dürfen, wollen, sollen, möchten: conjugated in 2nd position, infinitive at the end.",
   ["Ich muss heute arbeiten.", "Darf ich hier parken?"],
   [q("Hier ___ man nicht rauchen.", ["darf", "darfst", "dürfen"], 0, "man → darf.", "man → darf."),
    q("Ich ___ morgen früh aufstehen.", ["muss", "musst", "müssen"], 0, "ich muss.", "ich muss."),
    q("___ du schwimmen?", ["Kann", "Kannst", "Könnt"], 1, "du kannst.", "du kannst.")]),
],
"lesen": [
 t("a2l1", "Neue Arbeitszeiten", "Liebe Kolleginnen und Kollegen, ab dem 1. März beginnt die Frühschicht schon um 5:30 Uhr und endet um 14:00 Uhr. Die Spätschicht bleibt gleich. Wer Probleme mit der neuen Zeit hat, spricht bitte bis Freitag mit Frau Yilmaz.",
   [q("Was ändert sich?", ["Die Frühschicht", "Die Spätschicht", "Beide Schichten"], 0, "La Spätschicht reste identique.", "The late shift stays the same."),
    q("Was soll man bei Problemen tun?", ["Eine E-Mail an alle schreiben", "Bis Freitag mit Frau Yilmaz sprechen", "Am 1. März anrufen"], 1, "spricht bitte bis Freitag.", "speak by Friday.")]),
 t("a2l2", "Anzeige: Fahrrad", "Verkaufe mein Fahrrad, zwei Jahre alt, sehr guter Zustand. Ich ziehe nach London um und kann es nicht mitnehmen. Neu hat es 600 Euro gekostet, jetzt nur 250 Euro. Abholung in Köln.",
   [q("Warum verkauft die Person das Fahrrad?", ["Es ist kaputt.", "Sie zieht um.", "Sie braucht ein Auto."], 1, "Elle déménage à Londres.", "Moving to London."),
    q("Was kostet es jetzt?", ["600 €", "350 €", "250 €"], 2, "jetzt nur 250 Euro.", "now only 250 euros.")]),
 t("a2l3", "E-Mail vom Vermieter", "Sehr geehrter Herr Trabelsi, am Mittwoch zwischen 8 und 12 Uhr kommt ein Handwerker und repariert die Heizung. Bitte seien Sie zu Hause. Wenn das nicht geht, können Sie den Schlüssel bei Ihrer Nachbarin abgeben. Mit freundlichen Grüßen, M. Braun",
   [q("Was wird repariert?", ["Die Heizung", "Die Tür", "Der Herd"], 0, "die Heizung = le chauffage.", "die Heizung = heating."),
    q("Was kann Herr Trabelsi tun, wenn er nicht da ist?", ["Nichts", "Den Schlüssel der Nachbarin geben", "Am Abend anrufen"], 1, "Schlüssel bei der Nachbarin.", "Key with the neighbour.")]),
 t("a2l4", "Kursprogramm", "Kochkurs „Schnell und gesund“: vier Abende, immer donnerstags von 18 bis 21 Uhr. Preis: 80 Euro, Lebensmittel inklusive. Bitte bringen Sie eine Schürze mit. Anmeldung nur online.",
   [q("Was muss man mitbringen?", ["Lebensmittel", "Eine Schürze", "Geld für Essen"], 1, "Les aliments sont inclus.", "Food is included."),
    q("Wie meldet man sich an?", ["Telefonisch", "Im Kurs", "Im Internet"], 2, "nur online.", "online only.")]),
],
"hoeren": [
 t("a2h1", "Beim Arzt", "Praxis Doktor Fischer, guten Tag. Unsere Praxis ist vom dreiundzwanzigsten bis zum dreißigsten geschlossen. In dringenden Fällen gehen Sie bitte zu Doktor Hahn in der Gartenstraße.",
   [q("Was soll man in dringenden Fällen tun?", ["Zu Doktor Hahn gehen", "Später anrufen", "Zur Apotheke gehen"], 0, "Doktor Hahn, Gartenstraße.", "Doctor Hahn, Gartenstraße.")]),
 t("a2h2", "Wetterbericht", "Und nun das Wetter. Am Vormittag regnet es im Norden. Am Nachmittag wird es überall sonnig, bei Temperaturen bis zwanzig Grad.",
   [q("Wie ist das Wetter am Nachmittag?", ["Regnerisch", "Sonnig", "Windig"], 1, "überall sonnig.", "sunny everywhere."),
    q("Wie warm wird es maximal?", ["12 Grad", "20 Grad", "22 Grad"], 1, "zwanzig Grad.", "zwanzig = 20.")]),
 t("a2h3", "Am Telefon", "Hi Jonas, ich bin's, Selma. Ich schaffe es heute nicht zum Sport, mein Chef hat mich gebeten, länger zu bleiben. Gehen wir stattdessen am Samstagvormittag?",
   [q("Warum kommt Selma nicht?", ["Sie ist krank.", "Sie muss länger arbeiten.", "Sie hat keine Lust."], 1, "Son chef lui demande de rester.", "Her boss asked her to stay."),
    q("Was schlägt sie vor?", ["Samstagvormittag", "Freitagabend", "Sonntag"], 0, "Samstagvormittag.", "Saturday morning.")]),
 t("a2h4", "Im Kaufhaus", "Entschuldigung, haben Sie diese Jacke auch in Größe vierzig? Leider nur noch in Schwarz. In Blau bekommen wir sie erst nächste Woche wieder.",
   [q("Welche Farbe gibt es jetzt in Größe 40?", ["Blau", "Schwarz", "Grün"], 1, "nur noch in Schwarz.", "only in black.")]),
],
"schreiben": [
 w("a2s1", "Termin verschieben", "Sie haben einen Termin beim Zahnarzt, können aber nicht kommen. Schreiben Sie an die Praxis.", ["Welcher Termin?", "Warum können Sie nicht?", "Bitte um einen neuen Termin"], 35,
   "Sehr geehrte Damen und Herren, ich habe am Montag um 10 Uhr einen Termin. Leider kann ich nicht kommen, weil ich arbeiten muss. Können Sie mir bitte einen neuen Termin am Freitag geben? Mit freundlichen Grüßen, Youssef Haddad"),
 w("a2s2", "Nach dem Umzug", "Schreiben Sie einer Freundin über Ihre neue Wohnung.", ["Wie ist die Wohnung?", "Was gefällt Ihnen?", "Einladung"], 40,
   "Liebe Anna, ich bin letzte Woche umgezogen. Meine neue Wohnung ist sehr hell, liegt ruhig und hat zwei große Zimmer. Mir gefällt besonders der Balkon. Möchtest du mich am Sonntag besuchen? Wir können zusammen kochen. Liebe Grüße, Meriem"),
 w("a2s3", "Problem mit einer Bestellung", "Ihre Bestellung ist kaputt angekommen. Schreiben Sie an die Firma.", ["Was haben Sie bestellt?", "Was ist das Problem?", "Was möchten Sie?"], 35,
   "Sehr geehrte Damen und Herren, ich habe eine Lampe bestellt. Sie ist gestern angekommen, aber sie ist kaputt. Bitte schicken Sie mir so schnell wie möglich eine neue Lampe oder geben Sie mir das Geld zurück. Mit freundlichen Grüßen, K. Mansour"),
],
"sprechen": [
 s("a2p1", "Über sich sprechen", "Erzählen Sie über Ihren Alltag und Ihre Arbeit oder Ausbildung.", ["Normalerweise stehe ich um … auf.", "Ich arbeite als …", "Nach der Arbeit …"]),
 s("a2p2", "Alltagsgespräch: Reisen", "Sprechen Sie über Ihre letzte Reise: Wohin? Wie? Was haben Sie gemacht?", ["Letztes Jahr bin ich nach … gefahren.", "Ich habe … besucht.", "Am besten hat mir … gefallen."]),
 s("a2p3", "Etwas aushandeln", "Planen Sie mit einem Partner ein Geschenk für einen Kollegen und finden Sie einen Termin.", ["Wollen wir …?", "Ich schlage vor, dass …", "Das geht bei mir leider nicht.", "Einverstanden!"]),
],
"mock": {
 "hoeren": [
  t("a2mh1", "Durchsage am Flughafen", "Achtung Passagiere nach Wien. Der Flug hat fünfundvierzig Minuten Verspätung. Bitte gehen Sie jetzt zum Ausgang B sieben.",
    [q("Wie lange ist die Verspätung?", ["15 Minuten", "45 Minuten", "54 Minuten"], 1, "fünfundvierzig = 45.", "fünfundvierzig = 45."),
     q("Wohin sollen die Passagiere gehen?", ["Ausgang B7", "Ausgang D7", "Zum Schalter"], 0, "Ausgang B sieben.", "Gate B7.")]),
  t("a2mh2", "Nachricht", "Hallo Frau Ayari, hier Autohaus Koch. Ihr Auto ist fertig. Die Reparatur kostet hundertzwanzig Euro. Sie können es bis achtzehn Uhr abholen, morgen haben wir geschlossen.",
    [q("Was kostet die Reparatur?", ["102 €", "120 €", "220 €"], 1, "hundertzwanzig = 120.", "hundertzwanzig = 120."),
     q("Wann kann sie das Auto abholen?", ["Heute bis 18 Uhr", "Morgen bis 18 Uhr", "Heute ab 18 Uhr"], 0, "Demain : fermé.", "Closed tomorrow.")])],
 "lesen": [
  t("a2ml1", "Stellenanzeige", "Café am Park sucht Aushilfe für das Wochenende. Sie sind freundlich, mindestens 18 Jahre alt und sprechen etwas Deutsch. Erfahrung ist nicht nötig, wir zeigen Ihnen alles. 14 Euro pro Stunde. Kommen Sie persönlich vorbei, Montag bis Mittwoch ab 15 Uhr.",
    [q("Braucht man Erfahrung?", ["Ja", "Nein"], 1, "nicht nötig.", "not required."),
     q("Wie bewirbt man sich?", ["Per E-Mail", "Telefonisch", "Man geht persönlich hin."], 2, "persönlich vorbei.", "in person.")]),
  t("a2ml2", "Hausordnung", "Im Haus ist von 22 bis 6 Uhr Ruhezeit. Fahrräder dürfen nicht im Treppenhaus stehen, dafür gibt es den Keller. Den Müll bitte trennen: Papier in die blaue Tonne.",
    [q("Wo sollen Fahrräder stehen?", ["Im Treppenhaus", "Im Keller", "Vor der Tür"], 1, "im Keller.", "in the cellar."),
     q("In welche Tonne kommt Papier?", ["In die blaue", "In die gelbe", "In die braune"], 0, "blaue Tonne.", "blue bin.")])],
 "schreiben": w("a2ms", "An den Vermieter", "In Ihrer Wohnung funktioniert das warme Wasser nicht. Schreiben Sie an Ihren Vermieter.", ["Problem", "Seit wann?", "Wann sind Sie zu Hause?"], 40,
   "Sehr geehrter Herr Schulz, in meiner Wohnung gibt es seit Montag kein warmes Wasser. Können Sie bitte schnell einen Handwerker schicken? Ich bin von Montag bis Freitag jeden Tag ab 17 Uhr zu Hause. Vielen Dank. Mit freundlichen Grüßen, R. Gharbi"),
 "sprechen": s("a2mp", "Prüfung Sprechen", "1) Stellen Sie sich vor. 2) Erzählen Sie über Ihr Wochenende. 3) Verabreden Sie sich mit einem Freund.", ["Ich heiße …", "Am Wochenende habe ich …", "Hast du am … Zeit?"]),
},
}

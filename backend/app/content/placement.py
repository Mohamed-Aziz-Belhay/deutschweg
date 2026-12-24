from .helpers import q

_ = lambda level, *a: {**q(*a, "", ""), "level": level}
PLACEMENT = [
    _("A1", "Ich ___ Samir.", ["heiße", "heißt", "heißen"], 0),
    _("A1", "Woher ___ du?", ["kommt", "kommst", "komme"], 1),
    _("A1", "Das ist ___ Lampe.", ["ein", "einen", "eine"], 2),
    _("A1", "Ich habe ___ Bruder.", ["einen", "ein", "eine"], 0),
    _("A1", "„Halb neun“ ist …", ["9:30", "8:30", "9:15"], 1),
    _("A1", "___ Sie mir bitte helfen?", ["Sind", "Haben", "Können"], 2),
    _("A2", "Gestern ___ ich ins Kino gegangen.", ["habe", "bin", "war"], 1),
    _("A2", "Ich fahre mit ___ U-Bahn.", ["der", "die", "den"], 0),
    _("A2", "Ich komme nicht, weil ich krank ___.", ["habe", "werde sein", "bin"], 2),
    _("A2", "Anna ist ___ als Lisa.", ["groß", "größer", "am größten"], 1),
    _("A2", "Ich freue mich ___ das Wochenende.", ["auf", "an", "für"], 0),
    _("A2", "___ Sie das bitte wiederholen? (höflich)", ["Könnt", "Kann", "Könnten"], 2),
    _("B1.1", "Das ist der Mann, ___ ich geholfen habe.", ["den", "dem", "der"], 1),
    _("B1.1", "___ es regnete, gingen wir spazieren.", ["Obwohl", "Trotzdem", "Deshalb"], 0),
    _("B1.1", "Die Briefe ___ morgen verschickt.", ["sind geworden", "wird", "werden"], 2),
    _("B1.1", "Nachdem er gegessen ___, ging er schlafen.", ["hatte", "hat", "war"], 0),
]

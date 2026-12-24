/** emoji ou color : l'élément est dessiné à la position (x, y) ; sinon x, y est le numéro sur le dessin. */
export interface Part { de: string; fr: string; tn: string; x: number; y: number; emoji?: string; color?: string }
export type Group = 'groupBody' | 'groupHome' | 'groupWorld';
export interface Topic { group: Group; id: 'body' | 'face' | 'house' | 'clothes' | 'bike' | 'bedroom' | 'living' | 'kitchen' | 'bathroom' | 'colors' | 'animals' | 'transport'; title: string; box: string; parts: Part[] }

const p = (de: string, fr: string, tn: string, x: number, y: number): Part => ({ de, fr, tn, x, y });

/** Place les éléments en grille de 3 colonnes. */
const grid = (rows: [string, string, string, string][], kind: 'emoji' | 'color'): Part[] =>
  rows.map(([de, fr, tn, value], i) => ({ de, fr, tn, x: 50 + (i % 3) * 100, y: 50 + Math.floor(i / 3) * 95, [kind]: value }));

export const TOPICS: Topic[] = [
  { group: 'groupBody', id: 'body', title: 'Die Körperteile', box: '0 0 300 420', parts: [
    p('der Kopf', 'la tête', 'الراس', 150, 36), p('der Hals', 'le cou', 'الرقبة', 150, 87), p('die Schulter', "l'épaule", 'الكتف', 188, 104),
    p('die Brust', 'la poitrine', 'الصدر', 150, 132), p('der Bauch', 'le ventre', 'الكرش', 150, 182), p('der Arm', 'le bras', 'الذراع', 98, 134),
    p('der Ellbogen', 'le coude', 'المرفق', 224, 175), p('die Hand', 'la main', 'اليد', 241, 253), p('der Finger', 'le doigt', 'الصبع', 38, 286),
    p('das Bein', 'la jambe', 'الساق', 169, 260), p('das Knie', 'le genou', 'الركبة', 129, 303), p('der Fuß', 'le pied', 'القدم', 184, 398),
  ] },
  { group: 'groupBody', id: 'face', title: 'Das Gesicht', box: '0 0 300 400', parts: [
    p('die Haare', 'les cheveux', 'الشعر', 150, 82), p('die Stirn', 'le front', 'الجبين', 150, 135), p('die Augenbraue', 'le sourcil', 'الحاجب', 112, 153),
    p('das Auge', "l'œil", 'العين', 186, 178), p('das Ohr', "l'oreille", 'الوذن', 248, 200), p('die Nase', 'le nez', 'الخشم', 150, 218),
    p('die Wange', 'la joue', 'الخدّ', 96, 228), p('der Mund', 'la bouche', 'الفم', 150, 262), p('das Kinn', 'le menton', 'الذقن', 150, 305),
    p('der Hals', 'le cou', 'الرقبة', 150, 355),
  ] },
  { group: 'groupHome', id: 'house', title: 'Das Haus', box: '0 0 300 400', parts: [
    p('das Dach', 'le toit', 'السقف (القرمود)', 92, 100), p('der Schornstein', 'la cheminée', 'المدخنة', 214, 68), p('das Fenster', 'la fenêtre', 'الشبّاك', 150, 105),
    p('das Schlafzimmer', 'la chambre', 'بيت النوم', 95, 182), p('das Badezimmer', 'la salle de bain', 'بيت البانو', 205, 182),
    p('die Küche', 'la cuisine', 'الكوجينة', 72, 290), p('das Wohnzimmer', 'le salon', 'الصالة', 222, 290), p('die Tür', 'la porte', 'الباب', 150, 335),
    p('der Garten', 'le jardin', 'الجنينة', 20, 372), p('der Baum', "l'arbre", 'الشجرة', 281, 310),
  ] },
  { group: 'groupBody', id: 'clothes', title: 'Die Kleidung', box: '0 0 300 400', parts: [
    p('der Hut', 'le chapeau', 'الشابو', 75, 62), p('der Schal', "l'écharpe", 'الكاشكول', 225, 45), p('das T-Shirt', 'le t-shirt', 'المريول', 75, 148),
    p('die Jacke', 'la veste', 'الفيستة', 225, 148), p('die Hose', 'le pantalon', 'السروال', 75, 235), p('das Kleid', 'la robe', 'الروبة', 225, 248),
    p('die Schuhe', 'les chaussures', 'الصبّاط', 75, 352), p('die Socken', 'les chaussettes', 'الكلاسط', 225, 350),
  ] },
  { group: 'groupWorld', id: 'bike', title: 'Das Fahrrad', box: '0 0 300 240', parts: [
    p('der Sattel', 'la selle', 'السرج', 118, 72), p('der Lenker', 'le guidon', 'القيدون', 196, 66), p('die Klingel', 'la sonnette', 'الناقوس', 228, 50),
    p('die Lampe', 'la lampe', 'الضو', 236, 96), p('der Rahmen', 'le cadre', 'الكادر', 165, 90), p('die Kette', 'la chaîne', 'السلسلة', 104, 170),
    p('das Pedal', 'la pédale', 'البيدال', 142, 186), p('das Rad', 'la roue', 'العجلة', 230, 160), p('der Reifen', 'le pneu', 'البنو', 31, 122),
  ] },
  { group: 'groupHome', id: 'bedroom', title: 'Das Schlafzimmer', box: '0 0 300 260', parts: [
    p('das Bett', 'le lit', 'الفرش', 130, 209), p('das Kissen', "l'oreiller", 'المخدّة', 70, 156), p('die Decke', 'la couverture', 'الغطا', 165, 164),
    p('der Schrank', "l'armoire", 'الخزانة', 255, 130), p('der Nachttisch', 'la table de nuit', 'طاولة الفرش', 24, 196),
    p('die Lampe', 'la lampe', 'الضو', 24, 140), p('das Fenster', 'la fenêtre', 'الشبّاك', 125, 70), p('der Teppich', 'le tapis', 'الزربية', 190, 240),
  ] },
  { group: 'groupHome', id: 'living', title: 'Das Wohnzimmer', box: '0 0 300 260', parts: [
    p('das Sofa', 'le canapé', 'الفوتاي الكبير', 80, 160), p('der Sessel', 'le fauteuil', 'الفوتاي', 262, 170), p('der Tisch', 'la table', 'الطاولة', 110, 212),
    p('der Fernseher', 'la télévision', 'التلفزة', 200, 130), p('das Regal', "l'étagère", 'الرفّ', 236, 56), p('das Bild', 'le tableau', 'التصويرة', 80, 60),
    p('die Lampe', 'la lampe', 'الضو', 150, 40), p('der Teppich', 'le tapis', 'الزربية', 215, 240),
  ] },
  { group: 'groupHome', id: 'kitchen', title: 'Die Küche', box: '0 0 300 260', parts: [
    p('der Kühlschrank', 'le réfrigérateur', 'الفريجيدار', 40, 120), p('der Herd', 'la cuisinière', 'الكوزينيار', 112, 134), p('der Backofen', 'le four', 'الفور', 112, 184),
    p('die Spüle', "l'évier", 'اللافابو متاع الكوجينة', 180, 134), p('der Schrank', 'le placard', 'الخزانة', 180, 45), p('der Topf', 'la casserole', 'الطنجرة', 100, 108),
    p('der Tisch', 'la table', 'الطاولة', 253, 178), p('der Stuhl', 'la chaise', 'الكرسي', 232, 224),
  ] },
  { group: 'groupHome', id: 'bathroom', title: 'Das Badezimmer', box: '0 0 300 260', parts: [
    p('die Badewanne', 'la baignoire', 'البانو', 70, 190), p('die Dusche', 'la douche', 'الدوش', 40, 62), p('das Waschbecken', 'le lavabo', 'اللافابو', 170, 146),
    p('der Spiegel', 'le miroir', 'المرايا', 170, 72), p('die Toilette', 'les toilettes', 'بيت الراحة', 254, 190), p('das Handtuch', 'la serviette', 'المنشفة', 254, 86),
  ] },
  { group: 'groupWorld', id: 'colors', title: 'Die Farben', box: '0 0 300 390', parts: grid([
    ['rot', 'rouge', 'أحمر', '#e03131'], ['blau', 'bleu', 'أزرق', '#1c64d9'], ['grün', 'vert', 'أخضر', '#2f9e44'],
    ['gelb', 'jaune', 'أصفر', '#ffd43b'], ['orange', 'orange', 'برتقالي', '#f76707'], ['lila', 'violet', 'بنفسجي', '#7048e8'],
    ['rosa', 'rose', 'روز', '#f783ac'], ['schwarz', 'noir', 'أكحل', '#111111'], ['weiß', 'blanc', 'أبيض', '#ffffff'],
    ['braun', 'marron', 'بنّي', '#8d5524'], ['grau', 'gris', 'رمادي', '#909296'], ['beige', 'beige', 'بيج', '#e8d3a8'],
  ], 'color') },
  { group: 'groupWorld', id: 'animals', title: 'Die Tiere', box: '0 0 300 390', parts: grid([
    ['der Hund', 'le chien', 'الكلب', '🐕'], ['die Katze', 'le chat', 'القطّوس', '🐈'], ['das Pferd', 'le cheval', 'الحصان', '🐎'],
    ['die Kuh', 'la vache', 'البقرة', '🐄'], ['das Schaf', 'le mouton', 'العلّوش', '🐑'], ['der Vogel', "l'oiseau", 'العصفور', '🐦'],
    ['der Fisch', 'le poisson', 'الحوتة', '🐟'], ['der Löwe', 'le lion', 'السبع', '🦁'], ['der Elefant', "l'éléphant", 'الفيل', '🐘'],
    ['das Kamel', 'le chameau', 'الجمل', '🐫'], ['das Huhn', 'la poule', 'الدجاجة', '🐔'], ['die Maus', 'la souris', 'الفار', '🐁'],
  ], 'emoji') },
  { group: 'groupWorld', id: 'transport', title: 'Die Verkehrsmittel', box: '0 0 300 390', parts: grid([
    ['das Auto', 'la voiture', 'الكرهبة', '🚗'], ['der Bus', 'le bus', 'الكار', '🚌'], ['der Zug', 'le train', 'التران', '🚆'],
    ['die U-Bahn', 'le métro', 'الميترو', '🚇'], ['die Straßenbahn', 'le tramway', 'الترامواي', '🚊'], ['das Taxi', 'le taxi', 'التاكسي', '🚕'],
    ['das Flugzeug', "l'avion", 'الطيّارة', '✈️'], ['das Schiff', 'le bateau', 'البابور', '🚢'], ['das Fahrrad', 'le vélo', 'البسكلات', '🚲'],
    ['das Motorrad', 'la moto', 'الموتور', '🏍️'], ['der Lastwagen', 'le camion', 'الكميونة', '🚚'], ['der Hubschrauber', "l'hélicoptère", 'المروحية', '🚁'],
  ], 'emoji') },
];

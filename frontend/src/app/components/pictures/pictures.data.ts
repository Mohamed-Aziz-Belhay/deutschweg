export interface Part { de: string; fr: string; tn: string; x: number; y: number }
export interface Topic { id: 'body' | 'face' | 'house' | 'clothes' | 'bike'; title: string; box: string; parts: Part[] }

const p = (de: string, fr: string, tn: string, x: number, y: number): Part => ({ de, fr, tn, x, y });

export const TOPICS: Topic[] = [
  { id: 'body', title: 'Die Körperteile', box: '0 0 300 420', parts: [
    p('der Kopf', 'la tête', 'الراس', 150, 36), p('der Hals', 'le cou', 'الرقبة', 150, 87), p('die Schulter', "l'épaule", 'الكتف', 188, 104),
    p('die Brust', 'la poitrine', 'الصدر', 150, 132), p('der Bauch', 'le ventre', 'الكرش', 150, 182), p('der Arm', 'le bras', 'الذراع', 98, 134),
    p('der Ellbogen', 'le coude', 'المرفق', 224, 175), p('die Hand', 'la main', 'اليد', 241, 253), p('der Finger', 'le doigt', 'الصبع', 38, 286),
    p('das Bein', 'la jambe', 'الساق', 169, 260), p('das Knie', 'le genou', 'الركبة', 129, 303), p('der Fuß', 'le pied', 'القدم', 184, 398),
  ] },
  { id: 'face', title: 'Das Gesicht', box: '0 0 300 400', parts: [
    p('die Haare', 'les cheveux', 'الشعر', 150, 82), p('die Stirn', 'le front', 'الجبين', 150, 135), p('die Augenbraue', 'le sourcil', 'الحاجب', 112, 153),
    p('das Auge', "l'œil", 'العين', 186, 178), p('das Ohr', "l'oreille", 'الوذن', 248, 200), p('die Nase', 'le nez', 'الخشم', 150, 218),
    p('die Wange', 'la joue', 'الخدّ', 96, 228), p('der Mund', 'la bouche', 'الفم', 150, 262), p('das Kinn', 'le menton', 'الذقن', 150, 305),
    p('der Hals', 'le cou', 'الرقبة', 150, 355),
  ] },
  { id: 'house', title: 'Das Haus', box: '0 0 300 400', parts: [
    p('das Dach', 'le toit', 'السقف (القرمود)', 92, 100), p('der Schornstein', 'la cheminée', 'المدخنة', 214, 68), p('das Fenster', 'la fenêtre', 'الشبّاك', 150, 105),
    p('das Schlafzimmer', 'la chambre', 'بيت النوم', 95, 182), p('das Badezimmer', 'la salle de bain', 'بيت البانو', 205, 182),
    p('die Küche', 'la cuisine', 'الكوجينة', 72, 290), p('das Wohnzimmer', 'le salon', 'الصالة', 222, 290), p('die Tür', 'la porte', 'الباب', 150, 335),
    p('der Garten', 'le jardin', 'الجنينة', 20, 372), p('der Baum', "l'arbre", 'الشجرة', 281, 310),
  ] },
  { id: 'clothes', title: 'Die Kleidung', box: '0 0 300 400', parts: [
    p('der Hut', 'le chapeau', 'الشابو', 75, 62), p('der Schal', "l'écharpe", 'الكاشكول', 225, 45), p('das T-Shirt', 'le t-shirt', 'المريول', 75, 148),
    p('die Jacke', 'la veste', 'الفيستة', 225, 148), p('die Hose', 'le pantalon', 'السروال', 75, 235), p('das Kleid', 'la robe', 'الروبة', 225, 248),
    p('die Schuhe', 'les chaussures', 'الصبّاط', 75, 352), p('die Socken', 'les chaussettes', 'الكلاسط', 225, 350),
  ] },
  { id: 'bike', title: 'Das Fahrrad', box: '0 0 300 240', parts: [
    p('der Sattel', 'la selle', 'السرج', 118, 72), p('der Lenker', 'le guidon', 'القيدون', 196, 66), p('die Klingel', 'la sonnette', 'الناقوس', 228, 50),
    p('die Lampe', 'la lampe', 'الضو', 236, 96), p('der Rahmen', 'le cadre', 'الكادر', 165, 90), p('die Kette', 'la chaîne', 'السلسلة', 104, 170),
    p('das Pedal', 'la pédale', 'البيدال', 142, 186), p('das Rad', 'la roue', 'العجلة', 230, 160), p('der Reifen', 'le pneu', 'البنو', 31, 122),
  ] },
];

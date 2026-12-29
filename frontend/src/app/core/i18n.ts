import { Injectable, signal, effect, Pipe, PipeTransform, inject } from '@angular/core';

import { TN } from './i18n.tn';

export type Lang = 'fr' | 'tn';

// key: [français, english]
const TEXT: Record<string, [string, string]> = {
  home: ['Accueil', 'Home'], learn: ['Apprendre', 'Learn'], cards: ['Cartes', 'Flashcards'], tools: ['Outils', 'Tools'],
  dashboard: ['Mon suivi', 'My progress'], login: ['Connexion', 'Sign in'], logout: ['Déconnexion', 'Sign out'], register: ['Créer un compte', 'Create account'],
  hero: ["L'allemand, de zéro jusqu'à l'examen.", 'German, from zero to exam day.'],
  heroSub: ['Entraînez Lesen, Hören, Schreiben et Sprechen de A1 à B1.1, avec des exercices originaux au format telc.', 'Train Lesen, Hören, Schreiben and Sprechen from A1 to B1.1 with original telc-style exercises.'],
  start: ['Commencer gratuitement', 'Start for free'],
  lesenD: ['Textes courts et questions corrigées.', 'Short texts with corrected questions.'], hoerenD: ['Écoutez, répondez, puis lisez le script.', 'Listen, answer, then read the script.'],
  schreibenD: ['Messages et e-mails avec correction.', 'Messages and emails with feedback.'], sprechenD: ['Parlez au micro et évaluez-vous.', 'Speak into the mic and get feedback.'],
  disclaimer: ["Site indépendant, non affilié à telc ni au Goethe-Institut.", 'Independent site, not affiliated with telc or Goethe-Institut.'],
  name: ['Nom', 'Name'], email: ['E-mail', 'Email'], password: ['Mot de passe', 'Password'], passwordHint: ['8 caractères minimum.', '8 characters minimum.'],
  namePh: ['Votre nom complet', 'Your full name'], emailPh: ['exemple@mail.com', 'example@mail.com'], passwordPh: ['Votre mot de passe', 'Your password'],
  showPassword: ['Afficher le mot de passe', 'Show password'], hidePassword: ['Masquer le mot de passe', 'Hide password'],
  loginSub: ['Heureux de vous revoir.', 'Welcome back.'], registerSub: ['Commencez à apprendre l’allemand.', 'Start learning German.'],
  forgotSub: ['Indiquez votre e-mail pour recevoir un lien.', 'Enter your email to receive a link.'],
  noAccount: ['Pas encore de compte ?', 'No account yet?'], hasAccount: ['Déjà un compte ?', 'Already have an account?'],
  wrongLogin: ['E-mail ou mot de passe incorrect.', 'Wrong email or password.'], emailTaken: ['Cet e-mail est déjà utilisé.', 'This email is already registered.'],
  locked: ['Verrouillé : réussissez l’examen du niveau précédent', 'Locked: pass the previous level exam'],
  grammar: ['Grammaire', 'Grammar'], vocab: ['Vocabulaire', 'Vocabulary'], mock: ['Examen blanc', 'Mock exam'], placement: ['Test de niveau', 'Placement test'],
  check: ['Corriger', 'Check'], back: ['Retour', 'Back'], retry: ['Recommencer', 'Try again'], listen: ['Écouter', 'Listen'], slow: ['Lentement', 'Slowly'],
  script: ['Script', 'Transcript'], answer: ['Votre réponse', 'Your answer'], dictate: ['Dicter au micro', 'Dictate'], stop: ['Arrêter', 'Stop'],
  noMic: ['Dictée non disponible dans ce navigateur (essayez Chrome). Parlez à voix haute puis écrivez.', 'Dictation is not available in this browser (try Chrome). Speak aloud, then type.'],
  selfRate: ['Auto-évaluation (utilisée si la correction IA est indisponible)', 'Self-rating (used when AI grading is unavailable)'],
  words: ['mots', 'words'], minimum: ['minimum', 'minimum'], phrases: ['Phrases utiles', 'Useful phrases'], model: ['Exemple de réponse', 'Model answer'],
  self: ['auto-évalué', 'self-rated'], score: ['Score', 'Score'], passed: ['Réussi ! 🎉', 'Passed! 🎉'], failed: ['Pas encore : il faut 36 points sur 60.', 'Not yet: you need 36 of 60 points.'],
  unlocked: ['Niveau débloqué', 'Level unlocked'], mockInfo: ['Format inspiré de telc : 4 parties de 15 points, réussite à 36/60. Sans correction IA, il faut aussi 18/30 en lecture et écoute.', 'telc-inspired format: 4 parts of 15 points, pass at 36/60. Without AI grading you also need 18/30 in reading and listening.'],
  time: ['Temps écoulé', 'Time spent'], yourLevel: ['Votre niveau', 'Your level'],   exercises: ['Exercices faits', 'Exercises done'], average: ['Moyenne', 'Average'], streak: ['Jours de suite', 'Day streak'], week: ['Cette semaine', 'This week'],
  goal: ['Mon objectif', 'My goal'], target: ['Niveau visé', 'Target level'], examDate: ['Date de l’examen', 'Exam date'], weekly: ['Exercices par semaine', 'Exercises per week'],
  save: ['Enregistrer', 'Save'], saved: ['Enregistré', 'Saved'], daysLeft: ['jours avant l’examen', 'days until the exam'],
  skills: ['Performance par compétence', 'Performance by skill'], evolution: ['Évolution', 'Evolution'], history: ['Derniers résultats', 'Latest results'],
  empty: ['Faites un premier exercice pour voir vos résultats.', 'Do a first exercise to see your results.'],
  flip: ['Toucher pour retourner', 'Tap to flip'], knew: ['Je savais', 'I knew it'], again: ['À revoir', 'Again'],
  due: ['à réviser', 'to review'], mastered: ['maîtrisées', 'mastered'], done: ['Bravo, rien à réviser pour le moment.', 'Well done, nothing to review right now.'],
  addWord: ['Ajouter mon mot', 'Add my word'], german: ['Mot allemand', 'German word'], meaning: ['Signification', 'Meaning'],
  translate: ['Traduire', 'Translate'], summary: ['Résumé', 'Summary'], summarize: ['Résumer', 'Summarise'],
  pasteText: ['Collez un texte allemand (40 à 4000 caractères)', 'Paste a German text (40 to 4000 characters)'],
  ask: ['Posez votre question…', 'Ask your question…'], send: ['Envoyer', 'Send'], tutor: ['Tuteur IA', 'AI tutor'],
  theme: ['Mode clair ou sombre', 'Light or dark mode'],
  forgot: ['Mot de passe oublié ?', 'Forgot password?'], sendLink: ['Recevoir le lien', 'Send me the link'],
  forgotSent: ['Si un compte existe pour cette adresse, un lien vient d’être envoyé. Vérifiez aussi les spams.', 'If an account exists for this address, a link has been sent. Check your spam folder too.'],
  newPassword: ['Nouveau mot de passe', 'New password'], badLink: ['Lien invalide ou expiré. Demandez-en un nouveau.', 'Invalid or expired link. Request a new one.'],
  examNo: ['Sujet', 'Paper'],
  pictures: ['Images', 'Pictures'], explore: ['Découvrir', 'Explore'], quiz: ['Quiz', 'Quiz'], tapPart: ['Touchez un numéro pour entendre le mot.', 'Tap a number to hear the word.'],
  groupBody: ['Corps', 'Body'], groupHome: ['Maison', 'Home'], groupWorld: ['Monde', 'World'], groupSchool: ['École', 'School'], groupGermany: ['Allemagne', 'Germany'],
  course: ['Cours PDF', 'PDF course'], downloadPdf: ['Télécharger en PDF', 'Download PDF'], pdfHelp: ['Dans la fenêtre qui s’ouvre, choisissez « Enregistrer au format PDF ».', 'In the window that opens, choose “Save as PDF”.'],
  privacy: ['Confidentialité', 'Privacy'], deleteAccount: ['Supprimer mon compte', 'Delete my account'],
  deleteWarn: ['Votre compte, vos résultats et vos cartes seront effacés définitivement.', 'Your account, results and cards will be erased for good.'],
  confirmDelete: ['Oui, supprimer définitivement', 'Yes, delete permanently'], wrongPassword: ['Mot de passe incorrect.', 'Wrong password.'],
  madeBy: ['Développé par', 'Developed by'], rights: ['Tous droits réservés.', 'All rights reserved.'],
  games: ['Jeux', 'Games'], artikelGame: ['Der, die ou das ?', 'Der, die or das?'], memoryGame: ['Memory', 'Memory'], scrambleGame: ['Mot mélangé', 'Word scramble'],
  next: ['Suivant', 'Next'], newGame: ['Nouvelle partie', 'New game'], correct: ['Bravo !', 'Correct!'], wrong: ['Raté :', 'Wrong:'], moves: ['Coups', 'Moves'], clear: ['Effacer', 'Clear'],
};

@Injectable({ providedIn: 'root' })
export class I18n {
  readonly lang = signal<Lang>(read('lang') === 'tn' ? 'tn' : 'fr');
  /** Langue des leçons : pas encore traduites en tunisien. */
  readonly content = signal<'fr' | 'en'>('fr').asReadonly();
  readonly theme = signal(read('theme') ?? (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));
  constructor() {
    effect(() => {
      const tn = this.lang() === 'tn';
      document.documentElement.lang = tn ? 'ar-TN' : 'fr';
      document.documentElement.dir = tn ? 'rtl' : 'ltr';
      write('lang', this.lang());
    });
    effect(() => { document.documentElement.dataset['theme'] = this.theme(); write('theme', this.theme()); });
  }
  /** Sens d'un mot : en tunisien s'il existe, sinon en français. */
  meaning(w: { fr: string; tn?: string }): string { return (this.lang() === 'tn' && w.tn) || w.fr; }
  t(key: string): string { return (this.lang() === 'tn' ? TN[key] : undefined) ?? TEXT[key]?.[0] ?? key; }
}

export function read(key: string): string | null { try { return localStorage.getItem(key); } catch { return null; } }
export function write(key: string, value: string | null) {
  try { value === null ? localStorage.removeItem(key) : localStorage.setItem(key, value); } catch { /* private mode */ }
}

@Pipe({ name: 't', pure: false })
export class T implements PipeTransform {
  private i18n = inject(I18n);
  transform(key: string) { return this.i18n.t(key); }
}

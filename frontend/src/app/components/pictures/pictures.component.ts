import { Component, OnDestroy, inject, signal } from '@angular/core';
import { I18n, T } from '../../core/i18n';
import { speak } from '../../core/speech';
import { BORDERS } from './germany.map';
import { Group, Part, TOPICS, Topic } from './pictures.data';

/** Images légendées : on touche un numéro pour entendre le mot, ou on joue à le retrouver. */
@Component({
  imports: [T],
  templateUrl: './pictures.component.html',
  styleUrl: './pictures.component.css',
})
export class Pictures implements OnDestroy {
  i18n = inject(I18n);
  groups: Group[] = ['groupBody', 'groupHome', 'groupSchool', 'groupGermany', 'groupWorld'];
  borders = BORDERS;
  topic = signal<Topic>(TOPICS[0]);
  selected = signal<Part | null>(null);
  quiz = signal(false);
  queue = signal<Part[]>([]);
  score = signal(0);
  asked = signal(0);
  feedback = signal<boolean | null>(null);

  topicsOf(g: Group) { return TOPICS.filter((t) => t.group === g); }
  chooseGroup(g: Group) { this.choose(this.topicsOf(g)[0]); }

  choose(t: Topic) { this.topic.set(t); this.selected.set(null); if (this.quiz()) this.start(); }

  setQuiz(on: boolean) {
    this.quiz.set(on);
    this.selected.set(null);
    if (on) this.start();
  }

  start() {
    const q = [...this.topic().parts];
    for (let i = q.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [q[i], q[j]] = [q[j], q[i]]; }
    this.queue.set(q);
    this.score.set(0); this.asked.set(0); this.feedback.set(null); this.selected.set(null);
  }

  /** Sur une grille, le numéro est dans le coin pour ne pas cacher l'élément. */
  pinX(p: Part) { return p.color || p.emoji ? p.x - 30 : p.x; }
  pinY(p: Part) { return p.color || p.emoji ? p.y - 28 : p.y; }

  tap(part: Part) {
    if (!this.quiz()) { this.selected.set(part); speak(part.de); return; }
    const target = this.queue()[0];
    if (!target) return;
    const ok = part === target;
    this.feedback.set(ok);
    this.selected.set(target);
    this.asked.update((n) => n + 1);
    if (ok) this.score.update((s) => s + 1);
    speak(target.de);
    this.queue.update((q) => q.slice(1));
  }

  ngOnDestroy() { speechSynthesis.cancel(); }
}

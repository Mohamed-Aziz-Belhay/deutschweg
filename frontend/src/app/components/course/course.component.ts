import { Component, inject, signal } from '@angular/core';
import { Api, Item, Word, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';

interface Course { vocab: Word[]; grammar: Item[]; lesen: Item[]; schreiben: Item[]; sprechen: Item[] }

/** Le cours d'un niveau sur une page, à enregistrer en PDF avec la fenêtre d'impression du navigateur. */
@Component({
  imports: [T],
  templateUrl: './course.component.html',
  styleUrl: './course.component.css',
})
export class CoursePage {
  private api = inject(Api);
  i18n = inject(I18n);
  levels = signal<{ id: string; locked: boolean }[]>([]);
  level = signal('A1');
  course = signal<Course | null>(null);
  error = signal('');

  constructor() {
    this.api.get<{ id: string; locked: boolean }[]>('/levels').subscribe((l) => this.levels.set(l));
    this.select('A1');
  }

  select(id: string) {
    this.level.set(id);
    this.course.set(null);
    this.error.set('');
    this.api.get<Course>(`/levels/${id}`).subscribe({
      next: (c) => this.course.set(c),
      error: (e) => this.error.set(errorText(e)),
    });
  }

  title(it: Item) { return typeof it.title === 'string' ? it.title : it.title[this.i18n.content()]; }
  phrases(c: Course) { return [...c.schreiben, ...c.sprechen].filter((i) => i.phrases?.length); }

  download() {
    const before = document.title;
    document.title = `DeutschWeg-cours-${this.level()}`; // nom de fichier proposé par le navigateur
    addEventListener('afterprint', () => (document.title = before), { once: true });
    print();
  }
}

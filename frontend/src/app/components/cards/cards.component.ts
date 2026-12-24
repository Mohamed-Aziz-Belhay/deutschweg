import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Api, Word, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';
import { speak } from '../../core/speech';

@Component({
  imports: [FormsModule, T],
  templateUrl: './cards.component.html',
  styleUrl: './cards.component.css',
})
export class Cards {
  private api = inject(Api);
  i18n = inject(I18n);
  say = speak;
  due = signal<Word[]>([]);
  total = signal(0);
  mastered = signal(0);
  flipped = signal(false);
  loaded = signal(false);
  message = signal('');
  de = ''; meaning = '';
  constructor() { this.load(); }
  load() {
    this.api.get<{ due: Word[]; total: number; mastered: number }>('/cards').subscribe((d) => {
      this.due.set(d.due); this.total.set(d.total); this.mastered.set(d.mastered); this.loaded.set(true);
    });
  }
  review(w: Word, known: boolean) {
    this.api.post('/cards/review', { de: w.de, known }).subscribe(() => {
      this.flipped.set(false);
      this.due.update((d) => d.slice(1));
      if (!this.due().length) this.load();
    });
  }
  add() {
    this.api.post('/cards', { de: this.de, meaning: this.meaning }).subscribe({
      next: () => { this.message.set(this.i18n.t('saved')); this.de = this.meaning = ''; this.load(); },
      error: (e) => this.message.set(errorText(e)),
    });
  }
}

import { Component, OnDestroy, OnInit, inject, input, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Api, Detail, Item, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';
import { OpenAnswer } from '../open-answer/open-answer.component';
import { Questions, complete } from '../questions/questions.component';
import { speak } from '../../core/speech';

@Component({
  imports: [RouterLink, T, Questions, OpenAnswer],
  templateUrl: './exercise.component.html',
  styleUrl: './exercise.component.css',
})
export class Exercise implements OnInit, OnDestroy {
  private api = inject(Api);
  i18n = inject(I18n);
  level = input.required<string>();
  skill = input.required<string>();
  id = input.required<string>();
  item = signal<Item | null>(null);
  result = signal<{ percent: number; details?: Detail[]; feedback?: string; model?: string; self_assessed?: boolean } | null>(null);
  answers = signal<number[]>([]);
  text = signal('');
  rating = signal(50);
  busy = signal(false);
  error = signal('');
  ngOnInit() {
    this.api.get<any>(`/levels/${this.level()}`).subscribe({
      next: (c) => this.item.set(c[this.skill()]?.find((i: Item) => i.id === this.id()) ?? null),
      error: (e) => this.error.set(errorText(e)),
    });
  }
  title(it: Item) { return typeof it.title === 'string' ? it.title : it.title[this.i18n.content()]; }
  play(it: Item, rate: number) { speak(it.text!, rate); }
  ready(it: Item) { return it.questions ? complete(this.answers(), it.questions.length) : !!this.text().trim(); }
  submit(it: Item) {
    this.busy.set(true);
    this.error.set('');
    const body = it.questions ? { answers: this.answers() } : { text: this.text(), self_percent: this.rating(), lang: this.i18n.lang() };
    this.api.post<any>(`/levels/${this.level()}/${this.skill()}/${this.id()}`, body).subscribe({
      next: (r) => { this.result.set(r); this.busy.set(false); },
      error: (e) => { this.error.set(errorText(e)); this.busy.set(false); },
    });
  }
  reset() { this.result.set(null); this.answers.set([]); this.text.set(''); }
  ngOnDestroy() { speechSynthesis.cancel(); }
}

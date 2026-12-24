import { Component, OnDestroy, OnInit, inject, input, signal, WritableSignal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Api, Item, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';
import { OpenAnswer } from '../open-answer/open-answer.component';
import { Questions, complete } from '../questions/questions.component';
import { speak } from '../../core/speech';

@Component({
  imports: [RouterLink, T, Questions, OpenAnswer],
  templateUrl: './exam.component.html',
  styleUrl: './exam.component.css',
})
export class Exam implements OnInit, OnDestroy {
  private api = inject(Api);
  private i18n = inject(I18n);
  level = input.required<string>();
  exam = signal<{ hoeren: Item[]; lesen: Item[]; schreiben: Item; sprechen: Item; variants: number } | null>(null);
  result = signal<any>(null);
  error = signal('');
  busy = signal(false);
  minutes = signal(0);
  variant = signal(0);
  hoeren: WritableSignal<number[]>[] = [];
  lesen: WritableSignal<number[]>[] = [];
  writeText = signal(''); writeRating = signal(50);
  speakText = signal(''); speakRating = signal(50);
  private timer = setInterval(() => !this.result() && this.minutes.update((m) => m + 1), 60000);
  ngOnInit() { this.load(0); }
  load(variant: number) {
    speechSynthesis.cancel();
    this.api.get<any>(`/exams/${this.level()}?variant=${variant}`).subscribe({
      next: (e) => {
        this.hoeren = e.hoeren.map(() => signal<number[]>([]));
        this.lesen = e.lesen.map(() => signal<number[]>([]));
        this.writeText.set(''); this.speakText.set('');
        this.result.set(null); this.error.set(''); this.minutes.set(0);
        this.variant.set(variant);
        this.exam.set(e);
      },
      error: (e) => this.error.set(errorText(e)),
    });
  }
  play(it: Item) { speak(it.text!); }
  ready(e: { hoeren: Item[]; lesen: Item[] }) {
    return e.hoeren.every((it, i) => complete(this.hoeren[i](), it.questions!.length))
      && e.lesen.every((it, i) => complete(this.lesen[i](), it.questions!.length));
  }
  submit() {
    this.busy.set(true);
    const lang = this.i18n.lang();
    this.api.post(`/exams/${this.level()}`, {
      variant: this.variant(),
      hoeren: this.hoeren.flatMap((s) => s()), lesen: this.lesen.flatMap((s) => s()),
      schreiben: { text: this.writeText(), self_percent: this.writeRating(), lang },
      sprechen: { text: this.speakText(), self_percent: this.speakRating(), lang },
    }).subscribe({
      next: (r) => { this.result.set(r); this.busy.set(false); this.api.refreshUser(); },
      error: (e) => { this.error.set(errorText(e)); this.busy.set(false); },
    });
  }
  ngOnDestroy() { clearInterval(this.timer); speechSynthesis.cancel(); }
}

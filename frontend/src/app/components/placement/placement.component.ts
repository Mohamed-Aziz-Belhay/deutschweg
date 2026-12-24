import { Component, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Api, Detail, Question } from '../../core/api';
import { T } from '../../core/i18n';
import { Questions, complete } from '../questions/questions.component';

@Component({
  imports: [RouterLink, T, Questions],
  templateUrl: './placement.component.html',
  styleUrl: './placement.component.css',
})
export class Placement {
  private api = inject(Api);
  questions = signal<Question[]>([]);
  answers = signal<number[]>([]);
  result = signal<{ level: string; percent: number; details: Detail[] } | null>(null);
  constructor() { this.api.get<Question[]>('/placement').subscribe((q) => this.questions.set(q)); }
  ready() { return this.questions().length > 0 && complete(this.answers(), this.questions().length); }
  submit() {
    this.api.post<any>('/placement', { answers: this.answers() }).subscribe((r) => { this.result.set(r); this.api.refreshUser(); });
  }
}

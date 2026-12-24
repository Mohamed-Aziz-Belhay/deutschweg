import { Component, inject, input, model } from '@angular/core';
import { Detail, Question } from '../../core/api';
import { I18n } from '../../core/i18n';

@Component({
  selector: 'app-questions',
  templateUrl: './questions.component.html',
  styleUrl: './questions.component.css',
})
export class Questions {
  i18n = inject(I18n);
  questions = input.required<Question[]>();
  details = input<Detail[] | null>(null);
  prefix = input('q');
  answers = model<number[]>([]);
  pick(i: number, j: number) {
    this.answers.update((a) => { const next = [...a]; next[i] = j; return next; });
  }
}

export const complete = (answers: number[], count: number) => answers.filter((a) => a !== undefined).length === count;

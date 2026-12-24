import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Api, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';

@Component({
  imports: [FormsModule, T],
  templateUrl: './tools.component.html',
  styleUrl: './tools.component.css',
})
export class Tools {
  private api = inject(Api);
  private i18n = inject(I18n);
  langs = ['de', 'fr', 'en', 'ar', 'tn'];
  names: Record<string, string> = { de: 'Deutsch', fr: 'Français', en: 'English', ar: 'العربية', tn: 'تونسي (TN)' };
  source = 'de'; target = 'fr'; text = ''; long = '';
  translation = signal(''); provider = signal(''); translateError = signal('');
  summary = signal(''); summaryError = signal(''); busy = signal(false);
  swap() { [this.source, this.target] = [this.target, this.source]; }
  translate() {
    this.translation.set(''); this.translateError.set('');
    this.api.post<{ translation: string; provider: string }>('/translate', { text: this.text, source: this.source, target: this.target }).subscribe({
      next: (r) => { this.translation.set(r.translation); this.provider.set(r.provider); },
      error: (e) => this.translateError.set(errorText(e)),
    });
  }
  summarize() {
    this.summary.set(''); this.summaryError.set(''); this.busy.set(true);
    this.api.post<{ summary: string }>('/summary', { text: this.long, lang: this.i18n.lang() }).subscribe({
      next: (r) => { this.summary.set(r.summary); this.busy.set(false); },
      error: (e) => { this.summaryError.set(errorText(e)); this.busy.set(false); },
    });
  }
}

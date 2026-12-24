import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Api, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';

interface Msg { role: 'user' | 'assistant'; content: string }

@Component({
  selector: 'app-chat',
  imports: [FormsModule, T],
  templateUrl: './chat.component.html',
  styleUrl: './chat.component.css',
})
export class Chat {
  private api = inject(Api);
  private i18n = inject(I18n);
  open = signal(false);
  busy = signal(false);
  error = signal('');
  messages = signal<Msg[]>([]);
  draft = '';
  send() {
    const content = this.draft.trim();
    if (!content || this.busy()) return;
    this.messages.update((m) => [...m, { role: 'user', content }]);
    this.draft = '';
    this.busy.set(true);
    this.error.set('');
    this.api.post<{ reply: string }>('/chat', { messages: this.messages().slice(-10), lang: this.i18n.lang() }).subscribe({
      next: (r) => { this.messages.update((m) => [...m, { role: 'assistant', content: r.reply.slice(0, 4000) }]); this.busy.set(false); },
      error: (e) => { this.error.set(errorText(e)); this.busy.set(false); },
    });
  }
}

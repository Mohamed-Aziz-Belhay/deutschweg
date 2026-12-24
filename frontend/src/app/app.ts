import { Component, inject } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { Api, Auth } from './core/api';
import { I18n, T } from './core/i18n';
import { Chat } from './components/chat/chat.component';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, RouterLink, RouterLinkActive, T, Chat],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  auth = inject(Auth);
  i18n = inject(I18n);
  links = ['learn', 'cards', 'tools', 'dashboard'];
  constructor() { if (this.auth.token()) inject(Api).refreshUser(); }
  setLang(e: Event) { this.i18n.lang.set((e.target as HTMLSelectElement).value === 'en' ? 'en' : 'fr'); }
  toggleTheme() { this.i18n.theme.update((t) => (t === 'dark' ? 'light' : 'dark')); }
}

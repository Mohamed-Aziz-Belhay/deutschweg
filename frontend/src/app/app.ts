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
  links = ['learn', 'cards', 'pictures', 'games', 'course', 'tools', 'dashboard'];
  year = new Date().getFullYear();
  constructor() { if (this.auth.token()) inject(Api).refreshUser(); }
  toggleLang() { this.i18n.lang.update((l) => (l === 'fr' ? 'tn' : 'fr')); }
  toggleTheme() { this.i18n.theme.update((t) => (t === 'dark' ? 'light' : 'dark')); }
}

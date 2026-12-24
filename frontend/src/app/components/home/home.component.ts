import { Component, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Auth } from '../../core/api';
import { T } from '../../core/i18n';

@Component({
  imports: [RouterLink, T],
  templateUrl: './home.component.html',
  styleUrl: './home.component.css',
})
export class Home {
  auth = inject(Auth);
  skills = [{ key: 'lesen', name: 'Lesen', icon: '📖' }, { key: 'hoeren', name: 'Hören', icon: '🎧' },
    { key: 'schreiben', name: 'Schreiben', icon: '✍️' }, { key: 'sprechen', name: 'Sprechen', icon: '🗣️' }];
}

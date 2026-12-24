import { Component, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Api, Item } from '../../core/api';
import { I18n, T, read, write } from '../../core/i18n';
import { speak } from '../../core/speech';

@Component({
  imports: [RouterLink, T],
  templateUrl: './learn.component.html',
  styleUrl: './learn.component.css',
})
export class Learn {
  private api = inject(Api);
  i18n = inject(I18n);
  say = speak;
  levels = signal<{ id: string; locked: boolean }[]>([]);
  level = signal('A1');
  content = signal<any>(null);
  skills = [{ key: 'grammar', name: '', icon: '🧩' }, { key: 'lesen', name: 'Lesen', icon: '📖' }, { key: 'hoeren', name: 'Hören', icon: '🎧' },
    { key: 'schreiben', name: 'Schreiben', icon: '✍️' }, { key: 'sprechen', name: 'Sprechen', icon: '🗣️' }];
  constructor() {
    this.api.get<{ id: string; locked: boolean }[]>('/levels').subscribe((l) => {
      this.levels.set(l);
      const saved = l.find((x) => x.id === read('level') && !x.locked);
      this.select(saved?.id ?? 'A1');
    });
  }
  title(item: Item) { return typeof item.title === 'string' ? item.title : item.title[this.i18n.content()]; }
  select(id: string) {
    this.level.set(id);
    write('level', id);
    this.api.get(`/levels/${id}`).subscribe((c) => this.content.set(c));
  }
}

import { Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { DatePipe } from '@angular/common';
import { Api, Auth, Goal, User, errorText } from '../../core/api';
import { I18n, T } from '../../core/i18n';

@Component({
  imports: [FormsModule, DatePipe, T],
  templateUrl: './dashboard.component.html',
  styleUrl: './dashboard.component.css',
})
export class Dashboard {
  private api = inject(Api);
  private i18n = inject(I18n);
  auth = inject(Auth);
  stats = signal<any>(null);
  message = signal('');
  goal: Goal = { target_level: 'A2', exam_date: null, weekly_exercises: 10 };
  keys = ['lesen', 'hoeren', 'schreiben', 'sprechen', 'grammar'];
  names: Record<string, string> = { lesen: 'Lesen', hoeren: 'Hören', schreiben: 'Schreiben', sprechen: 'Sprechen' };
  dots = computed(() => {
    const e: { date: string; average: number }[] = this.stats()?.evolution ?? [];
    return e.map((d, i) => ({ ...d, x: e.length === 1 ? 300 : (i * 600) / (e.length - 1), y: 160 - d.average * 1.6 }));
  });
  points = computed(() => this.dots().map((p) => `${p.x},${p.y}`).join(' '));
  constructor() {
    this.api.get<User>('/me').subscribe((u) => { this.auth.user.set(u); if (u.goal) this.goal = { ...u.goal }; });
    this.api.get('/me/stats').subscribe((s) => this.stats.set(s));
  }
  daysLeft() {
    const date = this.auth.user()?.goal?.exam_date;
    if (!date) return null;
    const days = Math.ceil((new Date(date).getTime() - Date.now()) / 86400000);
    return days >= 0 ? days : null;
  }
  save() {
    this.api.put<User>('/me/goal', { ...this.goal, exam_date: this.goal.exam_date || null }).subscribe({
      next: (u) => { this.auth.user.set(u); this.message.set(this.i18n.t('saved')); },
      error: (e) => this.message.set(errorText(e)),
    });
  }
}

import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { Api, errorText, isEmail } from '../../core/api';
import { I18n, T } from '../../core/i18n';
import { Field } from '../field/field.component';

@Component({
  imports: [FormsModule, RouterLink, T, Field],
  templateUrl: './login.component.html',
  styleUrl: './login.component.css',
})
export class Login {
  private api = inject(Api);
  private router = inject(Router);
  private i18n = inject(I18n);
  mode = signal<'login' | 'register'>('login');
  error = signal('');
  busy = signal(false);
  name = signal(''); email = signal(''); password = signal('');

  valid() {
    if (!isEmail(this.email())) return false;
    return this.mode() === 'login' ? !!this.password() : !!this.name().trim() && this.password().length >= 8;
  }

  switchMode() {
    this.error.set('');
    this.mode.update((m) => (m === 'login' ? 'register' : 'login'));
  }

  submit() {
    if (this.busy() || !this.valid()) return;
    this.error.set('');
    this.busy.set(true);
    const body = { email: this.email().trim(), password: this.password(), ...(this.mode() === 'register' && { name: this.name().trim() }) };
    this.api.signIn(this.mode(), body).subscribe({
      next: () => this.router.navigateByUrl('/learn'),
      error: (e) => {
        this.busy.set(false);
        this.error.set(e.status === 401 ? this.i18n.t('wrongLogin') : e.status === 409 ? this.i18n.t('emailTaken') : errorText(e));
      },
    });
  }
}

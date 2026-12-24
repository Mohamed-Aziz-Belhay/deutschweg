import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { Api, errorText, isEmail } from '../../core/api';
import { T } from '../../core/i18n';
import { Field } from '../field/field.component';

@Component({
  imports: [FormsModule, RouterLink, T, Field],
  templateUrl: './forgot.component.html',
  styleUrl: './forgot.component.css',
})
export class Forgot {
  private api = inject(Api);
  sent = signal(false);
  busy = signal(false);
  error = signal('');
  email = signal('');
  valid() { return isEmail(this.email()); }
  submit() {
    if (this.busy() || !this.valid()) return;
    this.error.set('');
    this.busy.set(true);
    this.api.post('/auth/forgot', { email: this.email().trim() }).subscribe({
      next: () => this.sent.set(true),
      error: (e) => { this.error.set(errorText(e)); this.busy.set(false); },
    });
  }
}

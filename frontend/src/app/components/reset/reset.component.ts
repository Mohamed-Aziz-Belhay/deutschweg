import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { Api, errorText } from '../../core/api';
import { T } from '../../core/i18n';
import { Field } from '../field/field.component';

@Component({
  imports: [FormsModule, RouterLink, T, Field],
  templateUrl: './reset.component.html',
  styleUrl: './reset.component.css',
})
export class Reset {
  private api = inject(Api);
  private router = inject(Router);
  private token = location.hash.slice(1);
  failed = signal(!this.token);
  busy = signal(false);
  error = signal('');
  password = signal('');
  submit() {
    if (this.busy() || this.failed() || this.password().length < 8) return;
    this.error.set('');
    this.busy.set(true);
    this.api.signIn('reset', { token: this.token, password: this.password() }).subscribe({
      next: () => this.router.navigateByUrl('/learn', { replaceUrl: true }),
      error: (e) => {
        this.busy.set(false);
        if (e.status === 400) this.failed.set(true);
        else this.error.set(errorText(e));
      },
    });
  }
}

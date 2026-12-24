import { Component, computed, inject, input, model, signal } from '@angular/core';
import { T } from '../../core/i18n';

let nextId = 0;

/** Champ avec icône, label flottant sur le contour, et bouton afficher/masquer pour les mots de passe. */
@Component({
  selector: 'app-field',
  imports: [T],
  templateUrl: './field.component.html',
  styleUrl: './field.component.css',
})
export class Field {
  icon = input.required<'user' | 'mail' | 'lock'>();
  label = input.required<string>();
  placeholder = input('');
  name = input.required<string>();
  type = input<'text' | 'email' | 'password'>('text');
  autocomplete = input('off');
  maxlength = input(254);
  value = model('');
  id = `field-${nextId++}`;
  visible = signal(false);
  inputType = computed(() => (this.type() === 'password' && this.visible() ? 'text' : this.type()));
}

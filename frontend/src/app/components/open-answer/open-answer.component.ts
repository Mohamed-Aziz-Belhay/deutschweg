import { Component, OnDestroy, inject, input, model, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Item } from '../../core/api';
import { T } from '../../core/i18n';
import { Recognition, listen } from '../../core/speech';

@Component({
  selector: 'app-open-answer',
  imports: [FormsModule, T],
  templateUrl: './open-answer.component.html',
  styleUrl: './open-answer.component.css',
})
export class OpenAnswer implements OnDestroy {
  item = input.required<Item>();
  spoken = input(false);
  text = model('');
  rating = model(50);
  mic = !!Recognition;
  recording = signal(false);
  private recorder: any;
  count() { return this.text().trim().split(/\s+/).filter(Boolean).length; }
  toggle() {
    if (this.recording()) return this.recorder.stop();
    this.recording.set(true);
    this.recorder = listen((t) => this.text.update((v) => (v ? v + ' ' : '') + t), () => this.recording.set(false));
  }
  ngOnDestroy() { this.recorder?.abort(); }
}

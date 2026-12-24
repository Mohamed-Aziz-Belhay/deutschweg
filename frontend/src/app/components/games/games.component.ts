import { Component, OnDestroy, inject, signal } from '@angular/core';
import { Api, Word } from '../../core/api';
import { I18n, T } from '../../core/i18n';
import { speak } from '../../core/speech';

type Game = 'artikelGame' | 'memoryGame' | 'scrambleGame';
interface Tile { id: number; pair: number; text: string }
const ROUNDS = 10;
const shuffle = <V>(list: V[]) => {
  const a = [...list];
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
};

/** Trois jeux sur le vocabulaire du niveau choisi. */
@Component({
  imports: [T],
  templateUrl: './games.component.html',
  styleUrl: './games.component.css',
})
export class Games implements OnDestroy {
  private api = inject(Api);
  i18n = inject(I18n);
  games: Game[] = ['artikelGame', 'memoryGame', 'scrambleGame'];
  articles = ['der', 'die', 'das'];
  levels = signal<{ id: string; locked: boolean }[]>([]);
  level = signal('A1');
  game = signal<Game>('artikelGame');
  private words: Word[] = [];
  private timer?: ReturnType<typeof setTimeout>;

  // der/die/das et mot mélangé
  queue = signal<Word[]>([]);
  index = signal(0);
  score = signal(0);
  answer = signal<boolean | null>(null);
  // mot mélangé
  letters = signal<string[]>([]);
  picked = signal<number[]>([]);
  // memory
  tiles = signal<Tile[]>([]);
  open = signal<number[]>([]);
  found = signal<number[]>([]);
  moves = signal(0);

  constructor() {
    this.api.get<{ id: string; locked: boolean }[]>('/levels').subscribe((l) => this.levels.set(l));
    this.selectLevel('A1');
  }

  selectLevel(id: string) {
    this.level.set(id);
    this.api.get<{ vocab: Word[] }>(`/levels/${id}`).subscribe((c) => { this.words = c.vocab; this.start(); });
  }

  choose(game: Game) { this.game.set(game); this.start(); }

  start() {
    clearTimeout(this.timer);
    this.index.set(0); this.score.set(0); this.answer.set(null);
    this.open.set([]); this.found.set([]); this.moves.set(0);
    if (this.game() === 'artikelGame') {
      this.queue.set(shuffle(this.words.filter((w) => /^(der|die|das) /.test(w.de))).slice(0, ROUNDS));
    } else if (this.game() === 'scrambleGame') {
      this.queue.set(shuffle(this.words.filter((w) => /^\p{L}{3,12}$/u.test(this.bare(w)))).slice(0, ROUNDS));
      this.scramble();
    } else {
      const mean = (w: Word) => this.i18n.meaning(w);
      const unique = [...new Map(shuffle(this.words).map((w) => [mean(w), w])).values()].slice(0, 6);
      this.tiles.set(shuffle(unique.flatMap((w, i) => [{ id: 2 * i, pair: i, text: w.de }, { id: 2 * i + 1, pair: i, text: mean(w) }])));
    }
  }

  current() { return this.queue()[this.index()]; }
  bare(w: Word) { return w.de.replace(/^(der|die|das) /, ''); }

  guessArticle(article: string) {
    if (this.answer() !== null) return;
    this.settle(this.current().de.startsWith(article + ' '));
  }

  next() {
    this.index.update((i) => i + 1);
    this.answer.set(null);
    if (this.game() === 'scrambleGame') this.scramble();
  }

  private settle(ok: boolean) {
    this.answer.set(ok);
    if (ok) this.score.update((s) => s + 1);
    speak(this.current().de);
  }

  private scramble() {
    this.picked.set([]);
    const word = this.current() ? this.bare(this.current()) : '';
    let mixed = shuffle([...word]);
    if (mixed.join('') === word) mixed = mixed.reverse();
    this.letters.set(mixed);
  }

  typed() { return this.picked().map((i) => this.letters()[i]).join(''); }
  clear() { if (this.answer() === null) this.picked.set([]); }

  pickLetter(i: number) {
    if (this.answer() !== null || this.picked().includes(i)) return;
    this.picked.update((p) => [...p, i]);
    if (this.picked().length === this.letters().length) this.settle(this.typed() === this.bare(this.current()));
  }

  visible(t: Tile) { return this.open().includes(t.id) || this.found().includes(t.pair); }

  flip(t: Tile) {
    if (this.open().length === 2 || this.visible(t)) return;
    this.open.update((o) => [...o, t.id]);
    if (this.open().length < 2) return;
    this.moves.update((m) => m + 1);
    const [a, b] = this.open().map((id) => this.tiles().find((x) => x.id === id)!);
    if (a.pair === b.pair) { this.found.update((f) => [...f, a.pair]); this.open.set([]); }
    else this.timer = setTimeout(() => this.open.set([]), 1000);
  }

  ngOnDestroy() { clearTimeout(this.timer); speechSynthesis.cancel(); }
}

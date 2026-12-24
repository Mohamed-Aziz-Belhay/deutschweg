import { Injectable, inject, signal } from '@angular/core';
import { HttpClient, HttpErrorResponse, HttpInterceptorFn } from '@angular/common/http';
import { CanActivateFn, Router } from '@angular/router';
import { catchError, tap, throwError } from 'rxjs';
import { read, write } from './i18n';

export interface Goal { target_level: string; exam_date: string | null; weekly_exercises: number }
export interface User { name: string; email: string; level: string; goal: Goal | null }
export interface Question { q: string; options: string[] }
export interface Detail { correct: boolean; answer: number; why: { fr: string; en: string } }
export interface Item { id: string; title: any; text?: string; task?: string; points?: string[]; min_words?: number; phrases?: string[]; explain?: any; examples?: string[]; questions?: Question[] }
export interface Word { de: string; fr: string; en: string; tn?: string; box?: number }

@Injectable({ providedIn: 'root' })
export class Auth {
  private router = inject(Router);
  readonly token = signal(read('token'));
  readonly user = signal<User | null>(null);
  set(token: string, user: User) { write('token', token); this.token.set(token); this.user.set(user); }
  logout() { write('token', null); this.token.set(null); this.user.set(null); this.router.navigateByUrl('/'); }
}

@Injectable({ providedIn: 'root' })
export class Api {
  private http = inject(HttpClient);
  private auth = inject(Auth);
  get<R>(url: string) { return this.http.get<R>('/api' + url); }
  post<R>(url: string, body: unknown) { return this.http.post<R>('/api' + url, body); }
  put<R>(url: string, body: unknown) { return this.http.put<R>('/api' + url, body); }
  signIn(mode: 'login' | 'register' | 'reset', body: unknown) {
    return this.post<{ token: string; user: User }>(`/auth/${mode}`, body).pipe(tap((r) => this.auth.set(r.token, r.user)));
  }
  refreshUser() { this.get<User>('/me').subscribe((u) => this.auth.user.set(u)); }
}

export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(Auth);
  const token = auth.token();
  const request = token ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } }) : req;
  return next(request).pipe(catchError((e: HttpErrorResponse) => {
    if (e.status === 401 && token) auth.logout();
    return throwError(() => e);
  }));
};

export const signedIn: CanActivateFn = () => !!inject(Auth).token() || inject(Router).parseUrl('/login');

/** Même règle que le backend. */
export const isEmail = (v: string) => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v.trim());

export const errorText = (e: HttpErrorResponse) =>
  typeof e.error?.detail === 'string' ? e.error.detail : e.status === 422 ? 'Invalid input / Saisie invalide' : 'Server error / Erreur serveur';

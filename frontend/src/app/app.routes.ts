import { Routes } from '@angular/router';
import { signedIn } from './core/api';

export const routes: Routes = [
  { path: '', loadComponent: () => import('./components/home/home.component').then((m) => m.Home) },
  { path: 'login', loadComponent: () => import('./components/login/login.component').then((m) => m.Login) },
  { path: 'forgot', loadComponent: () => import('./components/forgot/forgot.component').then((m) => m.Forgot) },
  { path: 'privacy', loadComponent: () => import('./components/privacy/privacy.component').then((m) => m.Privacy) },
  { path: 'reset', loadComponent: () => import('./components/reset/reset.component').then((m) => m.Reset) },
  {
    path: '', canActivate: [signedIn], children: [
      { path: 'learn', loadComponent: () => import('./components/learn/learn.component').then((m) => m.Learn) },
      { path: 'learn/:level/:skill/:id', loadComponent: () => import('./components/exercise/exercise.component').then((m) => m.Exercise) },
      { path: 'exam/:level', loadComponent: () => import('./components/exam/exam.component').then((m) => m.Exam) },
      { path: 'placement', loadComponent: () => import('./components/placement/placement.component').then((m) => m.Placement) },
      { path: 'cards', loadComponent: () => import('./components/cards/cards.component').then((m) => m.Cards) },
      { path: 'games', loadComponent: () => import('./components/games/games.component').then((m) => m.Games) },
      { path: 'pictures', loadComponent: () => import('./components/pictures/pictures.component').then((m) => m.Pictures) },
      { path: 'course', loadComponent: () => import('./components/course/course.component').then((m) => m.CoursePage) },
      { path: 'tools', loadComponent: () => import('./components/tools/tools.component').then((m) => m.Tools) },
      { path: 'dashboard', loadComponent: () => import('./components/dashboard/dashboard.component').then((m) => m.Dashboard) },
    ],
  },
  { path: '**', redirectTo: '' },
];

import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';

import { authGuard } from './core/guards/auth.guard';

/**
 * Root routes lazy-load feature modules.
 * This keeps the first page load smaller and the code organised by feature.
 */
const routes: Routes = [
  { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
  {
    path: 'auth',
    loadChildren: () => import('./features/auth/auth.module').then((m) => m.AuthModule),
  },
  {
    path: 'dashboard',
    canActivate: [authGuard],
    loadChildren: () => import('./features/dashboard/dashboard.module').then((m) => m.DashboardModule),
  },
  {
    path: 'learning',
    canActivate: [authGuard],
    loadChildren: () => import('./features/learning/learning.module').then((m) => m.LearningModule),
  },
  {
    path: 'practice',
    canActivate: [authGuard],
    loadChildren: () => import('./features/practice/practice.module').then((m) => m.PracticeModule),
  },
  {
    path: 'progress',
    canActivate: [authGuard],
    loadChildren: () => import('./features/progress/progress.module').then((m) => m.ProgressModule),
  },
  {
    path: 'reminders',
    canActivate: [authGuard],
    loadChildren: () => import('./features/reminders/reminders.module').then((m) => m.RemindersModule),
  },
  {
    path: 'course-builder',
    canActivate: [authGuard],
    loadChildren: () =>
      import('./features/course-builder/course-builder.module').then((m) => m.CourseBuilderModule),
  },
  { path: '**', redirectTo: 'dashboard' },
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule],
})
export class AppRoutingModule {}

import { Component } from '@angular/core';
import { Router } from '@angular/router';

import { AuthService } from './core/services/auth.service';

/**
 * Root app shell.
 * It owns the header/navigation and leaves page content to feature modules.
 */
@Component({
  selector: 'app-root',
  standalone: false,
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  constructor(
    public readonly auth: AuthService,
    private readonly router: Router,
  ) {}

  logout(): void {
    this.auth.logout();
    void this.router.navigate(['/auth/login']);
  }
}

import { Injectable } from '@angular/core';
import { Observable, tap } from 'rxjs';

import { AuthResponse, AuthUser } from '../models/learning.model';
import { ApiService } from './api.service';

/**
 * Auth service.
 *
 * Login/register always call the Django JWT APIs. There is no demo or
 * offline fallback: if the backend is unreachable or the credentials are
 * wrong, the error is shown to the learner and no session is created.
 */
@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly tokenKey = 'learning_platform_token';
  private readonly refreshTokenKey = 'learning_platform_refresh_token';
  private readonly userKey = 'learning_platform_user';

  constructor(private readonly api: ApiService) {}

  register(name: string, email: string, password: string): Observable<AuthResponse> {
    return this.api
      .post<AuthResponse>('/auth/register/', { name, email, password })
      .pipe(tap((response) => this.saveSession(response)));
  }

  login(email: string, password: string): Observable<AuthResponse> {
    return this.api
      .post<AuthResponse>('/auth/login/', { email, password })
      .pipe(tap((response) => this.saveSession(response)));
  }

  logout(): void {
    localStorage.removeItem(this.tokenKey);
    localStorage.removeItem(this.refreshTokenKey);
    localStorage.removeItem(this.userKey);
  }

  isLoggedIn(): boolean {
    return Boolean(localStorage.getItem(this.tokenKey));
  }

  token(): string | null {
    return localStorage.getItem(this.tokenKey);
  }

  currentUser(): AuthUser | null {
    const raw = localStorage.getItem(this.userKey);
    if (!raw) {
      return null;
    }
    try {
      return JSON.parse(raw) as AuthUser;
    } catch {
      this.logout();
      return null;
    }
  }

  private saveSession(response: AuthResponse): void {
    localStorage.setItem(this.tokenKey, response.access_token);
    if (response.refresh_token) {
      localStorage.setItem(this.refreshTokenKey, response.refresh_token);
    }
    localStorage.setItem(this.userKey, JSON.stringify(response.user));
  }
}

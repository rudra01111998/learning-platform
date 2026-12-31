import { ChangeDetectionStrategy, Component } from '@angular/core';
import { Router } from '@angular/router';

import { apiErrorMessage } from '../../../../core/services/api.service';
import { AuthService } from '../../../../core/services/auth.service';

/** Login page logic. Template and styles are separate files. */
@Component({
  selector: 'app-login',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './login.component.html',
  styleUrl: './login.component.css',
})
export class LoginComponent {
  email = '';
  password = '';
  error = '';
  loading = false;

  constructor(
    private readonly auth: AuthService,
    private readonly router: Router,
  ) {}

  submit(): void {
    this.error = '';
    if (!this.email.trim() || !this.password) {
      this.error = 'Enter your email and password.';
      return;
    }
    this.loading = true;
    this.auth.login(this.email.trim(), this.password).subscribe({
      next: () => {
        this.loading = false;
        void this.router.navigate(['/dashboard']);
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Login failed. Check your email and password.');
        this.loading = false;
      },
    });
  }
}

import { ChangeDetectionStrategy, Component } from '@angular/core';
import { Router } from '@angular/router';

import { apiErrorMessage } from '../../../../core/services/api.service';
import { AuthService } from '../../../../core/services/auth.service';

/** Register page logic. Template and styles are separate files. */
@Component({
  selector: 'app-register',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './register.component.html',
  styleUrl: './register.component.css',
})
export class RegisterComponent {
  name = '';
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
    if (!this.name.trim() || !this.email.trim() || !this.password) {
      this.error = 'Enter your name, email and a password.';
      return;
    }
    if (this.password.length < 8) {
      this.error = 'Password must be at least 8 characters.';
      return;
    }
    this.loading = true;
    this.auth.register(this.name.trim(), this.email.trim(), this.password).subscribe({
      next: () => {
        this.loading = false;
        void this.router.navigate(['/dashboard']);
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(
          error,
          'Registration failed. Try a stronger password or a different email.',
        );
        this.loading = false;
      },
    });
  }
}

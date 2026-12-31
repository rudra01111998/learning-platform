import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';

import { ProgressSummary } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { ProgressService } from '../../services/progress.service';

/** Progress page: real concept scores and weak-area suggestions. */
@Component({
  selector: 'app-progress',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './progress.component.html',
  styleUrl: './progress.component.css',
})
export class ProgressComponent implements OnInit {
  summary: ProgressSummary | null = null;
  loading = true;
  error = '';

  constructor(private readonly progress: ProgressService) {}

  ngOnInit(): void {
    this.progress.summary().subscribe({
      next: (summary) => {
        this.summary = summary;
        this.loading = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load your progress.');
        this.loading = false;
      },
    });
  }
}

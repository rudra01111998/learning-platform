import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';

import { ProgressSummary } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { DashboardService } from '../../services/dashboard.service';

/** Dashboard shows today's task, streak and weak areas from real progress. */
@Component({
  selector: 'app-dashboard',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './dashboard.component.html',
  styleUrl: './dashboard.component.css',
})
export class DashboardComponent implements OnInit {
  summary: ProgressSummary | null = null;
  loading = true;
  error = '';

  constructor(private readonly dashboard: DashboardService) {}

  ngOnInit(): void {
    this.dashboard.summary().subscribe({
      next: (summary) => {
        this.summary = summary;
        this.loading = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load your dashboard.');
        this.loading = false;
      },
    });
  }
}

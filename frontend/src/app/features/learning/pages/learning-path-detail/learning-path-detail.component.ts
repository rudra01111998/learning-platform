import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';

import { LearningPath } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { LearningService } from '../../services/learning.service';

/** Shows modules and lessons for one path, with enrolment. */
@Component({
  selector: 'app-learning-path-detail',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './learning-path-detail.component.html',
  styleUrl: './learning-path-detail.component.css',
})
export class LearningPathDetailComponent implements OnInit {
  path: LearningPath | null = null;
  loading = true;
  error = '';
  message = '';
  enrolling = false;

  constructor(
    private readonly route: ActivatedRoute,
    private readonly learning: LearningService,
  ) {}

  ngOnInit(): void {
    const slug = this.route.snapshot.paramMap.get('slug') ?? 'ai-foundations-12-weeks';
    this.learning.path(slug).subscribe({
      next: (path) => {
        this.path = path;
        this.loading = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load this learning path.');
        this.loading = false;
      },
    });
  }

  enrol(): void {
    if (!this.path) return;
    this.enrolling = true;
    this.error = '';
    this.learning.enrol(this.path.slug).subscribe({
      next: () => {
        this.message = 'Enrolled. Your lesson and practice progress will now be tracked for this path.';
        this.enrolling = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not enrol in this path.');
        this.enrolling = false;
      },
    });
  }
}

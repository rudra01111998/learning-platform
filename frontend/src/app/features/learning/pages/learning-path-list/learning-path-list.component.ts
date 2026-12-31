import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';

import { LearningPath } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { LearningService } from '../../services/learning.service';

/** Lists dynamic paths such as AI and Node + React. */
@Component({
  selector: 'app-learning-path-list',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './learning-path-list.component.html',
  styleUrl: './learning-path-list.component.css',
})
export class LearningPathListComponent implements OnInit {
  paths: LearningPath[] = [];
  loading = true;
  error = '';

  constructor(private readonly learning: LearningService) {}

  ngOnInit(): void {
    this.learning.paths().subscribe({
      next: (paths) => {
        this.paths = paths;
        this.loading = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load learning paths.');
        this.loading = false;
      },
    });
  }
}

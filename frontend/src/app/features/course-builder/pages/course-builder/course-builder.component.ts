import { ChangeDetectionStrategy, Component } from '@angular/core';

import { LearningPath } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { CourseBuilderService } from '../../services/course-builder.service';

/**
 * Course builder proves the platform is dynamic:
 * AI, Node + React or another topic can be created as data.
 */
@Component({
  selector: 'app-course-builder',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './course-builder.component.html',
  styleUrl: './course-builder.component.css',
})
export class CourseBuilderComponent {
  title = 'Node + React Starter';
  description = 'A dynamic path for another learner.';
  level = 'beginner';
  estimatedWeeks = 5;
  modulesText = 'JavaScript Core\nNode APIs\nReact Basics\nFull-stack Project';
  created: LearningPath | null = null;
  error = '';
  saving = false;

  constructor(private readonly builder: CourseBuilderService) {}

  create(): void {
    const moduleTitles = this.modulesText.split('\n').map((line) => line.trim()).filter(Boolean);
    this.saving = true;
    this.error = '';
    this.builder
      .createPath({
        title: this.title,
        description: this.description,
        level: this.level,
        estimated_weeks: this.estimatedWeeks,
        module_titles: moduleTitles,
      })
      .subscribe({
        next: (path) => {
          this.created = path;
          this.saving = false;
        },
        error: (error: unknown) => {
          this.error = apiErrorMessage(error, 'Could not create this path.');
          this.saving = false;
        },
      });
  }
}

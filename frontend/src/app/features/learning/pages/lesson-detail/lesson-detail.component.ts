import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';

import { Lesson } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { LearningService } from '../../services/learning.service';

/** Lesson page: learn inside the app, mark complete, then practise. */
@Component({
  selector: 'app-lesson-detail',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './lesson-detail.component.html',
  styleUrl: './lesson-detail.component.css',
})
export class LessonDetailComponent implements OnInit {
  lesson: Lesson | null = null;
  loading = true;
  error = '';
  message = '';
  completing = false;

  constructor(
    private readonly route: ActivatedRoute,
    private readonly learning: LearningService,
  ) {}

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    if (!id) {
      this.error = 'Lesson not found.';
      this.loading = false;
      return;
    }
    this.learning.lesson(id).subscribe({
      next: (lesson) => {
        this.lesson = lesson;
        this.loading = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load this lesson.');
        this.loading = false;
      },
    });
  }

  complete(): void {
    if (!this.lesson) return;
    this.completing = true;
    this.error = '';
    this.learning.completeLesson(this.lesson.id).subscribe({
      next: () => {
        this.message = 'Lesson marked complete. Now practise it below.';
        this.completing = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not mark this lesson complete.');
        this.completing = false;
      },
    });
  }
}

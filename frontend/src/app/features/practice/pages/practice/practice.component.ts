import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';

import { Exercise, SubmissionFeedback } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { PracticeService } from '../../services/practice.service';

/**
 * Practice page with a simple code editor.
 * Code is checked by Django + the isolated code-runner service; feedback
 * separates syntax, logic, runtime, timeout, queued and passed results.
 * A richer editor such as Monaco/CodeMirror can replace the textarea later
 * without changing the API or feedback model.
 */
@Component({
  selector: 'app-practice',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './practice.component.html',
  styleUrl: './practice.component.css',
})
export class PracticeComponent implements OnInit {
  exercises: Exercise[] = [];
  selected: Exercise | null = null;
  code = '';
  feedback: SubmissionFeedback | null = null;
  history: SubmissionFeedback[] = [];
  loading = true;
  submitting = false;
  error = '';
  showHint = false;

  constructor(
    private readonly practice: PracticeService,
    private readonly route: ActivatedRoute,
  ) {}

  ngOnInit(): void {
    this.practice.exercises().subscribe({
      next: (exercises) => {
        this.exercises = exercises;
        this.loading = false;
        const requestedId = Number(this.route.snapshot.queryParamMap.get('exercise'));
        this.select(exercises.find((item) => item.id === requestedId) ?? exercises[0]);
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load exercises.');
        this.loading = false;
      },
    });
  }

  select(exercise: Exercise | undefined): void {
    if (!exercise) return;
    this.selected = exercise;
    this.code = exercise.starter_code;
    this.feedback = null;
    this.error = '';
    this.showHint = false;
    this.loadHistory(exercise.id);
  }

  submit(): void {
    if (!this.selected) return;
    this.submitting = true;
    this.error = '';
    this.practice.submit(this.selected.id, this.code).subscribe({
      next: (feedback) => {
        this.feedback = feedback;
        this.submitting = false;
        this.loadHistory(this.selected?.id);
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not check your code. Try again.');
        this.submitting = false;
      },
    });
  }

  private loadHistory(exerciseId?: number): void {
    if (!exerciseId) return;
    this.practice.history(exerciseId).subscribe({
      next: (history) => (this.history = history),
      error: () => (this.history = []),
    });
  }
}

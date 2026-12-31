import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { Exercise, SubmissionFeedback } from '../../../core/models/learning.model';
import { ApiService } from '../../../core/services/api.service';

/**
 * Practice API service.
 * Django stores the submission and asks the isolated code-runner service
 * to execute it; this service only talks to Django.
 */
@Injectable({ providedIn: 'root' })
export class PracticeService {
  constructor(private readonly api: ApiService) {}

  exercises(): Observable<Exercise[]> {
    return this.api.get<Exercise[]>('/practice/exercises/');
  }

  submit(exerciseId: number, code: string): Observable<SubmissionFeedback> {
    return this.api.post<SubmissionFeedback>('/practice/submissions/', {
      exercise_id: exerciseId,
      code,
    });
  }

  history(exerciseId?: number): Observable<SubmissionFeedback[]> {
    const query = exerciseId ? `?exercise_id=${exerciseId}` : '';
    return this.api.get<SubmissionFeedback[]>(`/practice/submissions/${query}`);
  }
}

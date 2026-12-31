import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { Enrolment, LearningPath, Lesson, LessonCompletion } from '../../../core/models/learning.model';
import { ApiService } from '../../../core/services/api.service';

/** Learning API service. All data comes from Django; no local fallback. */
@Injectable({ providedIn: 'root' })
export class LearningService {
  constructor(private readonly api: ApiService) {}

  paths(): Observable<LearningPath[]> {
    return this.api.get<LearningPath[]>('/learning-paths/');
  }

  path(slug: string): Observable<LearningPath> {
    return this.api.get<LearningPath>(`/learning-paths/${slug}/`);
  }

  lesson(id: number): Observable<Lesson> {
    return this.api.get<Lesson>(`/learning-paths/lessons/${id}/`);
  }

  enrol(pathSlug: string): Observable<Enrolment> {
    return this.api.post<Enrolment>('/progress/enrolments/', { path_slug: pathSlug });
  }

  completeLesson(id: number): Observable<LessonCompletion> {
    return this.api.post<LessonCompletion>(`/progress/lessons/${id}/complete/`, {});
  }
}

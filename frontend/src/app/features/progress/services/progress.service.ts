import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { Enrolment, ProgressSummary } from '../../../core/models/learning.model';
import { ApiService } from '../../../core/services/api.service';

/** Progress API service: real per-user data from Django, no demo fallback. */
@Injectable({ providedIn: 'root' })
export class ProgressService {
  constructor(private readonly api: ApiService) {}

  summary(pathSlug = 'ai-foundations-12-weeks'): Observable<ProgressSummary> {
    return this.api.get<ProgressSummary>(`/progress/summary/?path_slug=${pathSlug}`);
  }

  enrol(pathSlug: string): Observable<Enrolment> {
    return this.api.post<Enrolment>('/progress/enrolments/', { path_slug: pathSlug });
  }
}

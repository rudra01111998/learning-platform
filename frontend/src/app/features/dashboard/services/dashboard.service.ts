import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { ProgressSummary } from '../../../core/models/learning.model';
import { ApiService } from '../../../core/services/api.service';

/** Dashboard data comes from the real progress summary API. */
@Injectable({ providedIn: 'root' })
export class DashboardService {
  constructor(private readonly api: ApiService) {}

  summary(): Observable<ProgressSummary> {
    return this.api.get<ProgressSummary>('/progress/summary/');
  }
}

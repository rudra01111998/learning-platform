import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { LearningPath } from '../../../core/models/learning.model';
import { ApiService } from '../../../core/services/api.service';

export interface CourseBuilderRequest {
  title: string;
  description: string;
  level: string;
  estimated_weeks: number;
  module_titles: string[];
}

@Injectable({ providedIn: 'root' })
export class CourseBuilderService {
  constructor(private readonly api: ApiService) {}

  createPath(request: CourseBuilderRequest): Observable<LearningPath> {
    return this.api.post<LearningPath>('/course-builder/paths/', request);
  }
}

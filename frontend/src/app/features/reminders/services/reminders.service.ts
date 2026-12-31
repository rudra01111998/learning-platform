import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { Reminder } from '../../../core/models/learning.model';
import { ApiService } from '../../../core/services/api.service';

@Injectable({ providedIn: 'root' })
export class RemindersService {
  constructor(private readonly api: ApiService) {}

  list(): Observable<Reminder[]> {
    return this.api.get<Reminder[]>('/reminders/');
  }

  create(reminder: Partial<Reminder>): Observable<Reminder> {
    return this.api.post<Reminder>('/reminders/', reminder);
  }
}

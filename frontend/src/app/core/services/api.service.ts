import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

import { environment } from '../../../environments/environment';

/**
 * Small wrapper around HttpClient.
 * Feature services use this so the API base URL lives in one place.
 */
@Injectable({ providedIn: 'root' })
export class ApiService {
  constructor(private readonly http: HttpClient) {}

  get<T>(path: string): Observable<T> {
    return this.http.get<T>(`${environment.apiUrl}${path}`);
  }

  post<T>(path: string, body: unknown): Observable<T> {
    return this.http.post<T>(`${environment.apiUrl}${path}`, body);
  }
}

/**
 * Turn a Django/DRF error response into one clear sentence for the learner.
 * Handles: backend unreachable, {"detail": "..."} and field errors such as
 * {"email": ["Email already registered."]}.
 */
export function apiErrorMessage(error: unknown, fallback: string): string {
  if (error instanceof HttpErrorResponse) {
    if (error.status === 0) {
      return 'Cannot reach the server. Check that the Django backend is running, then try again.';
    }
    const body = error.error as Record<string, unknown> | null;
    if (body && typeof body === 'object') {
      if (typeof body['detail'] === 'string') {
        return body['detail'];
      }
      const messages: string[] = [];
      for (const [field, value] of Object.entries(body)) {
        const text = Array.isArray(value) ? value.join(' ') : String(value);
        messages.push(field === 'non_field_errors' ? text : `${field}: ${text}`);
      }
      if (messages.length) {
        return messages.join(' ');
      }
    }
    if (error.status === 401) {
      return 'Your session has expired. Please log in again.';
    }
  }
  return fallback;
}

import { ChangeDetectionStrategy, Component, OnInit } from '@angular/core';

import { Reminder } from '../../../../core/models/learning.model';
import { apiErrorMessage } from '../../../../core/services/api.service';
import { RemindersService } from '../../services/reminders.service';

/** Reminder settings page. Delivery channels are added in later phases. */
@Component({
  selector: 'app-reminders',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './reminders.component.html',
  styleUrl: './reminders.component.css',
})
export class RemindersComponent implements OnInit {
  reminders: Reminder[] = [];
  title = 'AI learning session';
  timeLocal = '19:45';
  daysText = 'Mon,Tue,Thu,Fri';
  message = '';
  error = '';
  loading = true;
  saving = false;

  constructor(private readonly remindersService: RemindersService) {}

  ngOnInit(): void {
    this.remindersService.list().subscribe({
      next: (reminders) => {
        this.reminders = reminders;
        this.loading = false;
      },
      error: (error: unknown) => {
        this.error = apiErrorMessage(error, 'Could not load reminders.');
        this.loading = false;
      },
    });
  }

  add(): void {
    const days = this.daysText.split(',').map((day) => day.trim()).filter(Boolean);
    this.saving = true;
    this.error = '';
    this.message = '';
    this.remindersService
      .create({ title: this.title, days_of_week: days, time_local: this.timeLocal, timezone: 'Asia/Kolkata', channel: 'in_app' })
      .subscribe({
        next: (reminder) => {
          this.reminders = [...this.reminders, reminder];
          this.message = 'Reminder saved. Push/email/calendar delivery will be connected in a later phase.';
          this.saving = false;
        },
        error: (error: unknown) => {
          this.error = apiErrorMessage(error, 'Could not save this reminder.');
          this.saving = false;
        },
      });
  }
}

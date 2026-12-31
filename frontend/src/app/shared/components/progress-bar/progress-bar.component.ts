import { ChangeDetectionStrategy, Component, Input } from '@angular/core';

/** Simple accessible progress bar. */
@Component({
  selector: 'app-progress-bar',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './progress-bar.component.html',
  styleUrl: './progress-bar.component.css',
})
export class ProgressBarComponent {
  @Input() value = 0;
  @Input() label = '';

  get safeValue(): number {
    return Math.max(0, Math.min(100, this.value));
  }
}

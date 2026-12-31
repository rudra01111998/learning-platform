import { ChangeDetectionStrategy, Component, Input } from '@angular/core';

/** Reusable page title block used by feature pages. */
@Component({
  selector: 'app-page-header',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './page-header.component.html',
  styleUrl: './page-header.component.css',
})
export class PageHeaderComponent {
  @Input() title = '';
  @Input() subtitle = '';
}

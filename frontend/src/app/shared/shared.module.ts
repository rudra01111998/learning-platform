import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';

import { LessonContentComponent } from './components/lesson-content/lesson-content.component';
import { PageHeaderComponent } from './components/page-header/page-header.component';
import { ProgressBarComponent } from './components/progress-bar/progress-bar.component';

/** SharedModule exports reusable UI components for feature modules. */
@NgModule({
  declarations: [PageHeaderComponent, ProgressBarComponent, LessonContentComponent],
  imports: [CommonModule],
  exports: [PageHeaderComponent, ProgressBarComponent, LessonContentComponent],
})
export class SharedModule {}

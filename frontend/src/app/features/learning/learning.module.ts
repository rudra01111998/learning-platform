import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { SharedModule } from '../../shared/shared.module';
import { LearningRoutingModule } from './learning-routing.module';

import { LearningPathDetailComponent } from './pages/learning-path-detail/learning-path-detail.component';
import { LearningPathListComponent } from './pages/learning-path-list/learning-path-list.component';
import { LessonDetailComponent } from './pages/lesson-detail/lesson-detail.component';


@NgModule({
  declarations: [LearningPathListComponent, LearningPathDetailComponent, LessonDetailComponent],
  imports: [CommonModule, FormsModule, SharedModule, LearningRoutingModule],
})
export class LearningModule {}

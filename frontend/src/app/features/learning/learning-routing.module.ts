import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';


import { LearningPathDetailComponent } from './pages/learning-path-detail/learning-path-detail.component';
import { LearningPathListComponent } from './pages/learning-path-list/learning-path-list.component';
import { LessonDetailComponent } from './pages/lesson-detail/lesson-detail.component';

const routes: Routes = [
  { path: '', component: LearningPathListComponent },
  { path: 'lesson/:id', component: LessonDetailComponent },
  { path: ':slug', component: LearningPathDetailComponent },
];


@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule],
})
export class LearningRoutingModule {}

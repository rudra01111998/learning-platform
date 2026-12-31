import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';


import { CourseBuilderComponent } from './pages/course-builder/course-builder.component';

const routes: Routes = [{ path: '', component: CourseBuilderComponent }];


@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule],
})
export class CourseBuilderRoutingModule {}

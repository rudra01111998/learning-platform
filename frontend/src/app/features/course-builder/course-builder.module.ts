import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { SharedModule } from '../../shared/shared.module';
import { CourseBuilderRoutingModule } from './course-builder-routing.module';

import { CourseBuilderComponent } from './pages/course-builder/course-builder.component';


@NgModule({
  declarations: [CourseBuilderComponent],
  imports: [CommonModule, FormsModule, SharedModule, CourseBuilderRoutingModule],
})
export class CourseBuilderModule {}

import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { SharedModule } from '../../shared/shared.module';
import { ProgressRoutingModule } from './progress-routing.module';

import { ProgressComponent } from './pages/progress/progress.component';


@NgModule({
  declarations: [ProgressComponent],
  imports: [CommonModule, FormsModule, SharedModule, ProgressRoutingModule],
})
export class ProgressModule {}

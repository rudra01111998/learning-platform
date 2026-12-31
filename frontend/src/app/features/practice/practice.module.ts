import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { SharedModule } from '../../shared/shared.module';
import { PracticeRoutingModule } from './practice-routing.module';

import { PracticeComponent } from './pages/practice/practice.component';


@NgModule({
  declarations: [PracticeComponent],
  imports: [CommonModule, FormsModule, SharedModule, PracticeRoutingModule],
})
export class PracticeModule {}

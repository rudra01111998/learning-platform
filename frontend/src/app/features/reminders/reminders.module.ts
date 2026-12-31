import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { SharedModule } from '../../shared/shared.module';
import { RemindersRoutingModule } from './reminders-routing.module';

import { RemindersComponent } from './pages/reminders/reminders.component';


@NgModule({
  declarations: [RemindersComponent],
  imports: [CommonModule, FormsModule, SharedModule, RemindersRoutingModule],
})
export class RemindersModule {}

import { CommonModule } from '@angular/common';
import { NgModule } from '@angular/core';

/**
 * CoreModule is for app-wide singletons and setup.
 * Services use providedIn: 'root', so this module mainly documents the layer.
 */
@NgModule({
  imports: [CommonModule],
})
export class CoreModule {}

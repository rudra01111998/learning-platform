import { provideZoneChangeDetection } from '@angular/core';
import { platformBrowser } from '@angular/platform-browser';
import { AppModule } from './app/app-module';

// Components use classic mutable fields updated from HTTP subscriptions, so
// zone-based change detection is required for async results to render.
// For NgModule apps this provider must be passed as applicationProviders
// here, not in the module's providers array. zone.js itself is loaded via
// the polyfills option in angular.json.
platformBrowser()
  .bootstrapModule(AppModule, {
    applicationProviders: [provideZoneChangeDetection({ eventCoalescing: true })],
  })
  .catch(err => console.error(err));

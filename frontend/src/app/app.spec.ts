import { TestBed } from '@angular/core/testing';
import { RouterModule } from '@angular/router';

import { App } from './app';

describe('App', () => {
  it('creates the app shell', async () => {
    await TestBed.configureTestingModule({
      declarations: [App],
      imports: [RouterModule.forRoot([])],
    }).compileComponents();

    const fixture = TestBed.createComponent(App);
    expect(fixture.componentInstance).toBeTruthy();
  });
});

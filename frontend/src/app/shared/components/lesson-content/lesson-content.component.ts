import { ChangeDetectionStrategy, Component, Input, OnChanges } from '@angular/core';

interface ContentBlock {
  kind: 'heading' | 'subheading' | 'paragraph' | 'list' | 'code';
  text: string;
  items: string[];
}

/**
 * Safe, dependency-free renderer for lesson markdown.
 *
 * It parses the small markdown subset our lessons use (headings, bullet
 * and numbered lists, fenced code blocks, paragraphs) into typed blocks
 * and lets Angular escape all text — no innerHTML, so lesson content can
 * never inject markup. Inline `code` and **bold** markers are stripped to
 * plain text for readability.
 */
@Component({
  selector: 'app-lesson-content',
  standalone: false,
  // Angular 22 defaults to OnPush; Eager + zone.js lets HTTP results render.
  changeDetection: ChangeDetectionStrategy.Eager,
  templateUrl: './lesson-content.component.html',
  styleUrl: './lesson-content.component.css',
})
export class LessonContentComponent implements OnChanges {
  @Input() markdown = '';
  blocks: ContentBlock[] = [];

  ngOnChanges(): void {
    this.blocks = this.parse(this.markdown || '');
  }

  private clean(text: string): string {
    return text.replace(/\*\*(.+?)\*\*/g, '$1').replace(/`([^`]+)`/g, '$1').trim();
  }

  private parse(markdown: string): ContentBlock[] {
    const blocks: ContentBlock[] = [];
    const lines = markdown.split('\n');
    let paragraph: string[] = [];
    let list: string[] = [];
    let code: string[] | null = null;

    const flushParagraph = () => {
      if (paragraph.length) {
        blocks.push({ kind: 'paragraph', text: this.clean(paragraph.join(' ')), items: [] });
        paragraph = [];
      }
    };
    const flushList = () => {
      if (list.length) {
        blocks.push({ kind: 'list', text: '', items: list.map((item) => this.clean(item)) });
        list = [];
      }
    };

    for (const line of lines) {
      const trimmed = line.trim();
      if (trimmed.startsWith('```')) {
        if (code === null) {
          flushParagraph();
          flushList();
          code = [];
        } else {
          blocks.push({ kind: 'code', text: code.join('\n'), items: [] });
          code = null;
        }
        continue;
      }
      if (code !== null) {
        code.push(line);
        continue;
      }
      if (!trimmed) {
        flushParagraph();
        flushList();
        continue;
      }
      if (trimmed.startsWith('## ')) {
        flushParagraph();
        flushList();
        blocks.push({ kind: 'subheading', text: this.clean(trimmed.slice(3)), items: [] });
        continue;
      }
      if (trimmed.startsWith('# ')) {
        flushParagraph();
        flushList();
        blocks.push({ kind: 'heading', text: this.clean(trimmed.slice(2)), items: [] });
        continue;
      }
      const listMatch = trimmed.match(/^(?:[-*]|\d+\.)\s+(.*)$/);
      if (listMatch) {
        flushParagraph();
        list.push(listMatch[1]);
        continue;
      }
      flushList();
      paragraph.push(trimmed);
    }
    flushParagraph();
    flushList();
    if (code !== null && code.length) {
      blocks.push({ kind: 'code', text: code.join('\n'), items: [] });
    }
    return blocks;
  }
}

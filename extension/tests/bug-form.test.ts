import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { parse } from 'yaml';

/**
 * A bug is reported by answering set questions, never in one free-text box (#670; Shyden, 2026-12-13: "otherwise we
 * will miss information we need to debug"), as repo-template's form does (shyden-labs/repo-template#447). The format
 * is GitHub's issue form syntax.
 */

interface Question {
  type: string;
  id?: string;
  attributes: { value?: string; label?: string; description?: string; options?: string[]; render?: string };
  validations?: { required?: boolean };
}

const ROOT = join(import.meta.dirname, '../..');
const read = (path: string) => readFileSync(join(ROOT, path), 'utf8');
const source = () => read('.github/ISSUE_TEMPLATE/bug.yml');
const body = () => (parse(source()) as { body: Question[] }).body;

function question(id: string): Question {
  const found = body().find((q) => q.id === id);
  if (found === undefined) throw new Error(`no question with id ${id}`);
  return found;
}

const REQUIRED = ['where', 'what-happened', 'expected', 'steps', 'how-often', 'machine'];
const OPTIONAL = ['output', 'system-version', 'version', 'pictures'];
const EMAIL = /mailto:|[\w.+-]+@[\w-]+\.\w/;

describe('the bug report form', () => {
  it('asks every question once, in this order', () => {
    expect(body().flatMap((q) => q.id ?? [])).toEqual([
      'where',
      'what-happened',
      'expected',
      'steps',
      'output',
      'how-often',
      'machine',
      'system-version',
      'version',
      'pictures',
    ]);
  });

  it.each(REQUIRED)('requires %s', (id) => {
    expect(question(id).validations?.required).toBe(true);
  });

  it.each(OPTIONAL)('leaves %s optional', (id) => {
    expect(question(id).validations?.required ?? false).toBe(false);
  });

  it.each(['where', 'how-often', 'machine'])('offers a list for %s', (id) => {
    expect(question(id).type).toBe('dropdown');
    expect(question(id).attributes.options?.length).toBeGreaterThan(1);
  });

  // GitHub selects a required list's first option by itself, so a skipped question would file a false answer.
  it.each(['where', 'how-often', 'machine'])('starts the list for %s at "Not sure"', (id) => {
    expect(question(id).attributes.options?.[0]).toBe('Not sure');
  });

  it("names the extension's own parts, and lets a reporter name one the list does not hold", () => {
    expect(question('where').attributes.options).toEqual(
      expect.arrayContaining(['The side panel', 'Reading the broker page', 'Something else']),
    );
  });

  it('asks for the Chrome version and the extension version', () => {
    expect(question('system-version').attributes.label).toContain('Chrome');
    expect(question('version').attributes.label).toBe('steadyhand version');
  });

  it('keeps a message exactly as it was printed', () => {
    expect(question('output').attributes.render).toBe('shell');
  });

  it('warns against pasting secrets, personal details or account figures before the first question', () => {
    expect(body()[0]?.type).toBe('markdown');
    expect(body()[0]?.attributes.value).toContain('Leave out passwords, keys, tokens and personal details: a report is public.');
    expect(question('pictures').attributes.description).toContain('account number');
  });

  it('shows no email address', () => {
    expect(source()).not.toMatch(EMAIL);
  });
});

describe('the new issue page', () => {
  it('offers the forms only, never an empty box', () => {
    const config = parse(read('.github/ISSUE_TEMPLATE/config.yml')) as Record<string, unknown>;
    expect(config['blank_issues_enabled']).toBe(false);
  });
});

describe('the README', () => {
  it('sends bug reports to the form, and shows no email address', () => {
    const readme = read('README.md');
    expect(readme).toContain('issues/new?template=bug.yml');
    expect(readme).not.toMatch(EMAIL);
  });
});

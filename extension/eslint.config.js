import js from '@eslint/js';
import { defineConfig, globalIgnores } from 'eslint/config';
import tseslint from 'typescript-eslint';

// Named before it is exported: coverage counts a declaration, never a bare `export default`
// expression (#374 AC6), so this file's code is measured.
const config = defineConfig(
  globalIgnores(['dist/', 'coverage/']),
  js.configs.recommended,
  tseslint.configs.strictTypeChecked,
  { languageOptions: { parserOptions: { projectService: true, tsconfigRootDir: import.meta.dirname } } },
  { linterOptions: { reportUnusedDisableDirectives: 'error' } },
  // repo-template's two rule entries (#636). A number formats one way in a template (`line ${n}`).
  // Every other option is named, because options given here replace the strict preset's, and the
  // rule's own defaults allow null too.
  {
    rules: {
      '@typescript-eslint/restrict-template-expressions': [
        'error',
        {
          allowAny: false,
          allowArray: false,
          allowBoolean: false,
          allowNever: false,
          allowNullish: false,
          allowNumber: true,
          allowRegExp: false,
        },
      ],
      // `{ key: _key, ...rest }` leaves a key out of a copy; the rule's other defaults stay.
      '@typescript-eslint/no-unused-vars': ['error', { ignoreRestSiblings: true }],
    },
  },
);

export default config;

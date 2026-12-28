import shyden from '@shyden-labs/eslint-config';
import { defineConfig, globalIgnores } from 'eslint/config';

// repo-template's ESLint rules, from its shared package (v0.6.0, shyden-labs/repo-template#391): a project only adds
// to them, never loosens one (docs/adopting.md, part 3). Named before it is exported: coverage counts a declaration,
// never a bare `export default` expression (#374 AC6), so this file's code is measured.
const config = defineConfig(globalIgnores(['dist/', 'coverage/']), shyden({ tsconfigRootDir: import.meta.dirname }));

export default config;

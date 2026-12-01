import { defineConfig } from "@playwright/test";
import { desktopProjects } from "@shyden-labs/playwright-devices/desktop";

// The smoke after a deploy (#614; Shyden's global rule 2026-11-30): a few fast checks on what was
// just deployed, never a check before a merge. It runs on the browsers every project shares, as
// the browser suite does, each headless: Chromium names its channel too, since only the full
// Chromium build loads an extension headless, never Playwright's headless shell. No retry: a
// failed check fails the run by name.
const config = defineConfig({
  testDir: "tests/smoke",
  retries: 0,
  forbidOnly: true,
  projects: desktopProjects(["chromium", "chrome", "msedge"]).map((project) => ({
    ...project,
    use: { channel: project.use?.channel ?? "chromium", headless: true },
  })),
});

export default config;

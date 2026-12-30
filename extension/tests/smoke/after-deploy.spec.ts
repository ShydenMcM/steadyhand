import { chromium, expect, test, type Worker } from "@playwright/test";
import { rm } from "node:fs/promises";
import { DISCLAIMER } from "../../packages/shell/src/advice-view.ts";

// The smoke after a deploy (#614; Shyden's global rule 2026-11-30: "the smoke test happens after
// the deploy is completed to ensure that it is healthy"). It runs on a deployed zip, downloaded and
// unpacked, never on a build of its own: the zip attached to each pull request (`smoke-dev` in
// .github/workflows/pull-request.yml, #636); TEST's and PROD's are #615. A few fast checks: the
// extension loads, its service worker starts, its side panel page shows its first screen, and
// nothing logs an error. Each check that fails says which; nothing is retried.

/** The unpacked zip the job hands over. */
const deployed = (): string => {
  const path = process.env["SMOKE_EXTENSION"];
  if (path === undefined || path === "") {
    throw new Error("SMOKE_EXTENSION names no unpacked extension to check");
  }
  return path;
};

test("the deployed extension loads, starts its service worker and shows its side panel, with no error logged", async () => {
  const extension = deployed();
  const info = test.info();
  const { channel } = info.project.use;
  const profile = info.outputPath("profile");
  const context = await chromium.launchPersistentContext(profile, {
    ...(channel === undefined ? {} : { channel }),
    headless: true,
    args: ["--enable-unsafe-extension-debugging"],
    ignoreDefaultArgs: ["--disable-extensions"],
  });
  try {
    const errors: string[] = [];
    context.on("weberror", (error) => {
      errors.push(`uncaught: ${error.error().message}`);
    });
    const browser = context.browser();
    if (browser === null) {
      throw new Error("the browser gave no handle to load the extension with");
    }
    // Each check that fails says which (#614 AC2): a zip with no service worker made the browser's
    // own error the only message (probe run 46329017171), so each step names its check.
    const started = context
      .waitForEvent("serviceworker", {
        predicate: (worker: Worker) => worker.url().endsWith("/service-worker.js"),
      })
      .catch((error: unknown) => {
        throw new Error(`the service worker starts: ${String(error)}`);
      });
    // Held until awaited, so a failed load is reported as the load, not as this wait.
    void started.catch(() => undefined);
    const devtools = await browser.newBrowserCDPSession();
    const { id } = await devtools
      .send("Extensions.loadUnpacked", { path: extension })
      .catch((error: unknown) => {
        throw new Error(`the extension loads: ${String(error)}`);
      });
    const own = `chrome-extension://${id}/`;

    const worker = await started;
    expect
      .soft(worker.url(), "the service worker is the extension's own")
      .toBe(`${own}service-worker.js`);
    expect
      .soft(await worker.evaluate(() => typeof chrome.runtime.id), "the service worker runs")
      .toBe("string");

    const panel = await context.newPage();
    panel.on("console", (message) => {
      if (message.type() === "error") {
        errors.push(`console: ${message.text()}`);
      }
    });
    await panel.goto(`${own}side-panel.html`);
    await expect
      .soft(panel.locator("#disclaimer"), "the side panel shows its first screen")
      .toHaveText(DISCLAIMER);
    expect.soft(errors, "nothing logged an error").toEqual([]);
  } finally {
    await context.close();
    await rm(profile, { recursive: true, force: true });
  }
});

// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { defineConfig } from "@playwright/test";

// Smoke tests for the rendered Quarto site (run `make site` first).
// A tiny static server serves ../_site over HTTP, as a real host would.
// CHROME_PATH, if set, names the Chrome to use (playwright.config.ts).
const chrome = process.env.CHROME_PATH
  ? { launchOptions: { executablePath: process.env.CHROME_PATH } }
  : { channel: "chrome" };

export default defineConfig({
  testDir: "e2e-site",
  // Several tests visit many pages one after another, and the pages grew with the problem banks
  // (2026-12-16): 30 s per test, Playwright's default, ran out on the skip-the-setup test.
  timeout: 120_000,
  reporter: [["list"]],
  use: { ...chrome, baseURL: "http://127.0.0.1:4877", viewport: { width: 1280, height: 1000 } },
  webServer: {
    command: "node scripts/serve.mjs ../_site 4877",
    url: "http://127.0.0.1:4877/index.html",
    reuseExistingServer: false,
  },
});

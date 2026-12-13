// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { defineConfig } from "@playwright/test";

// Uses the Chrome already installed on the machine (channel "chrome"),
// so `npx playwright install` is not needed. Run `make explorer` first.
// CHROME_PATH, if set, names another Chrome to use instead, such as Chrome for
// Testing's chrome-headless-shell on a server (the Makefile sets it).
const chrome = process.env.CHROME_PATH
  ? { launchOptions: { executablePath: process.env.CHROME_PATH } }
  : { channel: "chrome" };

export default defineConfig({
  testDir: "e2e",
  fullyParallel: true,
  // At most 4 browsers at once: a many-core machine with a process limit runs
  // out of threads with Playwright's default of one worker per two cores.
  workers: 4,
  reporter: [["list"]],
  use: { ...chrome, viewport: { width: 1200, height: 900 } },
});

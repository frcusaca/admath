// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { expect, test } from "@playwright/test";

// The page-width dropdown (site-width.html; user, 2026-12-30) and centered fixed-size pictures.
const PAGE = "/notebooks/00_vectors_and_inner_product.html";

test("the page-width dropdown offers three widths, applies them and remembers the choice", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(PAGE);
  const select = page.locator("main.content .page-width-choice select");
  await expect(select).toHaveValue("narrow-left");
  expect(await select.locator("option").allTextContents()).toEqual(["Narrow, left", "Narrow, centered", "Full width"]);
  const box = () => page.evaluate(() => {
    const p = [...document.querySelectorAll("main.content p")].find((e) => e.getBoundingClientRect().width > 300)!;
    const r = p.getBoundingClientRect();
    const col = document.querySelector("main.content")!.getBoundingClientRect();
    return { left: r.left - col.left, right: col.right - r.right, width: r.width, rem: parseFloat(getComputedStyle(document.documentElement).fontSize) };
  });
  const left = await box();
  expect(left.left).toBeLessThan(5);
  await select.selectOption("narrow-center");
  const center = await box();
  expect(Math.abs(center.left - center.right)).toBeLessThan(5);
  await select.selectOption("full");
  const full = await box();
  expect(full.width).toBeGreaterThan(50 * full.rem + 50);
  await page.reload();
  await expect(page.locator("main.content .page-width-choice select")).toHaveValue("full");
  expect(await page.evaluate(() => document.documentElement.classList.contains("width-full"))).toBe(true);
});

test("a fixed-size picture sits centered under the text block", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(PAGE);
  const r = await page.evaluate(() => {
    const img = [...document.querySelectorAll("main.content .cell-output-display img")]
      .find((e) => (e as HTMLImageElement).complete && e.getBoundingClientRect().width > 100 && e.getBoundingClientRect().width < 700)!;
    const out = img.closest(".cell-output-display")!.getBoundingClientRect();
    const b = img.getBoundingClientRect();
    return { leftGap: b.left - out.left, rightGap: out.right - b.right };
  });
  expect(Math.abs(r.leftGap - r.rightGap)).toBeLessThan(3);
  expect(r.leftGap).toBeGreaterThan(10);
});

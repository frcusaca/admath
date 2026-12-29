// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { expect, test } from "@playwright/test";

// The speed bump (site-speedbump.html; user, 2026-12-27 and 2026-12-29): before each Part and each
// Mastery Coins heading, a stretch of page a few screens long in which a striped panel stays pinned
// (position: sticky) while the page scrolls, counting down to the heading. Site only.
const PAGE = "/notebooks/00_vectors_and_inner_product.html";

test.beforeEach(async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(PAGE);
});

test("a bump comes before each Part heading but the first, and before each Mastery Coins heading", async ({ page }) => {
  const r = await page.evaluate(() => {
    const main = document.querySelector("main.content")!;
    const parts = Array.from(main.querySelectorAll("section > h2")).filter((h) => /^Part\s/.test((h.textContent || "").trim()));
    const wanted = [...parts.slice(1), ...Array.from(main.querySelectorAll("section > h3.coins"))];
    const before = (h: Element) => {
      const sec = h.parentElement;
      const prev = sec && sec.tagName === "SECTION" && sec.firstElementChild === h ? sec.previousElementSibling : h.previousElementSibling;
      return prev?.classList.contains("speed-bump") ?? false;
    };
    const bumps = Array.from(main.querySelectorAll(".speed-bump"));
    return {
      wanted: wanted.length,
      coins: main.querySelectorAll("h3.coins").length,
      firstPartBare: !before(parts[0]),
      missing: wanted.filter((h) => !before(h)).map((h) => h.textContent),
      bumps: bumps.length,
      hidden: bumps.filter((b) => b.getAttribute("aria-hidden") === "true").length,
      long: bumps.filter((b) => b.getBoundingClientRect().height >= 3 * window.innerHeight).length,
      sticky: bumps.filter((b) => getComputedStyle(b.querySelector(".speed-bump-panel")!).position === "sticky").length,
      scrollers: bumps.filter((b) => /auto|scroll/.test(getComputedStyle(b).overflowY)).length,
    };
  });
  expect(r.coins).toBeGreaterThan(0);
  expect(r.wanted).toBeGreaterThan(r.coins);
  expect(r.missing).toEqual([]);
  expect(r.firstPartBare).toBe(true);
  expect(r.bumps).toBe(r.wanted);
  expect(r.hidden).toBe(r.bumps);     // decoration: screen readers skip it
  expect(r.long).toBe(r.bumps);       // several screens of page
  expect(r.sticky).toBe(r.bumps);     // the panel is pinned by CSS, not by catching the wheel
  expect(r.scrollers).toBe(0);        // no scroll of its own to get stuck in
});

test("the panel stays pinned while the page scrolls through the bump, counts down, then lets go", async ({ page }) => {
  const bump = page.locator("main.content .speed-bump:has(+ section > h2)").first();
  const panel = bump.locator(".speed-bump-panel");
  const words = bump.locator(".speed-bump-words");
  // the top of the bump at the top of the window: the panel has just pinned
  await bump.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().top + window.scrollY));
  await page.waitForTimeout(100);
  const top0 = (await panel.boundingBox())!.y;
  await expect(words).toHaveText(/^Speed bump: [23] more screens before Part 0\.\d+ …$/);
  // the page scrolls by the wheel, as a reader would (the pointer over the text column, not the
  // sidebar): the panel does not move on screen, the page does
  const box = (await panel.boundingBox())!;
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  const y0 = await page.evaluate(() => window.scrollY);
  for (let i = 0; i < 6; i++) await page.mouse.wheel(0, 300);
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBeGreaterThan(y0 + 1000);
  expect((await panel.boundingBox())!.y).toBeCloseTo(top0, 0);
  await expect(words).toHaveText(/^Speed bump: [12] more screens? before Part 0\.\d+ …$/);
  // past the end of the bump the panel scrolls away and names the heading
  await bump.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().bottom + window.scrollY - 200));
  await expect(words).toHaveText(/^Here comes Part 0\.\d+: .+/);
  expect((await panel.boundingBox())!.y).toBeLessThan(top0 - 100);
});

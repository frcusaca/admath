// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { expect, test } from "@playwright/test";

// The speed bump (site-speedbump.html; user, 2026-12-27): a striped band with a scroll of its own
// before each Part and each Mastery Coins heading, site only.
const PAGE = "/notebooks/00_vectors_and_inner_product.html";

test.beforeEach(async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(PAGE);
});

test("a band comes before each Part heading but the first, and before each Mastery Coins heading", async ({ page }) => {
  const r = await page.evaluate(() => {
    const main = document.querySelector("main.content")!;
    const parts = Array.from(main.querySelectorAll("section > h2")).filter((h) => /^Part\s/.test((h.textContent || "").trim()));
    const wanted = [...parts.slice(1), ...Array.from(main.querySelectorAll("section > h3.coins"))];
    // the band sits right before the heading, or right before the heading's own section
    const before = (h: Element) => {
      const sec = h.parentElement;
      const prev = sec && sec.tagName === "SECTION" && sec.firstElementChild === h ? sec.previousElementSibling : h.previousElementSibling;
      return prev?.classList.contains("speed-bump") ?? false;
    };
    const bands = Array.from(main.querySelectorAll(".speed-bump"));
    return {
      wanted: wanted.length,
      coins: main.querySelectorAll("h3.coins").length,
      firstPartBare: !before(parts[0]),
      missing: wanted.filter((h) => !before(h)).map((h) => h.textContent),
      bands: bands.length,
      hidden: bands.filter((b) => b.getAttribute("aria-hidden") === "true" && b.getAttribute("tabindex") === "-1").length,
      tall: bands.filter((b) => b.scrollHeight > 3 * b.clientHeight).length,
      wide: bands.filter((b) => Math.abs(b.getBoundingClientRect().width - (b.parentElement as HTMLElement).clientWidth) <= 1).length,
    };
  });
  expect(r.coins).toBeGreaterThan(0);
  expect(r.wanted).toBeGreaterThan(r.coins);
  expect(r.missing).toEqual([]);
  expect(r.firstPartBare).toBe(true);   // the first Part sits under the title and the setup
  expect(r.bands).toBe(r.wanted);
  expect(r.hidden).toBe(r.bands);   // decoration: screen readers and Tab skip it
  expect(r.tall).toBe(r.bands);     // several screens inside
  expect(r.wide).toBe(r.bands);     // as wide as its column
});

test("the wheel over a band scrolls the band first, counts down, then scrolls the page", async ({ page }) => {
  const band = page.locator("main.content .speed-bump:has(+ section > h2)").first();
  await band.evaluate((b) => b.scrollIntoView({ block: "center" }));
  await page.waitForTimeout(200);
  const box = (await band.boundingBox())!;
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  const words = band.locator(".speed-bump-words");
  const first = await words.textContent();
  expect(first).toMatch(/^Speed bump: \d+ more screens before Part 0\.\d+ …$/);
  const y0 = await page.evaluate(() => window.scrollY);

  // down: the band moves, the page does not
  for (let i = 0; i < 8; i++) await page.mouse.wheel(0, 300);
  await expect.poll(() => band.evaluate((b) => b.scrollTop)).toBeGreaterThan(1000);
  expect(await page.evaluate(() => window.scrollY)).toBe(y0);
  // the count goes down as the band is used up
  await band.evaluate((b) => { b.scrollTop = b.scrollHeight - b.clientHeight - 600; });
  await expect(words).toHaveText(/^Speed bump: 1 more screen before Part 0\.\d+ …$/);
  expect(await words.textContent()).not.toBe(first);

  // at its end the sign names the heading, and the wheel goes on to the page
  await expect.poll(async () => {
    await page.mouse.wheel(0, 300);
    await page.waitForTimeout(150);
    return page.evaluate(() => window.scrollY);
  }, { timeout: 20_000 }).toBeGreaterThan(y0 + 100);
  expect(await band.evaluate((b) => Math.round(b.scrollHeight - b.clientHeight - b.scrollTop))).toBeLessThanOrEqual(1);
  await expect(words).toHaveText(/^Here comes Part 0\.\d+: .+/);
});

test("scrolling up, a band out of sight above waits at its bottom, so it slows the way back too", async ({ page }) => {
  const band = page.locator("main.content .speed-bump").first();
  // jump the page well past the band; it is out of sight above
  await band.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().bottom + window.scrollY + 2000));
  await expect.poll(() => band.evaluate((b) => Math.round(b.scrollHeight - b.clientHeight - b.scrollTop))).toBeLessThanOrEqual(1);
  await band.evaluate((b) => b.scrollIntoView({ block: "center" }));
  await page.waitForTimeout(200);
  const box = (await band.boundingBox())!;
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  const y0 = await page.evaluate(() => window.scrollY);
  const top0 = await band.evaluate((b) => b.scrollTop);
  for (let i = 0; i < 4; i++) await page.mouse.wheel(0, -300);
  await expect.poll(() => band.evaluate((b) => b.scrollTop)).toBeLessThan(top0 - 500);
  expect(await page.evaluate(() => window.scrollY)).toBe(y0);
});

test("a wheel step over a band is caught even when the gesture belongs to the page", async ({ page }) => {
  // Browsers lock a wheel gesture to what it started over (user, 2026-12-28: "The blocker section
  // isn't catching the mouse. I have to click on it."). A step aimed at the page's text, with the
  // pointer over a band, must still go to the band, and the page must not move.
  const band = page.locator("main.content .speed-bump:has(+ section > h2)").first();
  await band.evaluate((b) => { b.scrollIntoView({ block: "center" }); b.scrollTop = 0; });
  await page.waitForTimeout(200);
  const r = await band.evaluate((b) => {
    const box = b.getBoundingClientRect();
    const y0 = window.scrollY;
    const e = new WheelEvent("wheel", {
      deltaY: 300, deltaMode: 0, clientX: box.left + box.width / 2, clientY: box.top + box.height / 2,
      bubbles: true, cancelable: true,
    });
    document.body.dispatchEvent(e);   // aimed at the page, not at the band
    return { caught: e.defaultPrevented, top: b.scrollTop, moved: window.scrollY - y0 };
  });
  expect(r.caught).toBe(true);
  expect(r.top).toBeGreaterThan(200);
  expect(r.moved).toBe(0);
});

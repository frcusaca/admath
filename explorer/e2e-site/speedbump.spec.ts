// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { expect, test } from "@playwright/test";

// The speed bump (site-speedbump.html; user, 2026-12-27 and 2026-12-29): before each Part and each
// Mastery Coins heading, a stretch of page a few screens long in which a striped panel stays pinned
// (position: sticky) while the page scrolls, counting down to the heading. Site only. A fast fling of
// the wheel is held halfway and at the end (user, 2026-12-29: "require at least a 3rd scroll").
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
  for (let i = 0; i < 6; i++) {
    await page.mouse.wheel(0, 300);
    await page.waitForTimeout(350);   // separate scrolls: a fling would be held halfway
  }
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBeGreaterThan(y0 + 1000);
  expect((await panel.boundingBox())!.y).toBeCloseTo(top0, 0);
  await expect(words).toHaveText(/^Speed bump: [12] more screens? before Part 0\.\d+ …$/);
  // past the end of the bump the panel scrolls away and names the heading
  await bump.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().bottom + window.scrollY - 200));
  await expect(words).toHaveText(/^Here comes Part 0\.\d+: .+/);
  expect((await panel.boundingBox())!.y).toBeLessThan(top0 - 100);
});


// Where the stops of the first bump before a Part sit, as scroll positions: halfway through the
// stretch in which the panel is pinned, and at its end, where the sign says "Here comes ...".
async function stopsOf(page: import("@playwright/test").Page) {
  return page.evaluate(() => {
    const bump = document.querySelector("main.content .speed-bump:has(+ section > h2)") as HTMLElement;
    const panel = bump.querySelector(".speed-bump-panel") as HTMLElement;
    const rect = bump.getBoundingClientRect();
    const start = rect.top + scrollY - (innerHeight - panel.offsetHeight) / 2;
    const length = rect.height - panel.offsetHeight;
    return { start, half: Math.round(start + length / 2), end: Math.round(start + length), vh: innerHeight };
  });
}
// One flick of the wheel: many quick steps with no pause, the pointer over the text column.
async function flick(page: import("@playwright/test").Page, steps = 40, dy = 150) {
  for (let i = 0; i < steps; i++) await page.mouse.wheel(0, dy);
}
const scrollY = (page: import("@playwright/test").Page) => page.evaluate(() => window.scrollY);
async function above(page: import("@playwright/test").Page) {
  const s = await stopsOf(page);
  await page.evaluate((y) => window.scrollTo(0, y), s.start - s.vh);
  await page.mouse.move(700, 450);
  await page.waitForTimeout(400);
  return s;
}

test("one fast flick of the wheel from above a bump stops halfway, not past its end", async ({ page }) => {
  const s = await above(page);
  await flick(page);
  await page.waitForTimeout(400);
  const y = await scrollY(page);
  expect(y).toBeGreaterThan(s.start);
  expect(y).toBeLessThanOrEqual(s.half + 2);
  // the hold is gone once the flick is over: nothing keeps the page from scrolling
  await page.waitForTimeout(1100);
  expect(await page.evaluate(() => document.documentElement.classList.contains("speed-bump-held"))).toBe(false);
  expect(await page.evaluate(() => getComputedStyle(document.documentElement).overflowY)).not.toBe("hidden");
});

test("three separate flicks get through: halfway, the end, then on to the heading", async ({ page }) => {
  const s = await above(page);
  const at: number[] = [];
  for (let g = 0; g < 3; g++) {
    await flick(page);
    await page.waitForTimeout(500);   // the reader lifts the finger: a new gesture
    at.push(await scrollY(page));
  }
  expect(Math.abs(at[0] - s.half)).toBeLessThanOrEqual(2);
  expect(Math.abs(at[1] - s.end)).toBeLessThanOrEqual(2);
  expect(at[2]).toBeGreaterThan(s.end + s.vh);
});

test("a move of the mouse lets a held flick go on", async ({ page }) => {
  const s = await above(page);
  await flick(page, 25);
  expect(Math.abs((await scrollY(page)) - s.half)).toBeLessThanOrEqual(2);
  await page.mouse.move(760, 520);
  await flick(page, 10);
  expect(await scrollY(page)).toBeGreaterThan(s.half + 100);
});

test("a wheel that never pauses is held for a second at most", async ({ page }) => {
  const s = await above(page);
  // the page writes down where it is at every frame
  await page.evaluate(() => {
    const w = window as unknown as { trail: [number, number][] };
    w.trail = [];
    const f = () => { w.trail.push([performance.now(), Math.round(scrollY)]); requestAnimationFrame(f); };
    f();
  });
  const t0 = Date.now();
  while (Date.now() - t0 < 8000 && (await scrollY(page)) <= s.end + 10) {
    await page.mouse.wheel(0, 200);
    await page.waitForTimeout(30);
  }
  expect(await scrollY(page)).toBeGreaterThan(s.end + 10);
  // how long the page stayed at each stop
  const stays = await page.evaluate((stops) => {
    const trail = (window as unknown as { trail: [number, number][] }).trail;
    return stops.map((y) => {
      const at = trail.filter((p) => Math.abs(p[1] - y) <= 2).map((p) => p[0]);
      return at.length ? at[at.length - 1] - at[0] : 0;
    });
  }, [s.half, s.end]);
  expect(stays[0]).toBeGreaterThan(300);      // it was held ...
  expect(stays[1]).toBeGreaterThan(300);
  expect(stays[0]).toBeLessThan(1300);        // ... but never much longer than a second
  expect(stays[1]).toBeLessThan(1300);
});

test("Page Down, the keys and links are never held", async ({ page }) => {
  const s = await above(page);
  for (let i = 0; i < 8; i++) await page.keyboard.press("PageDown");
  await expect.poll(() => scrollY(page)).toBeGreaterThan(s.end + 50);
  // a wheel flick, then a key: the key ends the hold at once
  await above(page);
  await flick(page);
  await page.keyboard.press("PageDown");
  await expect.poll(() => scrollY(page)).toBeGreaterThan(s.half + 100);
  // a link to a Part heading lands on the heading, below its bump
  const id = await page.evaluate(() => document.querySelector("main.content .speed-bump + section")!.id);
  await page.goto(PAGE + "#" + id);
  await page.waitForTimeout(400);
  const top = await page.evaluate((i) => document.getElementById(i)!.getBoundingClientRect().top, id);
  expect(Math.abs(top)).toBeLessThan(120);
});

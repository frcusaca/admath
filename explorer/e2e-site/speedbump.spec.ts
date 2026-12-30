// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { expect, test, type Page } from "@playwright/test";

// The speed bump (site-speedbump.html; user, 2026-12-27 to 2026-12-30): before some headings, a
// stretch of page a few screens long in which a striped panel stays pinned (position: sticky)
// while the page scrolls, counting down to the heading. Site only. Two kinds: a big red one
// before each Part but the first (3.75 screens, three stops), a small yellow one before Mastery
// Coins, Beyond the coins, the Deep End, each Deep but the first, the cheat sheet and the
// proficiency check (1.5 screens, one stop). A fast fling of the wheel is held at each stop.
const PAGE = "/notebooks/00_vectors_and_inner_product.html";
const PART = { pages: 3.75, stops: [1 / 3, 2 / 3, 1] };
const SMALL = { pages: 1.5, stops: [1] };

test.beforeEach(async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
});

// Which kind of bump comes right before each heading of the page, by the heading's words.
async function kinds(page: Page) {
  return page.evaluate(() => {
    const main = document.querySelector("main.content")!;
    const out: Record<string, string> = {};
    for (const h of Array.from(main.querySelectorAll("section > h1, section > h2, section > h3"))) {
      const sec = h.parentElement!;
      const prev = sec.firstElementChild === h ? sec.previousElementSibling : h.previousElementSibling;
      const words = (h.textContent || "").replace(/\s+/g, " ").replace(/\s*\(\d+ coins?\)$/, "").trim();
      out[words] = prev?.classList.contains("speed-bump-part") ? "part" : prev?.classList.contains("speed-bump-small") ? "small" : "";
    }
    return out;
  });
}

test("Module 0: a big bump before each Part but the first, a small one before coins, Beyond the coins and the big sections", async ({ page }) => {
  await page.goto(PAGE);
  const k = await kinds(page);
  expect(k["Part 0.0: What is a vector?"]).toBe("");
  for (const p of ["0.1", "0.2", "0.3", "0.4", "0.5", "0.6"]) {
    const name = Object.keys(k).find((w) => w.startsWith("Part " + p + ":"))!;
    expect(k[name], name).toBe("part");
    expect(k["Mastery Coins " + p], "Mastery Coins " + p).toBe("small");
  }
  expect(k["Mastery Coins 0.0"]).toBe("small");
  expect(k["Beyond the coins: other ways to measure size"]).toBe("small");
  expect(k["Cheat sheet: three ways to say the same thing"]).toBe("small");
  expect(k["Proficiency check"]).toBe("small");
  expect(k["The Deep End"]).toBe("small");
  expect(k["Deep 0: The stretch test"]).toBe("");      // right under the Deep End's bump
  expect(k["Deep 3: Is the shortcut ever longer?"]).toBe("small");
  expect(k["Deep 9: Did they meet?"]).toBe("small");
  // not before every sub-section, nor Quarto's footnotes
  expect(k["How Mastery Coins work"]).toBe("");
  expect(k["One list of numbers, two ways to read it"]).toBe("");
  expect(k["Footnotes"] ?? "").toBe("");
  const r = await page.evaluate(() => {
    const bumps = Array.from(document.querySelectorAll("main.content .speed-bump")) as HTMLElement[];
    const size = (b: HTMLElement) => {
      const panel = b.querySelector(".speed-bump-panel") as HTMLElement;
      return { screens: (b.getBoundingClientRect().height - panel.offsetHeight) / innerHeight,
               width: panel.getBoundingClientRect().width, height: panel.offsetHeight,
               color: getComputedStyle(panel).backgroundImage };
    };
    const part = bumps.filter((b) => b.classList.contains("speed-bump-part")).map(size);
    const small = bumps.filter((b) => b.classList.contains("speed-bump-small")).map(size);
    return {
      part, small,
      hidden: bumps.filter((b) => b.getAttribute("aria-hidden") === "true").length,
      sticky: bumps.filter((b) => getComputedStyle(b.querySelector(".speed-bump-panel")!).position === "sticky").length,
      scrollers: bumps.filter((b) => /auto|scroll/.test(getComputedStyle(b).overflowY)).length,
      total: bumps.length,
    };
  });
  expect(r.hidden).toBe(r.total);     // decoration: screen readers skip it
  expect(r.sticky).toBe(r.total);     // the panel is pinned by CSS, not by catching the wheel
  expect(r.scrollers).toBe(0);        // no scroll of its own to get stuck in
  for (const p of r.part) expect(p.screens).toBeCloseTo(PART.pages, 1);
  for (const s of r.small) expect(s.screens).toBeCloseTo(SMALL.pages, 1);
  // the Part's panel is wider and taller; red stripes for a Part, yellow for the small ones
  expect(r.part[0].width).toBeGreaterThan(r.small[0].width + 200);
  expect(r.part[0].height).toBeGreaterThan(r.small[0].height * 1.5);
  expect(r.part[0].color).toContain("rgb(198, 40, 40)");
  expect(r.small[0].color).toContain("rgb(244, 211, 58)");
  for (const c of [r.part[0].color, r.small[0].color]) expect(c).not.toMatch(/rgb\((0, 114, 178|230, 159, 0|86, 180, 233|213, 94, 0)\)/);
});

test("the signs: a Part bump names the coming Part and the last one, a small bump the heading after it", async ({ page }) => {
  await page.goto(PAGE);
  const part = page.locator("main.content .speed-bump-part").nth(1);    // before Part 0.2
  await expect(part.locator(".speed-bump-words")).toHaveText("Speed bump: 4 more screens · Before Part 0.2 of 0.6");
  await part.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().bottom + window.scrollY - 200));
  await expect(part.locator(".speed-bump-words")).toHaveText("Here comes Part 0.2 of 0.6: Adding, subtracting and scaling");
  const coins = page.locator("main.content .speed-bump-small + section > h3.coins").nth(2);
  const coinsBump = page.locator("main.content .speed-bump-small:has(+ section > h3.coins)").nth(2);
  await expect(coins).toContainText("Mastery Coins 0.2");
  await expect(coinsBump.locator(".speed-bump-words")).toHaveText("Speed bump: 2 more screens · Before Mastery Coins 0.2");
  const deep = page.locator("main.content .speed-bump-small:has(+ section > h2:text-matches('^Deep 3'))");
  await expect(deep.locator(".speed-bump-words")).toHaveText("Speed bump: 2 more screens · Before Deep 3: Is the shortcut ever longer?");
  await deep.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().bottom + window.scrollY - 200));
  await expect(deep.locator(".speed-bump-words")).toHaveText("Here comes Deep 3: Is the shortcut ever longer?");
});

test("the panel stays pinned while the page scrolls through the bump, counts down, then lets go", async ({ page }) => {
  await page.goto(PAGE);
  const bump = page.locator("main.content .speed-bump-part").first();
  const panel = bump.locator(".speed-bump-panel");
  const words = bump.locator(".speed-bump-words");
  // the top of the bump at the top of the window: the panel has just pinned
  await bump.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().top + window.scrollY));
  await page.waitForTimeout(100);
  const top0 = (await panel.boundingBox())!.y;
  await expect(words).toHaveText(/^Speed bump: [34] more screens · Before Part 0\.1 of 0\.6$/);
  // the page scrolls by the wheel, as a reader would: the panel does not move on screen
  const box = (await panel.boundingBox())!;
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  const y0 = await pageY(page);
  for (let i = 0; i < 6; i++) {
    await page.mouse.wheel(0, 300);
    await page.waitForTimeout(350);   // separate scrolls: a fling would be held
  }
  await expect.poll(() => pageY(page)).toBeGreaterThan(y0 + 1000);
  expect((await panel.boundingBox())!.y).toBeCloseTo(top0, 0);
  await expect(words).toHaveText(/^Speed bump: [123] more screens? · Before Part 0\.1 of 0\.6$/);
  // past the end of the bump the panel scrolls away and names the heading
  await bump.evaluate((b) => window.scrollTo(0, b.getBoundingClientRect().bottom + window.scrollY - 200));
  await expect(words).toHaveText(/^Here comes Part 0\.1 of 0\.6: .+/);
  expect((await panel.boundingBox())!.y).toBeLessThan(top0 - 100);
});

// Where the stops of a bump sit, as scroll positions: parts of the way through the stretch in
// which the panel is pinned; the last at its end, where the sign says "Here comes ...".
async function stopsOf(page: Page, selector: string, nth = 0, at = PART.stops) {
  return page.evaluate(([sel, n, fractions]) => {
    const bump = document.querySelectorAll(sel as string)[n as number] as HTMLElement;
    const panel = bump.querySelector(".speed-bump-panel") as HTMLElement;
    const rect = bump.getBoundingClientRect();
    const start = rect.top + scrollY - (innerHeight - panel.offsetHeight) / 2;
    const length = rect.height - panel.offsetHeight;
    return { start, stops: (fractions as number[]).map((f) => Math.round(start + f * length)), vh: innerHeight };
  }, [selector, nth, at] as const);
}
// One flick of the wheel: many quick steps with no pause, the pointer over the text column.
async function flick(page: Page, steps = 40, dy = 150) {
  for (let i = 0; i < steps; i++) await page.mouse.wheel(0, dy);
}
const pageY = (page: Page) => page.evaluate(() => window.scrollY);
const isHeld = (page: Page) => page.evaluate(() => document.documentElement.classList.contains("speed-bump-held"));
// A screen above the first Part bump, the mouse over the text.
async function above(page: Page, selector = "main.content .speed-bump-part", nth = 0, at = PART.stops) {
  const s = await stopsOf(page, selector, nth, at);
  await page.evaluate((y) => window.scrollTo(0, y), s.start - s.vh);
  await page.mouse.move(700, 450);
  await page.waitForTimeout(400);
  return s;
}
// The page writes down where it is at every frame; how long it stayed at each of some places.
async function startTrail(page: Page) {
  await page.evaluate(() => {
    const w = window as unknown as { trail: [number, number][] };
    w.trail = [];
    const f = () => { w.trail.push([performance.now(), Math.round(window.scrollY)]); requestAnimationFrame(f); };
    f();
  });
}
async function stays(page: Page, places: number[]) {
  return page.evaluate((ys) => {
    const trail = (window as unknown as { trail: [number, number][] }).trail;
    return ys.map((y) => {
      const at = trail.filter((p) => Math.abs(p[1] - y) <= 2).map((p) => p[0]);
      return at.length ? at[at.length - 1] - at[0] : 0;
    });
  }, places);
}

test("one fast flick from above a Part bump stops at its first stop, not past it", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  await flick(page);
  await page.waitForTimeout(400);
  const y = await pageY(page);
  expect(y).toBeGreaterThan(s.start);
  expect(y).toBeLessThanOrEqual(s.stops[0] + 2);
  // the hold is gone once the flick is over: nothing keeps the page from scrolling
  await page.waitForTimeout(1100);
  expect(await isHeld(page)).toBe(false);
  expect(await page.evaluate(() => getComputedStyle(document.documentElement).overflowY)).not.toBe("hidden");
});

test("a Part bump takes four separate flicks: its three stops, then on to the heading", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  const at: number[] = [];
  for (let g = 0; g < 4; g++) {
    await flick(page);
    await page.waitForTimeout(500);   // the reader lifts the finger: a new gesture
    at.push(await pageY(page));
  }
  for (let i = 0; i < 3; i++) expect(Math.abs(at[i] - s.stops[i]), "stop " + i).toBeLessThanOrEqual(2);
  expect(at[3]).toBeGreaterThan(s.stops[2] + s.vh);
});

test("a small bump takes two flicks: its one stop at the end, then on", async ({ page }) => {
  await page.goto(PAGE);
  const sel = "main.content .speed-bump-small";
  const s = await above(page, sel, 2, SMALL.stops);       // before Mastery Coins 0.1
  await flick(page);
  await page.waitForTimeout(500);
  expect(Math.abs((await pageY(page)) - s.stops[0])).toBeLessThanOrEqual(2);
  await flick(page);
  await page.waitForTimeout(500);
  expect(await pageY(page)).toBeGreaterThan(s.stops[0] + s.vh);
});

test("Module 0's first bump: it is there while the page still loads, and holds a long fling from the top of Part 0.0", async ({ page }) => {
  // the first bump went in only once the whole page had loaded, seconds late (user, 2026-12-30:
  // "for part 0, the first speed bump fails but other work suitably")
  // (the scripts in Part 0.1's pictures let the page show its first part before the rest loads)
  await page.addInitScript(() => {
    const w = window as unknown as { firstBump: string };
    new MutationObserver(() => {
      if (!w.firstBump && document.querySelector(".speed-bump")) {
        w.firstBump = document.getElementById("the-deep-end") ? "after the end had loaded" : "while the page loaded";
      }
    }).observe(document, { childList: true, subtree: true });
  });
  await page.goto(PAGE);
  expect(await page.evaluate(() => (window as unknown as { firstBump: string }).firstBump)).toBe("while the page loaded");
  const sel = "main.content .speed-bump";
  const s = await stopsOf(page, sel, 0, SMALL.stops);
  expect(await page.evaluate(() => (document.querySelector("main.content .speed-bump + section") as HTMLElement).innerText)).toMatch(/^Mastery Coins 0\.0/);
  // from the top of Part 0.0, many screens above, one long burst of the wheel with no pause
  await page.evaluate(() => {
    const h = document.querySelector("main.content section[id^='part-0.0'] > h2") as HTMLElement;
    window.scrollTo(0, h.getBoundingClientRect().top + window.scrollY);
  });
  await page.mouse.move(700, 450);
  await page.waitForTimeout(400);
  expect(s.stops[0] - (await pageY(page))).toBeGreaterThan(10 * s.vh);
  await startTrail(page);
  const t0 = Date.now();
  while (Date.now() - t0 < 20000 && !(await isHeld(page)) && (await pageY(page)) < s.stops[0] + s.vh) {
    for (let i = 0; i < 5; i++) await page.mouse.wheel(0, 400);
  }
  const held = Date.now();            // the burst goes on while held
  while (Date.now() - held < 600) {
    await page.mouse.wheel(0, 400);
    await page.waitForTimeout(40);
  }
  expect((await stays(page, s.stops))[0]).toBeGreaterThan(300);
});

test("the page's first mouse move only says where the mouse is: it does not end the first hold", async ({ page }) => {
  // the mouse sits over the text before the page loads and never moves; the browser then reports
  // where it is (here, a move to the same place), which must not count as a move of the hand
  await page.mouse.move(700, 450);
  await page.goto(PAGE);
  const s = await stopsOf(page, "main.content .speed-bump-part");
  await page.evaluate((y) => window.scrollTo(0, y), s.start - s.vh);
  await page.waitForTimeout(400);
  await flick(page, 25);
  expect(Math.abs((await pageY(page)) - s.stops[0])).toBeLessThanOrEqual(2);
  for (let i = 0; i < 3; i++) {        // the wheel keeps turning past the moment a move may count
    await page.mouse.wheel(0, 150);
    await page.waitForTimeout(100);
  }
  await page.mouse.move(700, 450);
  await flick(page, 3);
  expect(Math.abs((await pageY(page)) - s.stops[0])).toBeLessThanOrEqual(2);
});

test("a move of the mouse lets a held flick go on, once the hold has lasted a moment", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  await flick(page, 25);
  expect(Math.abs((await pageY(page)) - s.stops[0])).toBeLessThanOrEqual(2);
  await page.waitForTimeout(150);   // the wheel is still turning: the same gesture, still held
  await flick(page, 3);
  await page.waitForTimeout(150);
  await page.mouse.move(760, 520);
  await flick(page, 10);
  expect(await pageY(page)).toBeGreaterThan(s.stops[0] + 100);
});

test("a wheel that never pauses is held for a second at most at each stop", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  await startTrail(page);
  const last = s.stops[s.stops.length - 1];
  const t0 = Date.now();
  while (Date.now() - t0 < 12000 && (await pageY(page)) <= last + 10) {
    await page.mouse.wheel(0, 200);
    await page.waitForTimeout(30);
  }
  expect(await pageY(page)).toBeGreaterThan(last + 10);
  for (const stay of await stays(page, s.stops)) {
    expect(stay).toBeGreaterThan(300);      // it was held ...
    expect(stay).toBeLessThan(1300);        // ... but never much longer than a second
  }
});

test("Page Down, the keys and links are never held", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  const last = s.stops[s.stops.length - 1];
  for (let i = 0; i < 10; i++) await page.keyboard.press("PageDown");
  await expect.poll(() => pageY(page)).toBeGreaterThan(last + 50);
  // a wheel flick, then a key: the key ends the hold at once
  await above(page);
  await flick(page);
  await page.keyboard.press("PageDown");
  await expect.poll(() => pageY(page)).toBeGreaterThan(s.stops[0] + 100);
  // a link to a Part heading lands on the heading, below its bump (once Page Down's glide is
  // over: a glide still running when the link is followed ends where it was going)
  let was = -1;
  await expect.poll(async () => { const y = await pageY(page); const still = y === was; was = y; await page.waitForTimeout(200); return still; }).toBe(true);
  const id = await page.evaluate(() => document.querySelector("main.content .speed-bump-part + section")!.id);
  await page.goto(PAGE + "#" + id);
  // (the browser may glide there; nothing holds it on the way)
  await expect.poll(() => page.evaluate((i) => Math.abs(document.getElementById(i)!.getBoundingClientRect().top), id)).toBeLessThan(120);
});

test("a problem bank: the big bump before each Part but the first, no small bumps before its sections", async ({ page }) => {
  await page.goto("/notebooks/part_0_problem_bank.html");
  const k = await kinds(page);
  const parts = Object.keys(k).filter((w) => /^Part \d/.test(w));
  expect(parts.length).toBeGreaterThan(2);
  expect(k[parts[0]]).toBe("");
  for (const p of parts.slice(1)) expect(k[p], p).toBe("part");
  expect(Object.entries(k).filter(([w, v]) => v === "small" && !/^Mastery Coins/.test(w))).toEqual([]);
});

// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { expect, test, type Page } from "@playwright/test";

// The speed bump (site-speedbump.html; user, 2026-12-27 to 2026-12-30): before some headings, a
// slim striped bar. A wheel or touch scroll down that brings the bar to the bottom of the window
// is held there, the end of the section just read on screen above it (user, 2026-12-30: "(I want
// to see text/images above the bumpers)"); more scrolls spend the bump, the sign says how much is
// left in percent and a progress bar in the bump's color fills; then the page goes on. Two kinds:
// a bright red one before each Part but the first (3.75 screens of wheel travel, 3 gestures after
// the arriving one), a yellow one before Mastery Coins, Beyond the coins, the Deep End, each Deep
// but the first, the cheat sheet and the proficiency check (1.5 screens, 1 gesture).
const PAGE = "/notebooks/00_vectors_and_inner_product.html";
const PARTS = "main.content .speed-bump-part";
const SMALLS = "main.content .speed-bump-small";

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
      const words = b.querySelector(".speed-bump-words") as HTMLElement;
      const ws = getComputedStyle(words);
      return { height: b.getBoundingClientRect().height, width: b.getBoundingClientRect().width,
               line: parseFloat(ws.lineHeight) || parseFloat(ws.fontSize) * 1.3,
               color: getComputedStyle(b).backgroundImage, chip: ws.backgroundColor, ink: ws.color };
    };
    return {
      part: bumps.filter((b) => b.classList.contains("speed-bump-part")).map(size),
      small: bumps.filter((b) => b.classList.contains("speed-bump-small")).map(size),
      hidden: bumps.filter((b) => b.getAttribute("aria-hidden") === "true").length,
      sticky: bumps.filter((b) => getComputedStyle(b).position === "sticky").length,
      total: bumps.length,
    };
  });
  expect(r.hidden).toBe(r.total);     // decoration: screen readers skip it
  expect(r.sticky).toBe(0);           // no pinned panel, no empty stretch of page
  // slim (user, 2026-12-30: "narrow the red and orange speed bumps to a one or two line"): a Part
  // bar about two lines of its words tall, a small one about one line and lower
  for (const p of r.part) expect(p.height).toBeLessThanOrEqual(Math.max(4 * p.line, 0.1 * 900));
  for (const s of r.small) expect(s.height).toBeLessThanOrEqual(Math.max(2.6 * s.line, 0.06 * 900));
  expect(r.small[0].height).toBeLessThan(r.part[0].height);
  // both the column's full width; bright red stripes for a Part, yellow for the small ones; the
  // words dark on a white chip
  expect(Math.abs(r.part[0].width - r.small[0].width)).toBeLessThanOrEqual(1);
  expect(r.part[0].color).toContain("rgb(255, 31, 31)");
  expect(r.small[0].color).toContain("rgb(244, 211, 58)");
  expect(r.part[0].chip).toBe("rgb(255, 255, 255)");
  expect(r.part[0].ink).toBe("rgb(26, 26, 26)");
  for (const c of [r.part[0].color, r.small[0].color]) expect(c).not.toMatch(/rgb\((0, 114, 178|230, 159, 0|86, 180, 233|213, 94, 0)\)/);
});

test("the signs: a Part bump names the Parts still to come, a small bump the heading after it", async ({ page }) => {
  await page.goto(PAGE);
  await expect(page.locator(PARTS).nth(1).locator(".speed-bump-words")).toHaveText("Speed bump: 100% left · Get ready for Parts 0.2 to 0.6");
  const coinsBump = page.locator("main.content .speed-bump-small:has(+ section > h3.coins)").nth(2);
  await expect(coinsBump.locator(".speed-bump-words")).toHaveText("Speed bump: 100% left · Before Mastery Coins 0.2");
  const deep = page.locator("main.content .speed-bump-small:has(+ section > h2:text-matches('^Deep 3'))");
  await expect(deep.locator(".speed-bump-words")).toHaveText("Speed bump: 100% left · Before Deep 3: Is the shortcut ever longer?");
});

// Where the page is held for a bump: the bar's bottom at the window's bottom.
async function holdOf(page: Page, selector: string, nth = 0) {
  return page.evaluate(([sel, n]) => {
    const bar = document.querySelectorAll(sel as string)[n as number] as HTMLElement;
    return { y: Math.round(bar.getBoundingClientRect().bottom + scrollY - innerHeight), vh: innerHeight };
  }, [selector, nth] as const);
}
// One flick of the wheel: many quick steps with no pause, the pointer over the text column.
async function flick(page: Page, steps = 40, dy = 150) {
  for (let i = 0; i < steps; i++) await page.mouse.wheel(0, dy);
}
const pageY = (page: Page) => page.evaluate(() => window.scrollY);
const isHeld = (page: Page) => page.evaluate(() => document.documentElement.classList.contains("speed-bump-held"));
// A screen and a half above where a bump holds, the mouse over the text.
async function above(page: Page, selector = PARTS, nth = 0) {
  const s = await holdOf(page, selector, nth);
  await page.evaluate((y) => window.scrollTo(0, y), s.y - 1.5 * s.vh);
  await page.mouse.move(700, 450);
  await page.waitForTimeout(400);
  return s;
}
// The bar on screen, its words, its progress bar, and what lies above it.
async function view(page: Page, selector: string, nth = 0) {
  return page.evaluate(([sel, n]) => {
    const bar = document.querySelectorAll(sel as string)[n as number] as HTMLElement;
    const rect = bar.getBoundingClientRect();
    const meter = bar.querySelector(".speed-bump-meter") as HTMLElement;
    const fill = bar.querySelector(".speed-bump-fill") as HTMLElement;
    // what the reader sees above the bar: points down the column, each hit must be page content
    // of the section before the bar, never the bump, and some of them text or a picture
    const before = bar.previousElementSibling as HTMLElement;
    const x = rect.left + rect.width / 2;
    const hits: string[] = [];
    let content = 0;
    for (let y = 60; y < rect.top - 10; y += 40) {
      for (const dx of [-0.3, -0.1, 0.1, 0.3]) {
        const el = document.elementFromPoint(x + dx * rect.width, y) as HTMLElement | null;
        if (!el) continue;
        if (el.closest(".speed-bump")) hits.push("bump");
        else if (before.contains(el)) { hits.push("before"); if (el.closest("p, li, img, svg, pre, table, h1, h2, h3, h4, .cell-output, .katex, figure, canvas, iframe")) content++; }
        else hits.push(el.tagName.toLowerCase());
      }
    }
    return { top: rect.top, bottom: rect.bottom, vh: innerHeight, words: (bar.querySelector(".speed-bump-words") as HTMLElement).textContent,
             meter: getComputedStyle(meter).display !== "none", fill: fill.getBoundingClientRect().width / meter.getBoundingClientRect().width,
             fillColor: getComputedStyle(fill).backgroundColor, bumpHits: hits.filter((h) => h === "bump").length,
             beforeHits: hits.filter((h) => h === "before").length, content };
  }, [selector, nth] as const);
}

test("a wheel scroll down stops with the bar at the window's bottom, the section's end above it", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  await flick(page);
  await page.waitForTimeout(400);
  expect(await isHeld(page)).toBe(true);
  expect(Math.abs((await pageY(page)) - s.y)).toBeLessThanOrEqual(2);
  const v = await view(page, PARTS);
  expect(Math.abs(v.bottom - v.vh)).toBeLessThanOrEqual(3);
  expect(v.top).toBeGreaterThan(v.vh * 0.85);              // slim: the screen is the page's own
  expect(v.bumpHits).toBe(0);
  expect(v.beforeHits).toBeGreaterThan(20);                // the section just read fills the screen
  expect(v.content).toBeGreaterThan(5);                    // its text and pictures, not blank space
  // the progress bar shows on the hold, in the bump's color, still empty
  expect(v.meter).toBe(true);
  expect(v.fill).toBeLessThan(0.01);
  expect(v.fillColor).toBe("rgb(255, 31, 31)");
  expect(v.words).toBe("Speed bump: 100% left · Get ready for Parts 0.1 to 0.6");
});

test("a Part bump: one fling is held, three more separate flicks count it down, then the page goes on", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  await flick(page);                   // one long fling: held at the bar, spends nothing
  await page.waitForTimeout(500);
  expect(Math.abs((await pageY(page)) - s.y)).toBeLessThanOrEqual(2);
  const left = [100, 67, 34];
  const fills: number[] = [];
  for (let g = 0; g < 2; g++) {
    await flick(page);
    await page.waitForTimeout(500);   // the reader lifts the finger: a new gesture
    expect(Math.abs((await pageY(page)) - s.y), "flick " + g).toBeLessThanOrEqual(2);
    const v = await view(page, PARTS);
    expect(v.words).toBe("Speed bump: " + left[g + 1] + "% left · Get ready for Parts 0.1 to 0.6");
    fills.push(v.fill);
  }
  expect(fills[0]).toBeGreaterThan(0.25);
  expect(fills[1]).toBeGreaterThan(fills[0] + 0.25);
  await flick(page);
  await page.waitForTimeout(500);
  expect(await isHeld(page)).toBe(false);
  expect(await pageY(page)).toBeGreaterThan(s.y + s.vh);
  const v = await view(page, PARTS);
  expect(v.words).toMatch(/^Here comes Part 0\.1: .+/);
  expect(v.fill).toBeGreaterThan(0.99);                     // full once it lets go
});

test("a small bump takes two flicks: the one that brings it down, then one more", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page, SMALLS, 2);                   // before Mastery Coins 0.2
  await flick(page);
  await page.waitForTimeout(500);
  expect(Math.abs((await pageY(page)) - s.y)).toBeLessThanOrEqual(2);
  const v = await view(page, SMALLS, 2);
  expect(Math.abs(v.bottom - v.vh)).toBeLessThanOrEqual(3);
  expect(v.words).toBe("Speed bump: 100% left · Before Mastery Coins 0.2");
  expect(v.fillColor).toBe("rgb(224, 184, 0)");
  expect(v.bumpHits).toBe(0);
  expect(v.content).toBeGreaterThan(5);
  await flick(page);
  await page.waitForTimeout(500);
  expect(await pageY(page)).toBeGreaterThan(s.y + s.vh);
});

test("nothing is held after the cap, the bump keeps waiting, and scrolling up is never held", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  await flick(page, 25);
  await page.waitForTimeout(300);
  expect(await isHeld(page)).toBe(true);
  await page.waitForTimeout(1700);
  expect(await isHeld(page)).toBe(false);
  expect(await page.evaluate(() => getComputedStyle(document.documentElement).overflowY)).not.toBe("hidden");
  // waiting does not pass the bump: the next scroll down at the bar is held again and spends it
  await flick(page);
  await page.waitForTimeout(400);
  expect(Math.abs((await pageY(page)) - s.y)).toBeLessThanOrEqual(2);
  expect((await view(page, PARTS)).words).toBe("Speed bump: 67% left · Get ready for Parts 0.1 to 0.6");
  // up goes at once, while held, and down past nothing on the way up
  await page.mouse.wheel(0, -600);
  await expect.poll(() => pageY(page)).toBeLessThan(s.y - 300);
  expect(await isHeld(page)).toBe(false);
  // from below a bump, scrolling up through it is never held
  await page.evaluate((y) => window.scrollTo(0, y + 2 * innerHeight), s.y);
  await page.waitForTimeout(300);
  const y0 = await pageY(page);
  for (let i = 0; i < 30; i++) await page.mouse.wheel(0, -150);
  await expect.poll(() => pageY(page)).toBeLessThan(y0 - 3000);
  expect(await isHeld(page)).toBe(false);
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
  const s = await holdOf(page, sel, 0);
  expect(await page.evaluate(() => (document.querySelector("main.content .speed-bump + section") as HTMLElement).innerText)).toMatch(/^Mastery Coins 0\.0/);
  // from the top of Part 0.0, many screens above, one long burst of the wheel with no pause
  await page.evaluate(() => {
    const h = document.querySelector("main.content section[id^='part-0.0'] > h2") as HTMLElement;
    window.scrollTo(0, h.getBoundingClientRect().top + window.scrollY);
  });
  await page.mouse.move(700, 450);
  await page.waitForTimeout(400);
  expect(s.y - (await pageY(page))).toBeGreaterThan(10 * s.vh);
  const t0 = Date.now();
  while (Date.now() - t0 < 20000 && !(await isHeld(page)) && (await pageY(page)) < s.y + s.vh) {
    for (let i = 0; i < 5; i++) await page.mouse.wheel(0, 400);
  }
  const held = Date.now();            // the burst goes on while held
  while (Date.now() - held < 600) {
    await page.mouse.wheel(0, 400);
    await page.waitForTimeout(40);
  }
  expect(await isHeld(page)).toBe(true);
  expect(Math.abs((await pageY(page)) - s.y)).toBeLessThanOrEqual(2);
});

test("Page Down, the keys and links are never held", async ({ page }) => {
  await page.goto(PAGE);
  const s = await above(page);
  for (let i = 0; i < 4; i++) await page.keyboard.press("PageDown");
  await expect.poll(() => pageY(page)).toBeGreaterThan(s.y + 50);
  expect(await isHeld(page)).toBe(false);
  // a wheel flick, then a key: the key ends the hold at once
  await above(page);
  await flick(page);
  await page.waitForTimeout(300);
  expect(await isHeld(page)).toBe(true);
  await page.keyboard.press("PageDown");
  await expect.poll(() => pageY(page)).toBeGreaterThan(s.y + 100);
  // a link to a Part heading lands on the heading, below its bar (once Page Down's glide is over)
  let was = -1;
  await expect.poll(async () => { const y = await pageY(page); const still = y === was; was = y; await page.waitForTimeout(200); return still; }).toBe(true);
  const id = await page.evaluate(() => document.querySelector("main.content .speed-bump-part + section")!.id);
  await page.goto(PAGE + "#" + id);
  await expect.poll(() => page.evaluate((i) => Math.abs(document.getElementById(i)!.getBoundingClientRect().top), id)).toBeLessThan(120);
});

test("the problem bank and the assignments get no speed bumps", async ({ page }) => {
  // user, 2026-12-30: "Problem bank and assignments do NOT need speed bumps"
  for (const url of ["/notebooks/part_0_problem_bank.html", "/notebooks/part_0_worksheet_assignments.html"]) {
    await page.goto(url);
    await page.waitForLoadState("load");
    expect(await page.locator("main.content .speed-bump").count(), url).toBe(0);
  }
});

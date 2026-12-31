// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
// The table of contents on the left (scratch (228)) and site-progress.html (scratch (229)):
// every sub-part is visible without a click, problem and coin counts, and how much of the
// Part being read is left.
import { expect, test } from "@playwright/test";

const BOOK = "/notebooks/00_vectors_and_inner_product.html";
const BANK = "/notebooks/part_0_problem_bank.html";

test("every sub-part is visible and clickable in the table of contents, without a click", async ({ page }) => {
  await page.goto(BOOK);
  const toc = page.locator("#TOC");
  await expect(toc).toBeVisible();
  // the ### entries are the links one list down; every one is shown, not only the open Part's
  const subParts = toc.locator("ul ul a.nav-link");
  const n = await subParts.count();
  expect(n).toBeGreaterThan(5);
  for (let i = 0; i < n; i++) {
    expect(await subParts.nth(i).evaluate((a) => a.getBoundingClientRect().height > 0 && getComputedStyle(a).visibility !== "hidden"), `sub-part ${i}`).toBe(true);
  }
  // the last sub-part of the page, far below the window, is visible and takes the reader there
  const last = subParts.last();
  await last.scrollIntoViewIfNeeded();
  await expect(last).toBeVisible();
  const href = (await last.getAttribute("data-scroll-target")) ?? "";
  await last.click();
  await expect(page.locator(`[id="${href.slice(1)}"]`)).toBeInViewport();
});

test("the table of contents scrolls by itself when it is taller than the window", async ({ page }) => {
  await page.goto(BANK);
  const box = await page.evaluate(() => {
    const toc = document.getElementById("TOC")!;
    let el: HTMLElement | null = toc;
    while (el && !/(auto|scroll)/.test(getComputedStyle(el).overflowY)) el = el.parentElement;
    return el ? { height: el.getBoundingClientRect().height, scroll: el.scrollHeight, window: window.innerHeight } : null;
  });
  expect(box).not.toBeNull();
  expect(box!.height).toBeLessThanOrEqual(box!.window);
  expect(box!.scroll).toBeGreaterThan(box!.height);   // the bank's long list needs its own scroll bar
});

test("a problem bank section and Part show how many problems they hold, in the heading and the table of contents", async ({ page }) => {
  await page.goto(BANK);
  const counts = await page.evaluate(() => {
    const out: { id: string; want: number; heading: string; toc: string }[] = [];
    for (const s of document.querySelectorAll<HTMLElement>("main section.level2, main section.level3")) {
      const want = [...s.querySelectorAll("h4")].filter((h) => /^P \d+\.\d+\.\d+\.\d+/.test(h.textContent!.trim())).length;
      if (!want) continue;
      const heading = s.querySelector(":scope > h2, :scope > h3")!.textContent!;
      const link = document.querySelector(`#TOC a[data-scroll-target="#${CSS.escape(s.id)}"]`);
      out.push({ id: s.id, want, heading, toc: link ? link.textContent! : "" });
    }
    return out;
  });
  expect(counts.length).toBeGreaterThan(5);
  for (const c of counts) {
    const words = `(${c.want} ${c.want === 1 ? "problem" : "problems"})`;
    expect(c.heading, c.id).toContain(words);
    expect(c.toc, c.id).toContain(words);
  }
});

test("a Mastery Coins heading in a book page shows how many coins it holds", async ({ page }) => {
  await page.goto(BOOK);
  const coins = page.locator("main h3.coins").first();
  await expect(coins).toBeVisible();
  const want = await coins.evaluate((h) => {
    const section = h.closest("section")!;
    return [...section.querySelectorAll("h4")].filter((x) => /^M \d+\.\d+\.\d+/.test(x.textContent!.trim())).length;
  });
  expect(want).toBeGreaterThan(1);
  await expect(coins).toContainText(`(${want} coins)`);
  const id = await coins.evaluate((h) => h.closest("section")!.id);
  await expect(page.locator(`#TOC a[data-scroll-target="#${id}"]`)).toContainText(`(${want} coins)`);
});

test("the Part being read shows how much of it is below, named, and it changes as the reader scrolls", async ({ page }) => {
  await page.goto(BOOK);
  const first = page.locator("main section.level2").first();
  await first.evaluate((s) => window.scrollTo(0, s.getBoundingClientRect().top + window.scrollY));
  const progress = page.locator("#TOC .toc-left-progress");
  await expect(progress).toHaveCount(1);
  await expect(progress).toHaveText(/^\d{1,3}% of Part 0\.0 below$/);
  const before = await progress.textContent();
  await page.evaluate(() => window.scrollBy(0, window.innerHeight * 2));
  await expect(progress).not.toHaveText(before ?? "");
});

// The bar's place on the screen, whether it is in the table of contents' list, and the list's
// scrollTop.
async function barOf(page: import("@playwright/test").Page) {
  return page.evaluate(() => {
    const bar = document.querySelector<HTMLElement>("#TOC .toc-left-progress")!;
    let sc: HTMLElement | null = document.getElementById("TOC");
    while (sc && !(/(auto|scroll)/.test(getComputedStyle(sc).overflowY) && sc.scrollHeight > sc.clientHeight)) sc = sc.parentElement;
    const r = bar.getBoundingClientRect();
    const box = sc!.getBoundingClientRect();
    return {
      top: r.top, left: r.left,
      inList: !!bar.closest("#TOC ul"),
      text: bar.textContent,
      visible: getComputedStyle(bar).visibility !== "hidden" && r.height > 0,
      inView: r.top >= Math.max(0, box.top) - 1 && r.bottom <= Math.min(box.bottom, window.innerHeight) + 1,
      scrollTop: sc!.scrollTop,
    };
  });
}
const topOf = (page: import("@playwright/test").Page, id: string) =>
  page.evaluate((id) => document.getElementById(id)!.getBoundingClientRect().top + window.scrollY - 4, id);
async function go(page: import("@playwright/test").Page, y: number) {
  await page.evaluate((y) => window.scrollTo(0, y), y);
  await page.waitForTimeout(200);
}

test("deep in Part 0.0, the bar sits at the top of the table of contents, outside its list, and stays put while the list scrolls", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });   // no glide: each step lands at once
  await page.goto(BOOK);
  const subs = await page.locator("main section.level2").first().evaluate((s) =>
    [...s.querySelectorAll(":scope > section.level3")].map((x) => x.id));
  expect(subs.length).toBeGreaterThan(5);
  await go(page, (await topOf(page, subs[subs.length - 3])) + 1);
  const at = await barOf(page);
  expect(at.inList).toBe(false);
  expect(at.visible).toBe(true);
  expect(at.inView).toBe(true);
  expect(at.scrollTop).toBeGreaterThan(50);              // the list has scrolled down ...
  expect(at.text).toMatch(/^\d{1,3}% of Part 0\.0 below$/);
  await go(page, (await topOf(page, subs[subs.length - 2])) + 1);
  const next = await barOf(page);
  expect(next.scrollTop).toBeGreaterThan(at.scrollTop + 1);   // ... and scrolls on,
  expect(Math.abs(next.top - at.top)).toBeLessThanOrEqual(1); // while the bar stays put
  expect(Math.abs(next.left - at.left)).toBeLessThanOrEqual(1);
  expect(next.inView).toBe(true);
});

test("the bar names the next Part once the reader reaches it", async ({ page }) => {
  await page.goto(BOOK);
  const ids = await page.locator("main section.level2").evaluateAll((ss) => ss.slice(0, 2).map((s) => s.id));
  const progress = page.locator("#TOC .toc-left-progress");
  await go(page, (await topOf(page, ids[0])) + 1);
  await expect(progress).toHaveText(/% of Part 0\.0 below$/);
  await go(page, (await topOf(page, ids[1])) + 1);
  await expect(progress).toHaveText(/% of Part 0\.1 below$/);
  // above the first Part, under the title, there is nothing to measure: the bar is hidden
  await go(page, 0);
  await expect(progress).toBeHidden();
});

test("on a long page, deep in a late Part of the problem bank, the bar names it and stays in view", async ({ page }) => {
  await page.goto(BANK);
  // the last section of the page that sits in a Part, and that Part's name
  const { deep, label } = await page.evaluate(() => {
    const all = [...document.querySelectorAll<HTMLElement>("main section.level2 > section.level3")]
      .filter((s) => /^Part \d+\.\d+/.test(s.parentElement!.querySelector("h2")!.textContent!.trim()));
    const s = all[all.length - 1];
    return { deep: s.id, label: /^Part \d+\.\d+/.exec(s.parentElement!.querySelector("h2")!.textContent!.trim())![0] };
  });
  await go(page, (await topOf(page, deep)) + 1);
  const progress = page.locator("#TOC .toc-left-progress");
  await expect(progress).toHaveText(new RegExp(`^\\d{1,3}% of ${label.replace(".", "\\.")} below$`));
  const at = await barOf(page);
  expect(at.inList).toBe(false);
  expect(at.inView).toBe(true);
});

// Where an entry sits in the table of contents' own window, as a fraction of its height,
// and the entry's height in the same units.
async function placeOf(page: import("@playwright/test").Page, id: string) {
  return page.evaluate((id) => {
    const link = document.querySelector(`#TOC a[data-scroll-target="#${CSS.escape(id)}"]`)!;
    let sc: HTMLElement | null = document.getElementById("TOC");
    while (sc && !(/(auto|scroll)/.test(getComputedStyle(sc).overflowY) && sc.scrollHeight > sc.clientHeight)) sc = sc.parentElement;
    const box = sc!.getBoundingClientRect();
    const r = link.getBoundingClientRect();
    return { at: (r.top - box.top) / sc!.clientHeight, entry: r.height / sc!.clientHeight, scrollTop: sc!.scrollTop };
  }, id);
}

// The highlight bands in the table of contents: each one's top, bottom and opacity, and the
// entries' top and bottom, in the page's pixels.
async function bandsAnd(page: import("@playwright/test").Page, ids: string[]) {
  return page.evaluate((ids) => {
    const bands = [...document.querySelectorAll<HTMLElement>(".toc-cursor")].map((b) => {
      const r = b.getBoundingClientRect();
      return { top: r.top, bottom: r.bottom, opacity: Number(getComputedStyle(b).opacity) };
    });
    const links = ids.map((id) => document.querySelector(`#TOC a[data-scroll-target="#${CSS.escape(id)}"]`)!.getBoundingClientRect());
    return { bands, links: links.map((r) => ({ top: r.top, bottom: r.bottom })) };
  }, ids);
}
// The band over an entry, or undefined.
function over(bands: { top: number; bottom: number; opacity: number }[], link: { top: number; bottom: number }) {
  return bands.find((b) => b.top <= link.top + 1 && b.bottom >= link.bottom - 1 && b.bottom - b.top < link.bottom - link.top + 12);
}

test("loaded with #section, the table of contents puts that entry a quarter of the way down", async ({ page }) => {
  await page.goto(BANK);
  const id = await page.locator("main section.level2").nth(3).evaluate((s) => s.id);
  await page.goto(`${BANK}#${id}`);
  await page.waitForLoadState("load");
  const progress = page.locator("#TOC .toc-left-progress");
  await expect(progress).toHaveText(/^\d{1,3}% of Part \d+\.\d+ below$/);
  await expect(progress).toBeInViewport();
  await expect.poll(async () => {
    const p = await placeOf(page, id);
    return Math.abs(p.at - 0.25) <= p.entry + 0.01;
  }, { timeout: 8000 }).toBe(true);
  // the highlight lies over that entry, nearly opaque (the reader is at its start)
  await expect.poll(async () => {
    const c = await bandsAnd(page, [id]);
    const b = over(c.bands, c.links[0]);
    return !!b && b.opacity > 0.5;
  }, { timeout: 4000 }).toBe(true);
});

test("the table of contents slides up as the reader goes through a section, and the next entry arrives at the place", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });   // no glide: each step lands at once
  await page.goto(BANK);
  const ids = await page.evaluate(() => {
    const out: string[] = [];
    for (const a of document.querySelectorAll("#TOC a[data-scroll-target]")) {
      const s = document.getElementById(a.getAttribute("data-scroll-target")!.slice(1));
      if (s && s.closest("main")) out.push(s.id);
    }
    return out;
  });
  const [a, b] = [ids[15], ids[16]];
  // where each section's heading reaches the top of the window (site-progress.html's line, 4 px)
  const tops = await page.evaluate(([a, b]) => [a, b].map((id) => document.getElementById(id)!.getBoundingClientRect().top + window.scrollY - 4), [a, b]);
  const go = async (y: number) => {
    await page.evaluate((y) => window.scrollTo(0, y), y);
    await page.waitForTimeout(150);
  };
  await go(tops[0] + 1);
  const start = await placeOf(page, a);
  expect(Math.abs(start.at - 0.25)).toBeLessThanOrEqual(start.entry + 0.01);
  await go((tops[0] + tops[1]) / 2);
  const mid = await placeOf(page, a);
  expect(mid.scrollTop).toBeGreaterThan(start.scrollTop + 1);           // it moved ...
  expect(mid.at).toBeLessThan(start.at);
  expect(mid.at).toBeGreaterThan(start.at - (await placeOf(page, b)).entry * 3);   // ... partway
  // halfway, both entries are lit about halfway: one fading out, the next fading in
  const c = await bandsAnd(page, [a, b]);
  expect(c.bands.length).toBeLessThanOrEqual(2);
  const out = over(c.bands, c.links[0]);
  const into = over(c.bands, c.links[1]);
  expect(out && into).toBeTruthy();
  expect(Math.abs(out!.opacity - 0.5)).toBeLessThan(0.2);
  expect(Math.abs(into!.opacity - 0.5)).toBeLessThan(0.2);
  await go(tops[1] + 1);
  const next = await placeOf(page, b);
  expect(Math.abs(next.at - 0.25)).toBeLessThanOrEqual(next.entry + 0.01);
  const arrived = await bandsAnd(page, [b]);
  expect(over(arrived.bands, arrived.links[0])!.opacity).toBeGreaterThan(0.9);
});

test("where the reader leaves the current entry in the table of contents becomes the place the next one arrives at", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(BANK);
  const ids = await page.evaluate(() => {
    const out: string[] = [];
    for (const a of document.querySelectorAll("#TOC a[data-scroll-target]")) {
      const s = document.getElementById(a.getAttribute("data-scroll-target")!.slice(1));
      if (s && s.closest("main")) out.push(s.id);
    }
    return out;
  });
  const lineTop = (id: string) => page.evaluate((id) => document.getElementById(id)!.getBoundingClientRect().top + window.scrollY - 4, id);
  const go = async (y: number) => {
    await page.evaluate((y) => window.scrollTo(0, y), y);
    await page.waitForTimeout(150);
  };
  const wheelToc = async (dy: number) => {
    const r = await page.locator("#quarto-sidebar").boundingBox();
    await page.mouse.move(r!.x + r!.width / 2, Math.max(r!.y, 0) + 300);
    await page.mouse.wheel(0, dy);
    await page.waitForTimeout(700);
  };
  // the entry still in view: its spot becomes the place
  await go((await lineTop(ids[15])) + 1);
  await wheelToc(80);
  const left = await placeOf(page, ids[15]);
  expect(left.at).toBeGreaterThan(0);
  expect(Math.abs(left.at - 0.25)).toBeGreaterThan(left.entry);       // the wheel really moved it
  await go((await lineTop(ids[16])) + 1);
  const next = await placeOf(page, ids[16]);
  expect(Math.abs(next.at - left.at)).toBeLessThanOrEqual(next.entry + 0.01);
  // scrolled out of view: back to a quarter down
  await wheelToc(-3000);
  await go((await lineTop(ids[17])) + 1);
  const back = await placeOf(page, ids[17]);
  expect(Math.abs(back.at - 0.25)).toBeLessThanOrEqual(back.entry + 0.01);
});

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

test("the Part being read shows how much is left, and it changes as the reader scrolls", async ({ page }) => {
  await page.goto(BOOK);
  const first = page.locator("main section.level2").first();
  await first.evaluate((s) => window.scrollTo(0, s.getBoundingClientRect().top + window.scrollY));
  const progress = page.locator("#TOC .toc-left-progress");
  await expect(progress).toHaveCount(1);
  await expect(progress).toContainText(/left|in view|almost done/);
  const before = await progress.textContent();
  await page.evaluate(() => window.scrollBy(0, window.innerHeight * 2));
  await expect(progress).not.toHaveText(before ?? "");
});

test("on a long page, the table of contents follows the reader to a late Part and shows its bar", async ({ page }) => {
  await page.goto(BANK);
  const last = page.locator("main section.level2").last();
  await last.evaluate((s) => window.scrollTo(0, s.getBoundingClientRect().top + window.scrollY + 10));
  const progress = page.locator("#TOC .toc-left-progress");
  await expect(progress).toHaveCount(1);
  await expect(progress).toBeInViewport();
  const id = await last.evaluate((s) => s.id);
  // the bar sits right under the entry of the Part being read
  expect(await progress.evaluate((b) => b.previousElementSibling!.getAttribute("data-scroll-target"))).toBe(`#${id}`);
});

// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
import { execFileSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { expect, test } from "@playwright/test";

const site = resolve(import.meta.dirname, "../../_site");

function htmlFiles(dir: string): string[] {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? htmlFiles(join(dir, e.name)) : e.name.endsWith(".html") ? [join(dir, e.name)] : [],
  );
}

test("no teacher guide is published with the student site", () => {
  const files = htmlFiles(site).map((f) => f.slice(site.length));
  expect(files.some((f) => /teacher/i.test(f))).toBe(false);
  expect(existsSync(join(site, "notebooks/00_teacher_guide.pdf"))).toBe(false);
  expect(existsSync(join(site, "notebooks/02_teacher_guide.pdf"))).toBe(false);
  expect(existsSync(join(site, "notebooks/01_teacher_guide.pdf"))).toBe(false);
  expect(existsSync(join(site, "notebooks/03_teacher_guide.pdf"))).toBe(false);
  expect(existsSync(join(site, "notebooks/04_teacher_guide.pdf"))).toBe(false);
  expect(existsSync(join(site, "notebooks/05_teacher_guide.pdf"))).toBe(false);
  expect(existsSync(join(site, "notebooks/part_0_problem_bank_teacher_key.pdf"))).toBe(false);
});

test("the problem bank is on the student site, linked from the front page, and its keys only on the teacher site", async ({ page }) => {
  const files = htmlFiles(site).map((f) => f.slice(site.length));
  expect(files).toContain("/notebooks/part_0_problem_bank.html");
  await page.goto("/index.html");
  // the front page's table links it (the sidebar does too)
  await expect(page.locator('main a[href$="notebooks/part_0_problem_bank.html"]')).toHaveCount(1);
  await page.goto("/notebooks/part_0_problem_bank.html");
  // its one link goes back to the book's page, top and bottom
  await expect(page.locator('a[href$="/notebooks/00_vectors_and_inner_product.html"][target="_blank"]')).toHaveCount(2);
  const teacher = resolve(import.meta.dirname, "../../_site-teacher");
  const teacherFiles = htmlFiles(teacher).map((f) => f.slice(teacher.length));
  expect(teacherFiles).toContain("/notebooks/part_0_problem_bank_teacher_key.html");
  expect(teacherFiles).not.toContain("/notebooks/part_0_problem_bank.html");
  const key = readFileSync(join(teacher, "notebooks/part_0_problem_bank_teacher_key.html"), "utf-8");
  expect(key).toMatch(/All \d+ checks passed\./);
});

test("the worksheet assignments are on the student site, linked from the front page, and their key only on the teacher site", async ({ page }) => {
  test.setTimeout(90_000);   // reads every page of the site; 30 s timed out under load (2026-12-08)
  const files = htmlFiles(site).map((f) => f.slice(site.length));
  expect(files).toContain("/notebooks/part_0_worksheet_assignments.html");
  expect(existsSync(join(site, "notebooks/part_0_worksheet_assignments_teacher_key.pdf"))).toBe(false);
  for (const file of htmlFiles(site)) {
    expect(readFileSync(file, "utf-8"), file).not.toContain("Answer key: Admath worksheet assignments");
  }
  await page.goto("/index.html");
  await expect(page.locator('main a[href$="notebooks/part_0_worksheet_assignments.html"]')).toHaveCount(1);
  await page.goto("/notebooks/part_0_worksheet_assignments.html");
  // its one link goes back to the book's page, top and bottom
  await expect(page.locator('a[href$="/notebooks/00_vectors_and_inner_product.html"][target="_blank"]')).toHaveCount(2);
  await expect(page.locator("h2", { hasText: "Assignment 0.4.2: The sign rule" })).toHaveCount(1);
  const teacher = resolve(import.meta.dirname, "../../_site-teacher");
  const teacherFiles = htmlFiles(teacher).map((f) => f.slice(teacher.length));
  expect(teacherFiles).toContain("/notebooks/part_0_worksheet_assignments_teacher_key.html");
  expect(teacherFiles).not.toContain("/notebooks/part_0_worksheet_assignments.html");
  const key = readFileSync(join(teacher, "notebooks/part_0_worksheet_assignments_teacher_key.html"), "utf-8");
  expect(key).toMatch(/All \d+ checks passed\./);
});

test("every page's sidebar starts with a link home, on both sites, and still lists the pages", () => {
  const sites: [string, string][] = [
    [site, "index.html"],
    [resolve(import.meta.dirname, "../../_site-teacher"), "teacher.html"],
  ];
  for (const [dir, home] of sites) {
    for (const file of htmlFiles(dir)) {
      const html = readFileSync(file, "utf-8");
      const sidebar = html.match(/id="quarto-sidebar"[\s\S]*?<\/nav>/);
      if (!sidebar) continue; // pages without a sidebar (the standalone explorer)
      const links = [...sidebar[0].matchAll(/<a href="([^"]+)"[^>]*class="sidebar-item-text/g)].map((m) => m[1]);
      expect(links[0], file).toMatch(new RegExp(`(^|/)${home.replace(".", "\\.")}$`));
      expect(links.length, file).toBeGreaterThan(2);
      expect(sidebar[0], file).not.toMatch(/menu-text">auto</);
    }
  }
});

test("every page of both sites shows the course version that tools/version.py computes, and the PDFs' footer code carries it", () => {
  const root = resolve(import.meta.dirname, "../..");
  const number = execFileSync(join(root, ".venv/bin/python"), [join(root, "tools/version.py")], { encoding: "utf-8" }).trim();
  expect(number).toMatch(/^v\d+\.\d+(\.\d+|\+unknown)$/);
  for (const dir of [site, resolve(root, "_site-teacher")]) {
    const pages = htmlFiles(dir).filter((f) => readFileSync(f, "utf-8").includes('id="quarto-sidebar"'));
    expect(pages.length, dir).toBeGreaterThan(0);
    for (const file of pages) {
      const footer = readFileSync(file, "utf-8").match(/<footer class="footer">[\s\S]*?<\/footer>/);
      expect(footer, file).not.toBeNull();
      expect(footer![0], file).toContain(`>${number}<`);
    }
  }
});

test("nothing from docs/, inputs/, notebook-i18n/ or notebook-live-preview/ (plans, design notes, todo lists, notes) is published on either site", () => {
  for (const dir of [site, resolve(import.meta.dirname, "../../_site-teacher")]) {
    expect(existsSync(join(dir, "docs"))).toBe(false);
    expect(existsSync(join(dir, "inputs"))).toBe(false);
    expect(existsSync(join(dir, "notebook-i18n"))).toBe(false);
    expect(existsSync(join(dir, "notebook-live-preview"))).toBe(false);
    const leaked = htmlFiles(dir).filter((f) => /todo|COURSE_DESIGN|PLAN/i.test(f.slice(dir.length)));
    expect(leaked).toEqual([]);
  }
});

test("the explorer mounts where explore_angles is called", async ({ page }) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("/angle-explorer.html");
  const ex = page.locator(".vecdraw-angle-explorer");
  await expect(ex.locator("#read .eq")).toContainText("⟨a, b⟩ = (4)(3) + (0)(3) = 12");
  await expect(ex.locator("#vt tbody tr")).toHaveCount(5);
  expect(errors).toEqual([]);
});

test("math is typeset with KaTeX and none of it fails", async ({ page }) => {
  await page.goto("/notebooks/00_vectors_and_inner_product.html");
  await expect(page.locator(".katex").first()).toBeVisible();
  expect(await page.locator(".katex").count()).toBeGreaterThan(100);
  expect(await page.locator(".katex-error").count()).toBe(0);
  // Module 5 writes matrices as grids (bmatrix)
  await page.goto("/notebooks/05_matrix_arithmetic.html");
  expect(await page.locator(".katex").count()).toBeGreaterThan(100);
  expect(await page.locator(".katex-error").count()).toBe(0);
});

test("every notebook page links its PDF", async ({ page }) => {
  for (const name of ["00_vectors_and_inner_product", "04_basis_and_dimension", "05_matrix_arithmetic"]) {
    await page.goto(`/notebooks/${name}.html`);
    const pdf = page.locator(`a[href$="${name}.pdf"]`).first();
    await expect(pdf).toHaveCount(1);
    expect((await page.request.get(`/notebooks/${name}.pdf`)).status()).toBe(200);
  }
});

test("at 1440px no printed output scrolls sideways, and prose keeps a reading width", async ({ page }) => {
  // scratch (211): a wide column for code and output, prose at most 50rem
  await page.setViewportSize({ width: 1440, height: 1000 });
  for (const name of ["00_vectors_and_inner_product", "05_matrix_arithmetic", "part_0_problem_bank"]) {
    await page.goto(`/notebooks/${name}.html`);
    const r = await page.evaluate(() => {
      const outputs = [...document.querySelectorAll(".cell-output pre")];
      const prose = [...document.querySelectorAll("main.content p")].filter((p) => !p.closest(".cell-output"));
      const code = document.querySelector("div.sourceCode");
      return {
        outputs: outputs.length,
        overflowing: outputs.filter((e) => e.scrollWidth > e.clientWidth + 1).length,
        widestProse: Math.max(...prose.map((p) => p.getBoundingClientRect().width)),
        codeWidth: code ? code.getBoundingClientRect().width : 0,
        rem: parseFloat(getComputedStyle(document.documentElement).fontSize),
      };
    });
    expect(r.outputs, name).toBeGreaterThan(0);
    expect(r.overflowing, name).toBe(0);
    expect(r.widestProse, name).toBeLessThanOrEqual(50 * r.rem + 1);   // 50rem
    expect(r.codeWidth, name).toBeGreaterThan(1000);           // the wide column
  }
});

test("each section starts with a big section sign, Mastery Coins with a gold coin, and a fast scroll is held at a section and then goes on", async ({ page }) => {
  // scratch (224), (225): site only
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto("/notebooks/00_vectors_and_inner_product.html");
  const marks = await page.evaluate(() => {
    const h2 = document.querySelector("main.content h2.anchored");
    const coins = document.querySelector("main.content h3.coins");
    return {
      sign: h2 ? getComputedStyle(h2, "::before").content : "",
      size: h2 ? parseFloat(getComputedStyle(h2, "::before").fontSize) : 0,
      body: parseFloat(getComputedStyle(document.body).fontSize),
      coin: coins ? getComputedStyle(coins, "::before").backgroundImage : "",
    };
  });
  expect(marks.sign).toBe('"\u00a7"');
  expect(marks.size).toBeGreaterThanOrEqual(2 * marks.body);
  expect(marks.coin).toContain("data:image/svg+xml");
  // a fast wheel over the text column stops at a section, holds a few notches, then goes on
  await page.mouse.move(700, 500);
  const ys: number[] = [];
  for (let i = 0; i < 16; i++) {
    await page.mouse.wheel(0, 400);
    await page.waitForTimeout(40);
    ys.push(await page.evaluate(() => Math.round(window.scrollY)));
  }
  const held = ys.some((y, i) => i >= 2 && y === ys[i - 1] && y === ys[i - 2]);
  expect(held, ys.join(" ")).toBe(true);
  expect(ys[ys.length - 1], ys.join(" ")).toBeGreaterThan(ys[3] + 1000);
});

test("<< and >> link the neighboring pages in a new tab, top and bottom", async ({ page }) => {
  await page.goto("/notebooks/02_span_everywhere_the_rover_can_reach.html");
  for (const name of ["01_rover_moves_linear_combinations", "03_getting_back_home_dependence"]) {
    // Quarto's script makes hrefs absolute, so match the end; target picks our strip
    const links = page.locator(`a[href$="/notebooks/${name}.html"][target="_blank"][rel="noopener"]`);
    await expect(links).toHaveCount(2);
  }
  expect(await page.locator('a[href*="colab.research.google.com"][target="_blank"]').count()).toBe(0);
  expect((await page.request.get("/notebooks/03_getting_back_home_dependence.html")).status()).toBe(200);
  await expect(page.getByText("This whole notebook, text, code and pictures, is licensed")).toBeVisible();
});

test("every module, bank and assignments page has a skip-the-setup link whose target is on the page", async ({ page }) => {
  const pages = [
    "00_vectors_and_inner_product", "01_rover_moves_linear_combinations", "02_span_everywhere_the_rover_can_reach",
    "03_getting_back_home_dependence", "04_basis_and_dimension", "05_matrix_arithmetic",
    "part_0_problem_bank", "part_0_worksheet_assignments",
  ];
  for (const name of pages) {
    await page.goto(`/notebooks/${name}.html`);
    const skip = page.locator('a[href$="#start"]');
    await expect(skip, name).toHaveCount(1);
    await expect(skip, name).toContainText("Skip the setup: jump to");
    expect(await page.locator("#start").count(), name).toBe(1);
    // the anchor sits below the setup paragraph and above the first section after it
    const order = await page.evaluate(() => {
      const setup = [...document.querySelectorAll("p")].find((p) => p.textContent?.startsWith("Setup."));
      const start = document.getElementById("start");
      return setup && start ? setup.compareDocumentPosition(start) & Node.DOCUMENT_POSITION_FOLLOWING : 0;
    });
    expect(order, name).toBeTruthy();
  }
});

test("a hover hint becomes a footnote that pops up on hover", async ({ page }) => {
  await page.goto("/notebooks/00_vectors_and_inner_product.html");
  const ref = page.locator("a.footnote-ref").first();
  await expect(ref).toBeVisible();
  await expect(page.locator("#footnotes, section.footnotes")).toContainText("pepperoni, mushroom, olive");
  await ref.hover();
  await expect(page.locator(".tippy-box")).toContainText("Check the table above");
  expect(await page.locator("span[title]").count()).toBe(0);
});

test("lesson pages show their figures, not a matplotlib warning", async ({ page }) => {
  for (const name of ["00_vectors_and_inner_product", "02_span_everywhere_the_rover_can_reach", "05_matrix_arithmetic"]) {
    await page.goto(`/notebooks/${name}.html`);
    expect(await page.locator(".cell-output-display img").count()).toBeGreaterThan(0);
    await expect(page.locator("body")).not.toContainText("non-interactive");
  }
});

test("the teacher site holds the guides, with the answer key checked", () => {
  const teacher = resolve(import.meta.dirname, "../../_site-teacher");
  const files = htmlFiles(teacher).map((f) => f.slice(teacher.length));
  expect(files.some((f) => /00_vectors_and_inner_product|01_rover_moves_linear_combinations|02_span_everywhere|03_getting_back_home_dependence|04_basis_and_dimension|05_matrix_arithmetic/.test(f))).toBe(false);
  for (const name of ["00_teacher_guide", "01_teacher_guide", "02_teacher_guide", "03_teacher_guide", "04_teacher_guide", "05_teacher_guide"]) {
    expect(files).toContain(`/notebooks/${name}.html`);
    const guide = readFileSync(join(teacher, `notebooks/${name}.html`), "utf-8");
    expect(guide).toMatch(/All \d+ checks passed\./);
  }
});

test("plot_tool's pictures turn with the mouse, and plotly.js is on each page once", async ({ page }) => {
  test.setTimeout(90_000);   // three pages of about 5 MB each (Modules 0, 1, 3); 30 s was not enough (2026-11-25)
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  for (const [name, count] of [
    ["00_vectors_and_inner_product", 2],
    ["01_rover_moves_linear_combinations", 3],
    ["03_getting_back_home_dependence", 2],
  ] as const) {
    await page.goto(`/notebooks/${name}.html`);
    const figures = page.locator(".plot-tool-figure");
    await expect(figures).toHaveCount(count);
    // every picture stays in its lesson, below the title (Quarto once moved the first one above it)
    const aboveTitle = await figures.evaluateAll((els) => {
      const title = document.querySelector("h1")!;
      return els.filter((el) => title.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_PRECEDING).length;
    });
    expect(aboveTitle).toBe(0);
    // plotly.js is on the page once (its own output, which Quarto moves up); every picture reuses it
    const programs = await page
      .locator("script")
      .evaluateAll((scripts) => scripts.filter((s) => (s.textContent ?? "").includes("* plotly.js v")).length);
    expect(programs).toBe(1);
    for (let i = 0; i < count; i++) {
      await expect(figures.nth(i).locator(".main-svg").first()).toBeAttached();
    }
  }
  // Module 1, Part 1.5: drag the robot's left 3D memory; plotly records the new camera
  await page.goto("/notebooks/01_rover_moves_linear_combinations.html");
  const robot = page.locator(".plot-tool-figure").first();
  await robot.evaluate((el) => el.scrollIntoView({ block: "end" }));   // the 3D pictures are at the bottom
  await expect(robot.locator("canvas").first()).toBeVisible();
  const box = (await robot.boundingBox())!;
  const x = box.x + box.width * 0.25;
  const y = box.y + box.height * 0.75;
  await page.mouse.move(x, y);
  await page.mouse.down();
  await page.mouse.move(x + 80, y + 10, { steps: 8 });
  await page.mouse.up();
  const eye = await robot.evaluate((el) => (el as unknown as { layout: { scene: { camera?: { eye: object } } } }).layout.scene.camera?.eye);
  expect(eye).toBeTruthy();
  expect(eye).not.toEqual({ x: 1.55, y: -2.15, z: 0.85 });
  expect(errors).toEqual([]);
});

test("Part 0.1's right-hand hand model renders below the title, turns, and asks no CDN for three.js", async ({ page }) => {
  const requests: string[] = [];
  const errors: string[] = [];
  page.on("request", (r) => requests.push(r.url()));
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("/notebooks/00_vectors_and_inner_product.html");
  const frames = page.locator("iframe.plot-tool-hand");
  await expect(frames).toHaveCount(1);
  // the model stays in its lesson, below the title (Quarto moves outputs that look like libraries up)
  const aboveTitle = await frames.evaluateAll((els) => {
    const title = document.querySelector("h1")!;
    return els.filter((el) => title.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_PRECEDING).length;
  });
  expect(aboveTitle).toBe(0);
  // Quarto left the inlined three.js and the model's program whole inside the srcdoc
  const srcdoc = (await frames.first().getAttribute("srcdoc"))!;
  expect(srcdoc).toContain("SPDX-License-Identifier: MIT");
  expect(srcdoc).toContain("createRightHandModel(document.getElementById('app')");
  expect(srcdoc).not.toMatch(/cdnjs|<script[^>]*\ssrc=/);
  // a canvas is drawn inside the iframe, and the buttons change the picture
  await frames.first().evaluate((el) => el.scrollIntoView({ block: "center" }));
  const model = page.frameLocator("iframe.plot-tool-hand").first();
  await expect(model.locator("canvas")).toBeVisible();
  await expect(model.locator(".rhr-sys")).toHaveText("Right-handed axes");
  await model.locator('button[data-v="left"]').click();
  await expect(model.locator(".rhr-sys")).toHaveText("Left-handed axes");
  await expect(model.locator(".rhr-cap")).toContainText("Left hand");
  // no request went to a CDN for it, (the site's own KaTeX fonts come from jsDelivr, which is not ours to judge here)
  const outside = requests.filter((u) => /^https?:/.test(u) && !u.startsWith("http://127.0.0.1") && !u.startsWith("http://localhost"));
  expect(outside.filter((u) => /three|cdnjs|unpkg/i.test(u))).toEqual([]);
  expect(errors).toEqual([]);
});

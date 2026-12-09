// Copyright © 2026-present CAehi.us
// SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
/**
 * "Copy as NumPy": turn the explorer's vectors into Python a kid can paste
 * into a notebook cell. Pure, so it is unit-tested. Uses ASCII only: the
 * display minus sign (−) would be a syntax error in Python.
 */
import type { NamedVec } from "./state";

const PYTHON_KEYWORDS = new Set(
  (
    "False None True and as assert async await break class continue def del elif else except " +
    "finally for from global if import in is lambda nonlocal not or pass raise return try while with yield"
  ).split(" "),
);

/** Names that would also shadow the library the notebook just imported. */
const RESERVED = new Set(["np", "plt"]);

export function isPythonName(name: string): boolean {
  return /^[A-Za-z_][A-Za-z0-9_]*$/.test(name) && !PYTHON_KEYWORDS.has(name) && !RESERVED.has(name);
}

/** A number as Python source: at most 2 decimals, no trailing zeros, never "-0". */
export function pyNumber(v: number): string {
  let r = Math.round(v * 100) / 100;
  if (Object.is(r, -0)) r = 0;
  return String(r);
}

/**
 * One flat array per vector, each on its own line: `a = np.array([4, 0])`.
 * A vector whose name cannot be a Python variable gets a plain name, `v1`, `v2`,
 * ..., and a comment with its own name (newlines turned into spaces, so the
 * comment stays on its line).
 */
export function toNumpy(vecs: readonly NamedVec[]): string {
  const used = new Set(vecs.filter((v) => isPythonName(v.n)).map((v) => v.n));
  let next = 1;
  return vecs
    .map((v) => {
      const array = `np.array([${pyNumber(v.x)}, ${pyNumber(v.y)}])`;
      if (isPythonName(v.n)) return `${v.n} = ${array}`;
      while (used.has(`v${next}`)) next++;
      const name = `v${next}`;
      used.add(name);
      return `${name} = ${array}    # the vector named: ${v.n.replace(/[\r\n]/g, " ")}`;
    })
    .join("\n");
}

# Teardowns: the series playbook

A teardown is an independent, interactive product-plus-engineering critique of a real
company's app or website. It takes one small-looking symptom, shows that it is actually a
whole class of failure, walks the edge cases, and proposes a layered fix. Each one ships as a
self-contained page under `blogs/`, linked from the `#writing` section of `index.html`.

## Published entries

| # | Slug | Company | Symptom | Fix name |
|---|------|---------|---------|----------|
| 01 | `blogs/shelf-truth.html` | Blinkit | Item silently arrives short (out of stock) | Shelf Truth |
| 02 | `blogs/open-truth.html` | Zerodha Kite | `OPEN PENDING` order you cannot see at the open | Open Truth |

## How to pick a subject

All of these must be true:

- **Indian company** with a real app or website.
- **The bug is still not fixed** today. Evidence: current user complaints, recurring outages, or
  the company's own open status bulletins.
- **Deceptive difficulty.** It looks like a one-line fix but is actually a distributed-systems,
  concurrency, or edge-case problem. The gap between "looks trivial" and "is actually deep" is the
  whole point.
- **A recent, first-party anchor** (aim for a post or doc later than the current year's mid-point).
  The teardown is built on the company's own engineering writing, support docs, or status
  bulletins, not third-party explainers. Prefer primary sources you can quote.

Note: many Indian engineering blogs are Medium-hosted, which can be blocked on some networks. If
the anchor cannot be read, either use a reachable first-party source (self-hosted blog, support
docs, status bulletins) or have the post text pasted in.

## Sourcing discipline (non-negotiable)

- Quote only what the primary source actually says. Link it.
- Credit the publication, not an unverified byline. (See git history: a whole PR existed just to
  fix this on entry 01.)
- Separate three things clearly: what is **measured/quoted**, what is **reconstructed** from public
  reports, and what is the author's **proposed design**. Say which is which in the footer.
- Label every page: "Independent teardown. Not affiliated with {company}."
- Keep scale figures approximate and attributed.

## Page structure (mirror entry 01 and 02)

1. **Hero.** Eyebrow `Teardown NN`, the fix name as the H1, a thesis paragraph, byline, CTAs, and a
   walkmap nav to the four chapters.
2. **Chapter 1 - the symptom, hands-on.** The reader does the thing and watches it fail quietly.
3. **Chapter 2 - behind the screen.** What actually broke, with a pipeline/diagram, a first-party
   pull quote, stat tiles (`.metrics`), and a `.reframe` banner that states the real bug.
4. **Chapter 3 - the fix.** Named, in planks (`.ptabs`), with an interactive demo per plank.
5. **Chapter 4 - the system.** A load/scale simulation, a defense-in-depth chain, guardrail tabs
   (where the fix must refuse), and an architecture `.rows` table.
6. **The written teardown.** The same argument as prose in ~8 parts (`.doc` / `.part`). Entry 01
   also ships a matching PDF; add one when time allows.
7. **Footer.** One-line thesis, byline, independence pill, and the sources block.

## Interaction + copy conventions

- Every interactive block gets a **TRY IT** intro (`.tryit`) and a plain-language payoff after it:
  green **WHAT THIS SHOWS** (`.takeaway`) and/or blue **WHY THIS MATTERS** (`.why`).
- Reveal-on-scroll via `.rv`; keep demos working under `prefers-reduced-motion` (entry 01 had a PR
  for exactly this).
- Self-contained page: inline CSS and JS, Google Fonts via `<link>`, no build step, no external JS.
- House fonts: Plus Jakarta Sans (display), Inter (body), IBM Plex Mono (labels).

## Design system (per-brand signature)

Reuse the same token names and component classes each time; only swap the **signature color** to
the subject brand, and keep **green = confirmed / the fix** and **red = the problem**.

- Entry 01 Blinkit: signature yellow (`--yellow`).
- Entry 02 Zerodha: signature blue (`--blue`).

Core tokens: `--ink/--ink2/--muted/--faint`, `--paper/--bg/--cream/--line/--line2`, the signature
set (`--x/--x-deep/--x-tint/--x-line`), `--green*`, `--red*`. Shared components: `.chapter`,
`.tryit`, `.takeaway`, `.why`, `.callout`, `.card`, `.grid`, `.pull`, `.pipe/.pnode`, `.metrics/.met`,
`.reframe`, `.ptabs/.ptab/.ppanel`, `.chain/.rung`, `.etabs/.etab/.epanel`, `.rows/.row`, `.doc/.part`,
`.toggle`, `.conf-wrap` + range slider, `footer`, `.prog`, `.topbar`.

## Ship checklist

1. Branch: `feature/blogs-<slug>` off `main`.
2. Add `blogs/<slug>.html`.
3. Add a `.post` card to `#writing` in `index.html` with the next number.
4. Preview locally (`npm start`, then open the page) and click every interaction. Check mobile
   width and reduced-motion.
5. Commit in small, specific, imperative messages.
6. Open a PR, merge to `main`. The site deploys to www.tanishqsolves.me on merge.
7. Iterate with small `fix/<slug>-<thing>` PRs (layout, attribution, framing), as entry 01 did.

# Changelog

All notable changes to Kevin Cusnir's multilingual CV are recorded here.

## Unreleased

- 2026-12-21 09:27 Asia/Jerusalem · Show the [four project excerpts](applications/README.md#project-previews) beside the existing application files. The CV sources and PDFs are unchanged.
### Fixed

- 2026-12-30 · Portfolio links in the English README open the English page.
- 2026-12-30 · Ivrit Sheli 2.14.0 (1,884 automated tests) and NovaFit 4.4.0 (161 tests)
  replace the older figures in the three CVs and the README.

### Added

- 2027-01-01 02:25 Asia/Jerusalem · Link the English, Spanish and Hebrew project
  directories and Kevin's Linktree from the README. The CVs and PDFs are unchanged.
- 2026-12-27 · An animated CV banner with the static one as its reduced-motion fallback.
- An "Online portfolio" section in the README with five screenshots of the live
  portfolio (English, Spanish and Hebrew; light and dark; desktop and mobile),
  stored in `assets/screenshots/portfolio-2026-12-16/`.
- A linked banner at the top of the online portfolio section, animated with a
  static reduced-motion fallback (`assets/banners/`).
- A six-slide tour GIF of the portfolio with a reduced-motion still, and an
  "Inside the portfolio" table with three 2026-12-17 captures: the 3D crystal
  tab, the Crystal Signal 3D studio and the desktop software section, stored in
  `assets/screenshots/portfolio-2026-12-17/`.

### Changed

- 2027-01-01 03:38 Asia/Jerusalem · Point README links to kevincusnir.com and add
  the Fullstack2026 catalog and demos. The CVs and application files are unchanged.
- 2026-12-21 · Updated all four application CVs to link the merged
  [Ivrit Sheli accessibility fix](https://github.com/LiriothTeltanion/IvritSheli/pull/117).

- The recruiter overview names Christopher Rodríguez Portfolio 1.4.0, its live
  GitHub Pages site and its program finder.

### Known issue

- The live portfolio shows a horizontal scrollbar at 500 px and 1280 px widths
  (observed 2026-12-16). Its source is outside this repository.

## 1.3.0 — 2026-12-11

### Added

- One-page English, Spanish and Hebrew application CVs for junior development
  and software QA, plus a distinct Spanish technical-support/customer-service CV.
- Editable shared content, Markdown and self-contained print HTML; tagged PDFs
  with selectable text, Hebrew RTL and clickable portfolio/source links.
- An offline parity and reviewed-PDF integrity check, verified locally. The
  existing CI continues to check the detailed root CVs; extending the workflow
  requires separate repository workflow authorization.

### Changed

- The application summary foregrounds defect reproduction, automated tests,
  keyboard accessibility and practical repair experience without claiming
  salaried software employment or completed education.

## 1.2.1 — 2026-12-11

### Added

- Link the stable online portfolio from the CV overview and all three language versions.
- Keep standalone CV documents and project demonstrations available at their existing addresses.

## 1.2.0 — 2026-09-13

### Fixed

- **The live product link was a 404 in all three languages.** The CVs pointed at
  `ivrit-sheli-staging.onrender.com`, the Singapore service retired on
  2026-09-13 when the project finished moving to Frankfurt. A recruiter clicking
  the one link that shows the work got nothing. All three now point at
  `ivrit-sheli.onrender.com`, verified answering HTTP 200.
- The verifier had been red since 2026-09-11 because it required the literal
  string `Ivrit Sheli 2.2.0` while the three CVs correctly said 2.12.3. The
  content was right; the check was stale. It also pinned the old test figures
  139, 48 and 187, and the word `OAuth`, which disappeared when the sign-in
  sentence was rewritten.
- The honesty boundary markers still looked for the old wording. Google sign-in
  is live now and the two-real-account isolation check is the one open item, so
  the markers follow that sentence in each language.

### Changed

- The Ivrit Sheli version is no longer written into the verifier. It requires
  the three CVs to **agree** on one version, refuses a superseded one, and
  checks the 859 and 387 test figures appear in each. A number pinned in two
  places goes stale in one of them.
- New check: no CV or README may name a retired deployment host. That is the
  rule that would have caught this on the day the service was deleted.

## 1.1.0 — 2026-07-18

### Added

- Static recruiter-first banner shared across the repository README and the
  English, Spanish and Hebrew CVs.
- Deterministic 1280 × 640 SVG social-card source and upload-ready PNG.
- Reproducible Windows rendering command plus visual-asset documentation.
- Automated checks for banner integration, exact social-card dimensions,
  sub-1 MB delivery size and verified identity markers.

### Changed

- Unified the CV's public visual identity around Kevin Cusnir, Lirioth
  Teltanion and the KC ✦ LT signature without changing professional facts.
- Incremented the CV system from 1.0.0 to 1.1.0 for the coherent visual and
  recruiter-presentation update.

## 1.0.0 — 2026-07-18

### Added

- First explicit semantic version and reproducible CV verification workflow.
- Ivrit Sheli 2.2.0 as deployed full-stack evidence in English, Spanish and Hebrew.
- Exact 139-backend + 48-frontend = 187-test baseline with an honest OAuth verification boundary.
- Direct links to the four strongest live/source project pairs.
- Automated multilingual identity, evidence and education-boundary checks.
- Repository-specific agent rules for truth, translation parity and future version increments.

### Changed

- Aligned every headline to Junior Frontend & Full-Stack Developer · Creative Technologist.
- Expanded verified frontend, backend, database, testing, Docker and delivery skills.
- Removed the duplicated repository introduction and replaced it with one recruiter-first overview.

# Application-ready CVs

Version 1.3.0 · Updated 2027-01-01 · Kevin Cusnir.

Four concise, one-page application documents complement the detailed background
in the root Markdown CVs. They keep projects separate from employment and list
Developers Institute coursework by date without claiming a diploma.

| Purpose | PDF | Editable Markdown |
|---|---|---|
| Junior development / software QA · English | [English PDF](pdf/kevin-cusnir-en.pdf) | [English source](markdown/kevin-cusnir-en.md) |
| Desarrollo junior / QA · Español | [PDF español](pdf/kevin-cusnir-es.pdf) | [Fuente en español](markdown/kevin-cusnir-es.md) |
| פיתוח ג׳וניור / QA · עברית | [PDF בעברית](pdf/kevin-cusnir-he.pdf) | [מקור בעברית](markdown/kevin-cusnir-he.md) |
| Technical support / customer service · Spanish | [Support PDF](pdf/kevin-cusnir-support-es.pdf) | [Support source](markdown/kevin-cusnir-support-es.md) |

`resume-data.json` is the editable content source. Employment year ranges and
project identities are shared across translations. HTML in `html/` preserves the
single-column print layout and Hebrew RTL; PDFs contain selectable text,
document tags and clickable portfolio/source links.

## Project previews

These excerpts show how the same projects read in each public HTML edition on 21 December 2026. Open a preview for the corresponding PDF.

| Development and QA · English | Development and QA · Hebrew |
| --- | --- |
| [![English project descriptions with links to the source and the merged change](../assets/screenshots/applications-2027-01-01/projects-en.jpg)](pdf/kevin-cusnir-en.pdf) | [![Hebrew project descriptions laid out from right to left](../assets/screenshots/applications-2027-01-01/projects-he.jpg)](pdf/kevin-cusnir-he.pdf) |

| Development and QA · Spanish | Technical support · Spanish |
| --- | --- |
| [![Spanish project descriptions with a keyboard navigation example](../assets/screenshots/applications-2027-01-01/projects-es.jpg)](pdf/kevin-cusnir-es.pdf) | [![Spanish support examples covering a hard-to-see button and backup checks](../assets/screenshots/applications-2027-01-01/projects-support-es.jpg)](pdf/kevin-cusnir-support-es.pdf) |

## Evidence boundaries

- Experience comes from Kevin's existing public CV self-reports, including the
  three PDFs linked by his online portfolio on 2026-12-11. It is not independent
  employer verification. No employer, date, qualification or paid software role
  was invented for this pack.
- The root CVs retain their earlier detailed background, including Yarin
  operational work. The concise documents select the repair/service experience
  already present in the public portfolio PDFs: independent repair, TecnoJP,
  Isrotel and Matan Nursing Services. The different selections do not replace or
  erase the longer record.
- [Ivrit Sheli pull request #117](https://github.com/LiriothTeltanion/IvritSheli/pull/117)
  merged into the main branch on 2026-12-18. It improved replay button contrast
  in dark mode and localized page titles. The merge confirms the code change.
  Deployment, OAuth and pilot acceptance require separate verification.
- Skills and project descriptions are supported by the linked public sources;
  passing project tests does not by itself certify personal fluency or seniority.

## Render and verify

`tools/build_applications.cjs` renders Markdown, self-contained HTML and tagged
PDFs with local Playwright/Chromium. Set `PLAYWRIGHT_MODULE` and `CHROME_PATH`
when the local installation differs. No remote assets are required for printing.

```powershell
node tools/build_applications.cjs
python tools/verify_cv.py
python tools/verify_applications.py
git diff --check
```

After regenerating, render every PDF page and review it. Confirm page count,
text extraction, Hebrew direction and link annotations before committing the
new manifest. The offline check validates shared facts and reviewed bytes; it
does not promise compatibility with every ATS or replace visual review.

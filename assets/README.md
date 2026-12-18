# 🎨 CV visual identity

The CV uses one restrained, recruiter-first visual system across English,
Spanish and Hebrew.

- `cv-banner.svg` — static, accessible banner shared by the repository README
  and all three CV documents.
- `social/cv-social-preview.svg` — editable 1280 × 640 source for the
  repository social card.
- `social/cv-social-preview.png` — upload-ready 1280 × 640 PNG generated from
  the SVG source.
- `screenshots/portfolio-<date>/` — dated captures of the live online portfolio
  used in the repository README. They show only public content.
- `banners/portfolio-banner-animated.svg` and `portfolio-banner-static.svg` —
  the linked banner that opens the README's online portfolio section. The
  animated version is shown only when the visitor allows motion; the static
  one is the reduced-motion fallback.
- `screenshots/portfolio-2026-12-17/portfolio-tour.gif` — a six-slide tour of
  the portfolio, with `portfolio-tour-still.jpg` as its reduced-motion still.

The visuals contain only public, verified identity and positioning. They use no
external fonts, scripts, tracking or remotely hosted assets. The CV banner and
the social card never animate; only the portfolio banner and tour do, and both
have a still version for visitors who prefer reduced motion.

To rebuild the PNG on Windows with Microsoft Edge installed:

```powershell
powershell -ExecutionPolicy Bypass -File tools/render_cv_social_preview.ps1
```

After rendering, run `python tools/verify_cv.py`. Uploading the PNG through
GitHub repository settings is a separate public action and is never automatic.

from __future__ import annotations

import re
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CV_FILES = {
    "en": ROOT / "CV_EN.md",
    "es": ROOT / "CV_ES.md",
    "he": ROOT / "CV_HE.md",
}
REQUIRED_COMMON = (
    "https://kevincusnir.com/",
    "Kevin Cusnir",
    "Lirioth Teltanion",
    "kevincusnir@gmail.com",
    "https://github.com/LiriothTeltanion",
    "https://www.linkedin.com/in/kevin-cusnir-883173b4/",
    "Nova Music Lab",
    "NovaFit 4.4.0",
    "Christopher Rodríguez Portfolio",
    "Google",
    "2025–2026",
)
# The Ivrit Sheli version and its test counts are no longer pinned here.
# Hard-coding "Ivrit Sheli 2.2.0" kept this check red for two days while all
# three CVs said 2.12.3, which was correct: the watchdog failed, not the content.
# Instead, all three must agree and the version must not be superseded.
STALE_IVRIT_MARKERS = ("127 automated tests", "127 pruebas", "127 בדיקות")
IVRIT_HEADING = re.compile(r"Ivrit Sheli (\d+\.\d+\.\d+)")
SUPERSEDED_IVRIT_VERSIONS = ("2.1.0", "2.2.0", "2.4.0")
IVRIT_TEST_FIGURES = ("536",)
IVRIT_FRONTEND_TOTALS = {"en": ("1,348", "1,884"), "es": ("1.348", "1.884"), "he": ("1,348", "1,884")}
# A retired deployment in a CV is a 404 in front of a recruiter. The Singapore
# service was deleted on 2026-09-13 and all three CVs kept pointing at it.
RETIRED_DEPLOYMENTS = ("ivrit-sheli-staging.onrender.com", "railway.app")
CV_BANNER = ROOT / "assets" / "cv-banner.svg"
SOCIAL_SVG = ROOT / "assets" / "social" / "cv-social-preview.svg"
SOCIAL_PNG = ROOT / "assets" / "social" / "cv-social-preview.png"
SOCIAL_SIZE = (1280, 640)
MAX_SOCIAL_BYTES = 1_000_000


def fail(message: str) -> None:
    print(f"[FAIL] {message}")
    raise SystemExit(1)


def load(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        fail(f"Cannot read {path.relative_to(ROOT)} as UTF-8: {error}")
    if not text.strip():
        fail(f"{path.relative_to(ROOT)} is empty")
    return text


def png_dimensions(path: Path) -> tuple[int, int]:
    try:
        data = path.read_bytes()
    except OSError as error:
        fail(f"Cannot read {path.relative_to(ROOT)}: {error}")
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        fail(f"{path.relative_to(ROOT)} is not a valid PNG with an IHDR header")
    return struct.unpack(">II", data[16:24])


def main() -> int:
    version = load(ROOT / "VERSION").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fail("VERSION must use semantic x.y.z format")

    readme = load(ROOT / "README.md")
    changelog = load(ROOT / "CHANGELOG.md")
    if f"`{version}`" not in readme or f"## {version} —" not in changelog:
        fail("README or CHANGELOG does not match VERSION")
    if readme.count("# 📄 Kevin Cusnir — Multilingual Professional CV") != 1:
        fail("README must contain exactly one canonical title")

    texts = {language: load(path) for language, path in CV_FILES.items()}
    banner_reference = "./assets/cv-banner.svg"
    if banner_reference not in readme:
        fail("README does not reference the shared CV banner")
    for language, text in texts.items():
        if banner_reference not in text:
            fail(f"{CV_FILES[language].name} does not reference the shared CV banner")
        for marker in REQUIRED_COMMON:
            if marker not in text:
                fail(f"{CV_FILES[language].name} is missing {marker!r}")
        for stale in STALE_IVRIT_MARKERS:
            if stale in text:
                fail(f"{CV_FILES[language].name} contains stale Ivrit evidence {stale!r}")
        if len(re.findall(r"(?m)^# [^#]", text)) != 1:
            fail(f"{CV_FILES[language].name} must contain exactly one top-level title")

    versions: dict[str, str] = {}
    for language, text in texts.items():
        named = set(IVRIT_HEADING.findall(text))
        if len(named) != 1:
            fail(
                f"{CV_FILES[language].name} must name exactly one Ivrit Sheli "
                f"version, found {sorted(named)}"
            )
        versions[language] = named.pop()
    if len(set(versions.values())) != 1:
        fail(f"The three CVs disagree on the Ivrit Sheli version: {versions}")
    ivrit_version = next(iter(versions.values()))
    if ivrit_version in SUPERSEDED_IVRIT_VERSIONS:
        fail(
            f"Ivrit Sheli {ivrit_version} is superseded; the CV must state the "
            "version the project actually publishes"
        )
    if set(IVRIT_HEADING.findall(readme)) != {ivrit_version}:
        fail("README and the three CVs disagree on the Ivrit Sheli version")
    for language, text in texts.items():
        for figure in (*IVRIT_TEST_FIGURES, *IVRIT_FRONTEND_TOTALS[language]):
            if figure not in text:
                fail(f"{CV_FILES[language].name} is missing the {figure}-test figure")

    for label, text in (
        ("README.md", readme),
        *((CV_FILES[language].name, text) for language, text in texts.items()),
    ):
        for host in RETIRED_DEPLOYMENTS:
            if host in text:
                fail(f"{label} still points at the retired deployment {host!r}")

    language_markers = {
        # Each language must preserve the documented staging verification boundaries.
        "en": ("Junior Frontend & Full-Stack Developer", "https://kevincusnir.com/en", "not claimed", "remain separate verification gates"),
        "es": ("Frontend y Full-Stack Junior", "https://kevincusnir.com/es", "No se afirma", "siguen como verificaciones separadas"),
        "he": ("Full-Stack ג׳וניור", "https://kevincusnir.com/he", "אין כאן טענה", "נשארו שערי אימות נפרדים"),
    }
    for language, markers in language_markers.items():
        for marker in markers:
            if marker not in texts[language]:
                fail(f"{CV_FILES[language].name} is missing semantic boundary {marker!r}")

    if not re.search(r"[\u0590-\u05FF]", texts["he"]):
        fail("Hebrew CV contains no Hebrew text")

    banner = load(CV_BANNER)
    social_svg = load(SOCIAL_SVG)
    for path, svg in ((CV_BANNER, banner), (SOCIAL_SVG, social_svg)):
        for marker in ("Kevin Cusnir", "Lirioth Teltanion", "KC", "LT"):
            if marker not in svg:
                fail(f"{path.relative_to(ROOT)} is missing visual identity marker {marker!r}")
        if "<animate" in svg or "@keyframes" in svg:
            fail(f"{path.relative_to(ROOT)} must remain static")
        if not re.search(r"[\u0590-\u05FF]", svg):
            fail(f"{path.relative_to(ROOT)} contains no Hebrew text")

    if not SOCIAL_PNG.is_file():
        fail(f"Missing {SOCIAL_PNG.relative_to(ROOT)}")
    dimensions = png_dimensions(SOCIAL_PNG)
    if dimensions != SOCIAL_SIZE:
        fail(f"Social preview must be {SOCIAL_SIZE[0]} x {SOCIAL_SIZE[1]}, found {dimensions[0]} x {dimensions[1]}")
    if SOCIAL_PNG.stat().st_size >= MAX_SOCIAL_BYTES:
        fail(f"Social preview must stay below {MAX_SOCIAL_BYTES} bytes")

    print(
        f"[OK] CV system {version}: EN/ES/HE identity, projects, Ivrit Sheli "
        f"{ivrit_version} agreed across all three, no retired deployment, "
        f"boundaries and {dimensions[0]}x{dimensions[1]} visual assets verified"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Contrôle les conventions Markdown du catalogue, des cours et des quiz."""

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TITLE = re.compile(r"#[ \t]+\S")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)")
LINK = re.compile(
    r"(?<!\\)\[([^\[\]]*)\]\(\s*"
    r"(?:<([^>]+)>|((?:[^\s()]|\([^()\s]*\))+))"
    r"""(?:\s+(?:"[^"]*"|'[^']*'))?\s*\)"""
)
QUIZ_PAGE = re.compile(
    r"(.+)_quiz_(\d{2})(?:_(bonne_réponse|mauvaise_réponse))?\.md"
)


def markdown_lines(path):
    """Renvoie les lignes hors des blocs de code délimités."""
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                if not marker[2].strip():
                    fence = None
        elif marker:
            fence = marker[1]
        else:
            yield number, line


def local_links(path, lines):
    for number, line in lines:
        for match in LINK.finditer(INLINE_CODE.sub("", line)):
            href = urlsplit(match[2] or match[3])
            if href.scheme or href.netloc or not href.path or href.path.startswith("/"):
                continue
            yield number, match[1], (path.parent / unquote(href.path)).resolve()


def check_catalog(readme, readme_lines, course_pages, report):
    catalog_lines = []
    in_catalog = False
    section_number = None
    for number, line in readme_lines:
        if line.startswith("## "):
            in_catalog = line.strip() == "## Choisir un cours"
            if in_catalog:
                section_number = number
        elif in_catalog:
            catalog_lines.append((number, line))

    if section_number is None:
        report(readme, "section « Choisir un cours » absente")
        return

    plans = {path for path in course_pages if path.name == "00_plan.md"}
    listed = Counter()
    for number, _, dest in local_links(readme, catalog_lines):
        if not dest.is_relative_to(ROOT / "cours"):
            continue
        if dest not in plans:
            report(readme, f"entrée du catalogue sans plan de cours valide ({dest.relative_to(ROOT)})", number)
            continue
        listed[dest] += 1
        if listed[dest] > 1:
            report(readme, f"plan déjà présent dans le catalogue ({dest.relative_to(ROOT)})", number)
    for missing in sorted(plans - listed.keys()):
        report(readme, f"plan absent du catalogue ({missing.relative_to(ROOT)})", section_number)


def check_named_link(page, label, expected, links, report):
    matches = [(number, dest) for number, name, dest in links[page] if name == label]
    if len(matches) != 1 or matches[0][1] != expected:
        report(
            page,
            f"lien « {label} » attendu vers {expected.relative_to(ROOT)}",
            matches[0][0] if matches else None,
        )


def check_quizzes(course_pages, quiz_pages, links, report):
    quiz_root = ROOT / "quiz"
    course_root = ROOT / "cours"
    series = defaultdict(dict)
    for page in quiz_pages:
        match = QUIZ_PAGE.fullmatch(page.name)
        if match:
            name, number, kind = match.groups()
            series[page.parent / name].setdefault(int(number), {})[kind] = page

    linked_sources = {page for page in course_pages if any(label == "Faire le quiz" for _, label, _ in links[page])}
    for base, questions in sorted(series.items()):
        source = course_root / base.relative_to(quiz_root).parent / f"{base.name}.md"
        if source not in links:
            report(base.parent, f"support absent pour la série {base.name}")
        else:
            first = base.with_name(f"{base.name}_quiz_01.md")
            check_named_link(source, "Faire le quiz", first, links, report)
            linked_sources.discard(source)

        numbers = sorted(questions)
        if len(numbers) > 5 or numbers != list(range(1, len(numbers) + 1)):
            observed = ", ".join(f"{number:02d}" for number in numbers)
            report(base.parent, f"série {base.name} attendue de 01 à 05 au maximum et sans trou, trouvé {observed}")
        for number, pages in sorted(questions.items()):
            prefix = f"{base.name}_quiz_{number:02d}"
            question = base.with_name(f"{prefix}.md")
            for kind, suffix in ((None, ""), ("bonne_réponse", "_bonne_réponse"), ("mauvaise_réponse", "_mauvaise_réponse")):
                if kind not in pages:
                    report(base.parent, f"page manquante ({prefix}{suffix}.md)")
            if error_page := pages.get("mauvaise_réponse"):
                check_named_link(error_page, "Réessayer", question, links, report)

    for page in sorted(linked_sources):
        report(page, "lien « Faire le quiz » sans série associée")

    return sum(None in pages for questions in series.values() for pages in questions.values())


def main():
    errors = []

    def report(page, message, line=None):
        location = str(page.relative_to(ROOT))
        errors.append((location, line or 0, message))

    readme = ROOT / "README.md"
    course_pages = sorted((ROOT / "cours").rglob("*.md"))
    quiz_pages = sorted((ROOT / "quiz").rglob("*.md"))
    links = {}
    readme_lines = list(markdown_lines(readme))
    for page in [readme, *course_pages, *quiz_pages]:
        lines = readme_lines if page == readme else list(markdown_lines(page))
        if not lines or lines[0][0] != 1 or not TITLE.match(lines[0][1]):
            report(page, "titre de niveau 1 attendu en première ligne", 1)
        links[page] = list(local_links(page, lines))
        for number, _, dest in links[page]:
            if not dest.exists():
                report(page, f"lien relatif sans cible ({dest})", number)

    check_catalog(readme, readme_lines, course_pages, report)
    count = check_quizzes(course_pages, quiz_pages, links, report)
    if errors:
        for location, line, message in sorted(errors):
            position = f":{line}" if line else ""
            print(f"{location}{position}: {message}", file=sys.stderr)
        return 1

    print(f"{len(course_pages)} supports de cours et {count} QCM vérifiés.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

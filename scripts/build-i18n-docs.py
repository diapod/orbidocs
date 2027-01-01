#!/usr/bin/env python3

from __future__ import annotations

import json
import posixpath
import re
import shutil
from fnmatch import fnmatch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build" / "i18n-docs"
SOURCE_DOC_DIR = ROOT / "doc"
STYLES_DIR = ROOT / "styles"
I18N_TEMPLATE_CONFIG = ROOT / "mkdocs.i18n.yml"
I18N_GENERATED_CONFIG = ROOT / "mkdocs.i18n.generated.yml"
LOCALES = ("pl", "en", "cs")
LOCALE_SUFFIX_RE = re.compile(r"\.(pl|en|cs)\.md$")
SHARED_ROOT_MARKDOWN: tuple[str, ...] = (
    "TRACEABILITY.md",
    "DOCS-I18N.md",
)
EXCLUDED_DOCS = {
    Path("normative/10-ideas/COLLABORATION.md"),
}
PROJECT_NAV_MARKERS = {
    "en": (
        "          # BEGIN GENERATED PROJECT NAV EN",
        "          # END GENERATED PROJECT NAV EN",
    ),
    "pl": (
        "          # BEGIN GENERATED PROJECT NAV PL",
        "          # END GENERATED PROJECT NAV PL",
    ),
    "cs": (
        "          # BEGIN GENERATED PROJECT NAV CS",
        "          # END GENERATED PROJECT NAV CS",
    ),
}
FAQ_NAV_MARKERS = {
    "en": (
        "          # BEGIN GENERATED FAQ NAV EN",
        "          # END GENERATED FAQ NAV EN",
    ),
    "pl": (
        "          # BEGIN GENERATED FAQ NAV PL",
        "          # END GENERATED FAQ NAV PL",
    ),
    "cs": (
        "          # BEGIN GENERATED FAQ NAV CS",
        "          # END GENERATED FAQ NAV CS",
    ),
}
HOWTO_NAV_MARKERS = {
    "en": (
        "          # BEGIN GENERATED HOWTO NAV EN",
        "          # END GENERATED HOWTO NAV EN",
    ),
    "pl": (
        "          # BEGIN GENERATED HOWTO NAV PL",
        "          # END GENERATED HOWTO NAV PL",
    ),
    "cs": (
        "          # BEGIN GENERATED HOWTO NAV CS",
        "          # END GENERATED HOWTO NAV CS",
    ),
}
MANUAL_NAV_MARKERS = {
    "en": (
        "          # BEGIN GENERATED MANUAL NAV EN",
        "          # END GENERATED MANUAL NAV EN",
    ),
    "pl": (
        "          # BEGIN GENERATED MANUAL NAV PL",
        "          # END GENERATED MANUAL NAV PL",
    ),
}
PROJECT_LABELS = {
    "en": {
        "root": "Project",
        "sections": {
            "10-challenges": "Challenges",
            "20-memos": "Memos",
            "30-stories": "Stories",
            "40-proposals": "Proposals",
            "50-requirements": "Requirements",
            "60-solutions": "Solutions",
        },
    },
    "pl": {
        "root": "Projektowe",
        "sections": {
            "10-challenges": "Wyzwania",
            "20-memos": "Mema i notatki",
            "30-stories": "Stories",
            "40-proposals": "Propozycje",
            "50-requirements": "Wymagania",
            "60-solutions": "Rozwiązania",
        },
    },
    "cs": {
        "root": "Projekt",
        "sections": {
            "10-challenges": "Výzvy",
            "20-memos": "Mema a poznámky",
            "30-stories": "Stories",
            "40-proposals": "Návrhy",
            "50-requirements": "Požadavky",
            "60-solutions": "Řešení",
        },
    },
}
PROJECT_SECTION_ORDER = (
    "10-challenges",
    "20-memos",
    "30-stories",
    "40-proposals",
    "50-requirements",
    "60-solutions",
)
FAQ_LABEL = {
    "en": "(FAQ)",
    "pl": "(FAQ)",
    "cs": "(FAQ)",
}
HOWTO_LABEL = {
    "en": "(HOWTO)",
    "pl": "(HOWTO)",
    "cs": "(HOWTO)",
}
LOCALE_INDEX = {
    "pl": """# Dokumentacja Orbiplex\n\nTo jest polska strona startowa dokumentacji Orbiplex.\n\nTłumaczenia: [English](/)\n\n## Sekcje\n\n- [Wizja](doc/normative/20-vision/VISION.md)\n- [Wartości podstawowe](doc/normative/30-core-values/CORE-VALUES.md)\n- [Konstytucja](doc/normative/40-constitution/CONSTITUTION.md)\n- [Akty wykonawcze](doc/normative/50-constitutional-ops/README.md)\n- [Podstawa ontologiczna](doc/normative/90-supplementary/ONTOLOGICAL-BASIS.md)\n- [Ekonomia sprawczej wzajemności](doc/normative/90-supplementary/ECONOMY-OF-AGENTIC-MUTUALITY.md)\n\n<!-- project-workflow -->\n\n- [Workflow projektowy](doc/project/PROJECTS.md)\n- [Pokrycie workflowów](doc/COVERAGE.md)\n\n- [FAQ](doc/ops/faq/FAQ.md)\n- [HOWTO](doc/ops/howto/HOWTO.md)\n""",
    "en": """# Orbiplex Documentation\n\nThis is the English start page for Orbiplex documentation.\n\nTranslations: [Polski](/pl/)\n\n## Sections\n\n- [Vision](doc/normative/20-vision/VISION.md)\n- [Core Values](doc/normative/30-core-values/CORE-VALUES.md)\n- [Constitution](doc/normative/40-constitution/CONSTITUTION.md)\n- [Constitutional Ops](doc/normative/50-constitutional-ops/README.md)\n- [Ontological Basis](doc/normative/90-supplementary/ONTOLOGICAL-BASIS.md)\n- [Economy of Agentic Mutuality](doc/normative/90-supplementary/ECONOMY-OF-AGENTIC-MUTUALITY.md)\n\n<!-- project-workflow -->\n\n- [Project Workflow](doc/project/PROJECTS.md)\n- [Workflow Coverage](doc/COVERAGE.md)\n\n- [FAQ](doc/ops/faq/FAQ.md)\n- [HOWTO](doc/ops/howto/HOWTO.md)\n""",
    "cs": """# Dokumentace Orbiplex\n\nToto je česká úvodní stránka dokumentace Orbiplex.\n\nPřeklady: [English](/) · [Polski](/pl/)\n\n## Sekce\n\n- [Vize](doc/normative/20-vision/VISION.md)\n- [Základní hodnoty](doc/normative/30-core-values/CORE-VALUES.md)\n- [Konstituce](doc/normative/40-constitution/CONSTITUTION.md)\n- [Prováděcí akty](doc/normative/50-constitutional-ops/README.md)\n- [Ontologický základ](doc/normative/90-supplementary/ONTOLOGICAL-BASIS.md)\n- [Ekonomika aktérské vzájemnosti](doc/normative/90-supplementary/ECONOMY-OF-AGENTIC-MUTUALITY.md)\n\n<!-- project-workflow -->\n\n- [Projektový workflow](doc/project/PROJECTS.md)\n- [Pokrytí workflowů](doc/COVERAGE.md)\n\n- [FAQ](doc/ops/faq/FAQ.md)\n- [HOWTO](doc/ops/howto/HOWTO.md)\n""",
}
FENCE_RE = re.compile(r"^[ \t]{0,3}(```+|~~~+)")
LABEL_RE = re.compile(
    r"^[ \t]{0,3}(?![-+*][ \t]|\d+[.)][ \t]|#{1,6}[ \t]|>)(?P<label>.+:\s*)$"
)
LIST_ITEM_RE = re.compile(r"^[ \t]{0,3}(?:[-+*][ \t]|\d+[.)][ \t])")


def iter_source_files(root: Path):
    seen: set[Path] = set()
    for pattern in ("*", ".*"):
        for path in root.rglob(pattern):
            if path in seen:
                continue
            seen.add(path)
            yield path


# Match the path only. Keep fragments, queries, titles and external URLs intact.
LOCAL_PATH = re.compile(r"(?<=\]\()([\w./-]+\.md)(?=[?#)\s])")


def rewrite_markdown_links(text: str, source: Path) -> str:
    """Resolve links in the source tree, then relativize both normalized paths."""
    parent = source.relative_to(ROOT).parent.as_posix()
    staged = normalized_relative_path(source)

    def rebase(match: re.Match[str]) -> str:
        path = match[0]
        dest = posixpath.normpath(posixpath.join(parent, path))
        if not dest.startswith("doc/"):
            return path
        return posixpath.relpath(normalized_relative_path(ROOT / dest), staged.parent)

    text = LOCAL_PATH.sub(rebase, text)
    replacements = {
        'src="styles/': 'src="/styles/',
        "src='styles/": "src='/styles/",
        'href="styles/': 'href="/styles/',
        "href='styles/": "href='/styles/",
        '](styles/': '](/styles/',
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def normalize_label_led_lists(text: str) -> str:
    """Add virtual source spacing needed by Python-Markdown before label-led lists."""
    result: list[str] = []
    previous_was_label = False
    in_fence = False

    for line in text.splitlines(keepends=True):
        stripped_line = line.rstrip("\r\n")
        newline = line[len(stripped_line) :]

        if FENCE_RE.match(stripped_line):
            in_fence = not in_fence

        if not in_fence and previous_was_label and LIST_ITEM_RE.match(stripped_line):
            result.append(newline or "\n")

        result.append(line)
        previous_was_label = not in_fence and bool(LABEL_RE.match(stripped_line))

    return "".join(result)


def locale_from_suffix(path: Path) -> str | None:
    match = LOCALE_SUFFIX_RE.search(path.name)
    return match.group(1) if match else None


def locale_from_directory(path: Path) -> str | None:
    rel = path.relative_to(SOURCE_DOC_DIR)
    for part in rel.parts:
        if part in LOCALES:
            return part
    return None


def detect_locale(path: Path) -> str | None:
    suffix_locale = locale_from_suffix(path)
    dir_locale = locale_from_directory(path)
    if suffix_locale and dir_locale and suffix_locale != dir_locale:
        raise ValueError(
            f"Locale mismatch for {path.relative_to(ROOT)}: suffix={suffix_locale}, directory={dir_locale}"
        )
    return suffix_locale or dir_locale


def canonical_name(path: Path) -> str:
    return LOCALE_SUFFIX_RE.sub(".md", path.name)


def normalized_relative_path(path: Path) -> Path:
    if not path.is_relative_to(SOURCE_DOC_DIR):
        return path.relative_to(ROOT)
    rel = path.relative_to(SOURCE_DOC_DIR)
    parts = [part for part in rel.parts if part not in LOCALES]
    normalized = Path(*parts)
    if normalized.suffix == ".md":
        normalized = normalized.with_name(canonical_name(normalized))
    return Path("doc") / normalized


def write_transformed_markdown(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    text = source.read_text(encoding="utf-8")
    text = rewrite_markdown_links(text, source)
    target.write_text(normalize_label_led_lists(text), encoding="utf-8")


def write_locale_index(locale: str) -> None:
    target = BUILD_DIR / locale / "index.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LOCALE_INDEX[locale], encoding="utf-8")


def copy_root_markdown(locale: str) -> None:
    locale_root = BUILD_DIR / locale
    for rel in SHARED_ROOT_MARKDOWN:
        source = ROOT / rel
        if not source.exists():
            continue
        target = locale_root / rel
        write_transformed_markdown(source, target)


def copy_doc_tree(locale: str) -> None:
    locale_root = BUILD_DIR / locale
    for source in sorted(iter_source_files(SOURCE_DOC_DIR)):
        if source.is_dir() or source.name == ".DS_Store":
            continue

        rel = source.relative_to(SOURCE_DOC_DIR)
        if rel in EXCLUDED_DOCS:
            continue

        if rel.parts[:3] == ("project", "60-solutions", "_templates"):
            continue

        detected = detect_locale(source)
        if detected and detected != locale:
            continue

        target = locale_root / normalized_relative_path(source)
        if source.suffix == ".md":
            write_transformed_markdown(source, target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)


def stage_retirement(locale: str) -> None:
    # Preserve the old publication URL without recreating a generated schema.
    source = ROOT / "scripts" / "retired-pages" / f"nym-succession.v1.{locale}.md"
    target = BUILD_DIR / locale / "doc/schemas-gen/schemas/nym-succession.v1.md"
    with target.open("xb") as notice:
        notice.write(source.read_bytes())


def copy_styles() -> None:
    shutil.copytree(STYLES_DIR, BUILD_DIR / "styles", dirs_exist_ok=True)


def read_markdown_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        _, _, remainder = text.partition("\n---\n")
        if remainder:
            text = remainder

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()

    return path.stem.replace("-", " ").replace("_", " ").title()


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def parse_simple_nav_yaml(path: Path) -> dict[str, list[str]]:
    data: dict[str, list[str]] = {"ignore": [], "nav": []}
    current_key: str | None = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if not line.startswith("  ") and stripped.endswith(":"):
            key = stripped[:-1]
            if key in data:
                current_key = key
            else:
                current_key = None
            continue

        if current_key and stripped.startswith("- "):
            value = stripped[2:].strip()
            if value[:1] == value[-1:] and value[:1] in {"'", '"'}:
                value = value[1:-1]
            data[current_key].append(value)

    return data


def load_project_nav_patterns(section_dir: str) -> list[str]:
    nav_file = SOURCE_DOC_DIR / "project" / section_dir / ".nav.yml"
    data = parse_simple_nav_yaml(nav_file)
    patterns = data.get("nav", [])
    return [pattern for pattern in patterns if isinstance(pattern, str)]


def collect_project_section_files(locale: str, section_dir: str) -> list[Path]:
    section_root = BUILD_DIR / locale / "doc" / "project" / section_dir
    patterns = load_project_nav_patterns(section_dir)
    files: list[Path] = []
    seen: set[Path] = set()

    for pattern in patterns:
        if "/" in pattern:
            matched = sorted(path for path in section_root.glob(pattern) if path.is_file())
        else:
            matched = sorted(
                path
                for path in section_root.iterdir()
                if path.is_file() and fnmatch(path.name, pattern)
            )
        for path in matched:
            if path not in seen:
                seen.add(path)
                files.append(path)

    return files


def render_project_nav(locale: str) -> str:
    labels = PROJECT_LABELS[locale]
    root_indent = " " * 12
    section_indent = " " * 16
    item_indent = " " * 20

    lines = [
        f"{root_indent}- {labels['root']}:",
        f"{section_indent}- doc/project/PROJECTS.md",
    ]

    for section_dir in PROJECT_SECTION_ORDER:
        section_label = labels["sections"][section_dir]
        files = collect_project_section_files(locale, section_dir)
        if not files:
            continue
        lines.append(f"{section_indent}- {section_label}:")
        for index, path in enumerate(files):
            rel = path.relative_to(BUILD_DIR / locale).as_posix()
            if index == 0:
                lines.append(f"{item_indent}- {rel}")
                continue

            title = read_markdown_title(path)
            lines.append(f"{item_indent}- {yaml_string(title)}: {rel}")

    return "\n".join(lines)


def collect_ops_files(locale: str, section: str, suffix: str) -> list[Path]:
    section_root = BUILD_DIR / locale / "doc" / "ops" / section
    if not section_root.exists():
        return []
    return [
        path
        for path in sorted(section_root.glob(f"*-{suffix}.md"))
        if path.is_file() and not path.name.startswith(".")
    ]


def render_ops_nav(locale: str, section: str, suffix: str, label: str, index_name: str) -> str:
    root_indent = " " * 12
    item_indent = " " * 16

    lines = [
        f"{root_indent}- {label}:",
        f"{item_indent}- doc/ops/{section}/{index_name}.md",
    ]

    for path in collect_ops_files(locale, section, suffix):
        rel = path.relative_to(BUILD_DIR / locale).as_posix()
        title = read_markdown_title(path)
        lines.append(f"{item_indent}- {yaml_string(title)}: {rel}")

    return "\n".join(lines)


def render_faq_nav(locale: str) -> str:
    return render_ops_nav(locale, "faq", "faq", FAQ_LABEL[locale], "FAQ")


def render_howto_nav(locale: str) -> str:
    return render_ops_nav(locale, "howto", "howto", HOWTO_LABEL[locale], "HOWTO")


def render_manual_nav(locale: str) -> str:
    label = "Manuals" if locale == "en" else "Podręczniki"
    return render_ops_nav(locale, "manuals", "manual", label, "MANUAL")


def replace_marked_block(text: str, begin_marker: str, end_marker: str, content: str) -> str:
    pattern = re.compile(
        rf"{re.escape(begin_marker)}\n.*?\n{re.escape(end_marker)}",
        flags=re.DOTALL,
    )
    replacement = f"{begin_marker}\n{content}\n{end_marker}"
    return pattern.sub(replacement, text, count=1)


def write_generated_i18n_config() -> None:
    template = I18N_TEMPLATE_CONFIG.read_text(encoding="utf-8")
    rendered = template

    for locale in LOCALES:
        begin_marker, end_marker = PROJECT_NAV_MARKERS[locale]
        rendered = replace_marked_block(
            rendered,
            begin_marker,
            end_marker,
            render_project_nav(locale),
        )
        faq_begin_marker, faq_end_marker = FAQ_NAV_MARKERS[locale]
        rendered = replace_marked_block(
            rendered,
            faq_begin_marker,
            faq_end_marker,
            render_faq_nav(locale),
        )
        howto_begin_marker, howto_end_marker = HOWTO_NAV_MARKERS[locale]
        rendered = replace_marked_block(
            rendered,
            howto_begin_marker,
            howto_end_marker,
            render_howto_nav(locale),
        )
        if locale in MANUAL_NAV_MARKERS:
            manual_begin_marker, manual_end_marker = MANUAL_NAV_MARKERS[locale]
            rendered = replace_marked_block(
                rendered,
                manual_begin_marker,
                manual_end_marker,
                render_manual_nav(locale),
            )

    I18N_GENERATED_CONFIG.write_text(rendered, encoding="utf-8")


def main() -> int:
    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)

    for locale in LOCALES:
        write_locale_index(locale)
        copy_root_markdown(locale)
        copy_doc_tree(locale)
        stage_retirement(locale)

    copy_styles()
    write_generated_i18n_config()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

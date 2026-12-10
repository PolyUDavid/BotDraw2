#!/usr/bin/env python3
"""Checks that quality-sync skills are on the real BotDraw load path."""
from __future__ import annotations

from pathlib import Path

NEW_SKILLS = (
    "paper-figure-source-symbol-audit",
    "paper-figure-font-renderer-proof",
    "paper-figure-spatial-ocr-pairing",
    "paper-figure-semantic-overlap-exceptions",
    "paper-figure-data-provenance",
    "paper-figure-unified-delivery",
)

# Presence, not order. README's folder table is alphabetical.
# botdraw's Catalog uses short names, so full slugs are checked on the docs
# a new environment still reads, not on the runtime entry itself.
PRESENCE_FILES = (
    "skills/paper-figure-onboard-selftest/SKILL.md",
    "README.md",
    "INSTALL.md",
    "docs/MASTER_PROMPT_zh.md",
    "docs/OVERVIEW.md",
)

# Docs that still publish the numbered full-slug load path.
ORDER_FILES = (
    "docs/MASTER_PROMPT_zh.md",
    "docs/OVERVIEW.md",
)

# Folder names listed for install. botdraw/quality-merge use the short forms.
DANIEL_FOLDERS = (
    "paper-figure-mso-pptx-fidelity",
    "paper-figure-ocr-proportion-layout",
    "paper-figure-textbox-adapt",
    "paper-figure-chart-label-boxes",
    "paper-figure-box-containment",
    "paper-figure-native-ppt-arrows",
    "paper-figure-arrow-proofread",
    "paper-figure-panel-block-detail",
    "paper-figure-nn-heatmap-layout",
    "paper-figure-forbid-reuse-1to1",
    "paper-figure-visual-layout-harmony",
    "paper-figure-scientific-layout-theory",
    "paper-figure-throughput",
    "paper-figure-workflow-edges-complete",
    "paper-figure-a2d-gold-refine",
)

DANIEL_FOLDER_FILES = (
    "README.md",
    "INSTALL.md",
)

# Short names shared by the locked runtime entry and the quality-merge summary.
DANIEL_SHORT = (
    "throughput",
    "workflow-edges-complete",
    "a2d-gold-refine",
    "native-ppt-arrows",
    "arrow-proofread",
    "panel-block-detail",
    "nn-heatmap-layout",
    "forbid-reuse-1to1",
    "visual-layout-harmony",
    "scientific-layout-theory",
    "textbox-adapt",
    "chart-label-boxes",
    "ocr-proportion",
    "mso-fidelity",
    "containment",
)

DANIEL_SHORT_FILES = (
    "skills/botdraw/SKILL.md",
    "skills/paper-figure-quality-merge/SKILL.md",
)

# Catalog line in botdraw (t27u/t34u/t40u): copy/training order, not a per-figure ritual.
# The published line is abbreviated; these tokens appear in that order.
CATALOG_ORDER = (
    "quality-merge",
    "throughput",
    "workflow-edges",
    "native-ppt-arrows",
    "arrow-proofread",
    "arrow-proportion",
    "panel-block-detail",
    "nn-heatmap-layout",
    "forbid-reuse-1to1",
    "visual-layout-harmony",
    "scientific-layout-theory",
    "layout-gates",
    "a2d-gold-refine",
    "containment",
    "textbox-adapt",
    "chart-label-boxes",
    "ocr-proportion",
    "mso-fidelity",
    "illustrator-layer-trace",
    "scene-ui",
)

LOAD_ORDER = (
    "paper-figure-onboard-selftest",
    "botdraw",
    "paper-figure-quality-merge",
    "paper-figure-data-provenance",
    "paper-figure-gold-bar-calibration",
    "paper-figure-media-slot-harmony",
    "paper-figure-fig01-gold-bar",
    "paper-figure-full-omml",
    "paper-figure-source-symbol-audit",
    "paper-figure-arrow-proportion",
    "paper-figure-scene-ui",
    "paper-figure-illustrator-layer-trace",
    "paper-figure-type-calibration",
    "paper-figure-text-layout-clearance",
    "paper-figure-font-renderer-proof",
    "paper-figure-layout-distribution",
    "paper-figure-semantic-overlap-exceptions",
    "paper-figure-spatial-ocr-pairing",
    "paper-figure-layout-gates",
    "paper-figure-layout-gates-2",
    "paper-figure-hierarchical-measure",
    "paper-figure-dense-region-pipeline",
    "paper-figure-indistinguishable-gate",
    "paper-figure-a-ppt",
    "paper-figure-b-blender",
    "paper-figure-unified-delivery",
)

HARD_STANDARDS = (
    "t27u",
    "t29u",
    "t34u",
    "t40u",
    "t41u",
    "t42u",
    "t43u",
    "t44u",
    "t45u",
    "t46u",
    "t47u",
    "t48u",
    "t49u",
    "t50u",
    "t51u",
    "质量好",
    "正交弯折",
    "端点接满",
    "边完整",
    "a2d-gold-refine",
    "gold_bars/owner_a2d_t24u",
    "Runtime",
    "Catalog",
)


def _read(root: Path, relative: str) -> str:
    path = root / relative
    if not path.is_file():
        raise FileNotFoundError(relative)
    return path.read_text(encoding="utf-8")


def wiring_errors(root: Path) -> list[str]:
    root = Path(root)
    errors: list[str] = []
    for slug in NEW_SKILLS:
        skill = root / "skills" / slug / "SKILL.md"
        if not skill.is_file():
            errors.append(f"missing skills/{slug}/SKILL.md")
            continue
        text = skill.read_text(encoding="utf-8")
        if f"name: {slug}" not in text.split("---", 2)[1]:
            errors.append(f"frontmatter name mismatch for {slug}")
    for relative in PRESENCE_FILES:
        try:
            text = _read(root, relative)
        except FileNotFoundError:
            errors.append(f"missing {relative}")
            continue
        for slug in NEW_SKILLS:
            if slug not in text:
                errors.append(f"{relative} does not reference {slug}")
    for relative in DANIEL_FOLDER_FILES:
        try:
            text = _read(root, relative)
        except FileNotFoundError:
            errors.append(f"missing {relative}")
            continue
        for slug in DANIEL_FOLDERS:
            if slug not in text:
                errors.append(f"{relative} does not reference {slug}")
    for relative in DANIEL_SHORT_FILES:
        try:
            text = _read(root, relative)
        except FileNotFoundError:
            errors.append(f"missing {relative}")
            continue
        for slug in DANIEL_SHORT:
            if slug not in text:
                errors.append(f"{relative} does not reference {slug}")
    for slug in ("paper-figure-throughput", "paper-figure-workflow-edges-complete", "paper-figure-a2d-gold-refine", "paper-figure-arrow-proofread", "paper-figure-panel-block-detail", "paper-figure-nn-heatmap-layout", "paper-figure-forbid-reuse-1to1", "paper-figure-visual-layout-harmony", "paper-figure-scientific-layout-theory"):
        skill = root / "skills" / slug / "SKILL.md"
        if not skill.is_file():
            errors.append(f"missing skills/{slug}/SKILL.md")
            continue
        front = skill.read_text(encoding="utf-8").split("---", 2)[1]
        if f"name: {slug}" not in front:
            errors.append(f"frontmatter name mismatch for {slug}")
    try:
        botdraw_text = _read(root, "skills/botdraw/SKILL.md")
    except FileNotFoundError:
        botdraw_text = ""
    for slug in ("paper-figure-throughput", "paper-figure-workflow-edges-complete", "paper-figure-a2d-gold-refine", "paper-figure-arrow-proofread", "paper-figure-panel-block-detail", "paper-figure-nn-heatmap-layout", "paper-figure-forbid-reuse-1to1", "paper-figure-visual-layout-harmony", "paper-figure-scientific-layout-theory"):
        if slug not in botdraw_text:
            errors.append(f"skills/botdraw/SKILL.md does not reference {slug}")
    for relative in ORDER_FILES:
        try:
            text = _read(root, relative)
        except FileNotFoundError:
            continue
        marker = "<!-- botdraw-load-order -->"
        start = text.find(marker)
        if start < 0:
            errors.append(f"{relative} missing {marker}")
            continue
        haystack = text[start:]
        cursor = -1
        for slug in LOAD_ORDER:
            found = haystack.find(slug, cursor + 1)
            if found < 0:
                errors.append(f"{relative} lost load-order slug {slug}")
                break
            cursor = found
    try:
        botdraw = _read(root, "skills/botdraw/SKILL.md")
    except FileNotFoundError:
        botdraw = ""
    for needle in HARD_STANDARDS:
        if needle not in botdraw:
            errors.append(f"botdraw lost hard standard {needle}")
    catalog_at = botdraw.find("## Catalog")
    if catalog_at < 0:
        errors.append("skills/botdraw/SKILL.md missing Catalog")
    else:
        haystack = botdraw[catalog_at:]
        cursor = -1
        for slug in CATALOG_ORDER:
            found = haystack.find(slug, cursor + 1)
            if found < 0:
                errors.append(f"skills/botdraw/SKILL.md lost catalog slug {slug}")
                break
            cursor = found
    gates2 = root / "skills" / "paper-figure-layout-gates-2" / "SKILL.md"
    if gates2.is_file():
        front = gates2.read_text(encoding="utf-8").split("---", 2)[1]
        if "name: paper-figure-layout-gates\n" not in front and "name: paper-figure-layout-gates\r\n" not in front:
            errors.append("layout-gates-2 YAML name changed; keep loading it by folder path")
    else:
        errors.append("missing skills/paper-figure-layout-gates-2/SKILL.md")
    for rel in (
        "gold_bars/fig01_validation_scale_layout_t50u/README.md",
        "gold_bars/fig01_chassis_callout_tips_t51u/README.md",
    ):
        if not (root / rel).is_file():
            errors.append(f"missing {rel}")
    cite = {
        "skills/paper-figure-visual-layout-harmony/SKILL.md": (
            "sibling_panel_scale_ok",
            "t50u",
        ),
        "skills/paper-figure-nn-heatmap-layout/SKILL.md": (
            "chassis_callout_tip_ok",
            "t51u",
        ),
        "skills/paper-figure-forbid-reuse-1to1/SKILL.md": (
            "chassis_callout_tip_ok",
            "t51u",
        ),
        "skills/botdraw/SKILL.md": (
            "chassis_callout_tip_ok",
            "sibling_panel_scale_ok",
        ),
    }
    for rel, needles in cite.items():
        try:
            text = _read(root, rel)
        except FileNotFoundError:
            errors.append(f"missing {rel}")
            continue
        for needle in needles:
            if needle not in text:
                errors.append(f"{rel} does not reference {needle}")
    return errors

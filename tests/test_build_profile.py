"""Suíte TDD e testes de abuso de segurança para scripts/build_profile.py."""
from __future__ import annotations

import copy
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_profile as bp  # noqa: E402


# --------------------------------------------------------------------------- Segurança & Allowlist

@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/SrSatriano",
        "https://lhnnexus.com/pt/cortalive",
        "http://localhost:3000",
        "mailto:matheussatriano@hotmail.com",
    ],
)
def test_validate_url_accepts_safe_protocols(url: str) -> None:
    assert bp.validate_url(url) == url


@pytest.mark.parametrize(
    "bad_url",
    [
        "javascript:alert(1)",
        "JAVASCRIPT:alert(document.cookie)",
        "  javascript:void(0)",
        "data:text/html,<script>alert(1)</script>",
        "vbscript:msgbox(1)",
        "file:///etc/passwd",
        "",
        "   ",
        "https://example.com/\n<script>",
    ],
)
def test_validate_url_blocks_malicious_schemes(bad_url: str) -> None:
    with pytest.raises(ValueError):
        bp.validate_url(bad_url)


def test_svg_escaping_neutralizes_script_injection() -> None:
    sample_project = {
        "name": "xss-probe",
        "cat": "quant",
        "lang": "Python",
        "title": '<script>alert("xss")</script>',
        "summary": 'Payload malicioso " onmouseover="alert(1)" & <img src=x>',
        "highlights": ["<b>teste</b>"],
        "stack": ["Python", "<svg/onload=alert(1)>"],
        "created": "2026-12-22",
    }
    svg = bp.card_svg(bp.THEMES["dark"], sample_project, "dark")
    assert "<script>" not in svg
    assert "<svg/onload" not in svg
    # Deve continuar sendo XML válido
    ET.fromstring(svg)


# --------------------------------------------------------------------------- Contratos & Validação de Catálogo

def test_catalog_contract_is_valid() -> None:
    bp.validate_catalog(bp.DATA)
    names = [p["name"] for p in bp.PROJECTS]
    assert "BibleCinemaOS-Studio" in names
    assert "CortaLive-Basico" in names
    assert "LHN-V90-IA" in names
    assert len(bp.DATA["protocols"]) == 7


def test_validate_catalog_rejects_duplicate_repo() -> None:
    broken = copy.deepcopy(bp.DATA)
    broken["projects"].append(copy.deepcopy(broken["projects"][0]))
    with pytest.raises(ValueError, match="duplicado"):
        bp.validate_catalog(broken)


def test_validate_catalog_rejects_unknown_category() -> None:
    broken = copy.deepcopy(bp.DATA)
    broken["projects"][0]["cat"] = "inexistente"
    with pytest.raises(ValueError, match="frente desconhecida"):
        bp.validate_catalog(broken)


def test_validate_catalog_rejects_unsafe_demo_url() -> None:
    broken = copy.deepcopy(bp.DATA)
    broken["projects"][0]["demo"] = "javascript:alert(1)"
    with pytest.raises(ValueError):
        bp.validate_catalog(broken)


def test_validate_catalog_rejects_invalid_date() -> None:
    broken = copy.deepcopy(bp.DATA)
    broken["projects"][0]["created"] = "22/12/2026"
    with pytest.raises(ValueError):
        bp.validate_catalog(broken)


# --------------------------------------------------------------------------- Regras de Negócio & Artefatos SVG

def test_promo_active_respects_expiration_date() -> None:
    assert bp.promo_active(date(2026, 11, 20)) is not None
    assert bp.promo_active(date(2026, 12, 22)) is None


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_all_core_svgs_are_well_formed_xml(theme: str) -> None:
    t = bp.THEMES[theme]
    svgs = [
        bp.banner_svg(t, len(bp.PROJECTS), 11),
        bp.terminal_svg(t),
        bp.protocols_svg(t, theme),
        bp.biblecinema_svg(t, theme),
        bp.cortalive_svg(t, theme),
        bp.lhn_svg(t, theme),
        bp.nexus_svg(t, theme),
        bp.timeline_svg(t, theme),
        bp.constellation_svg(t, theme),
        bp.footer_svg(t),
    ]
    for raw in svgs:
        root = ET.fromstring(raw)
        assert root.tag.endswith("svg")
        assert "role" in root.attrib
        assert "aria-label" in root.attrib


def test_every_generated_svg_artifact_is_valid_xml() -> None:
    outputs = bp.build_all_artifacts(today=date(2026, 12, 22))
    svg_count = 0
    for path, content in outputs.items():
        if path.suffix == ".svg":
            svg_count += 1
            root = ET.fromstring(content)
            assert root.tag.endswith("svg"), f"SVG inválido: {path}"
    assert svg_count >= 120


def test_readme_render_has_no_unresolved_placeholders() -> None:
    rendered = bp.build_readme_text(today=date(2026, 12, 22))
    assert "{{" not in rendered
    assert "}}" not in rendered
    assert "BibleCinemaOS Studio Pro" in rendered
    assert "Protocolos de Engenharia" in rendered
    assert "CORTA150" not in rendered  # promo expirada em 29/11/2026 não deve aparecer

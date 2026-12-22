"""Suíte TDD, segurança XSS e guardas de privacidade/anti-comercial para scripts/build_profile.py."""
from __future__ import annotations

import copy
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_profile as bp  # noqa: E402

PRIVATE_PERSONAL_REPOS = {
    "vagas-alerta",
    "rotanorte",
    "loteria-ia",
    "omniforge-studio",
    "videoos",
    "satriano-studio",
}

FORBIDDEN_SALES_TERMS = [
    "buymeacoffee",
    "buy me a coffee",
    "r$ 297",
    "r$ 147",
    "corta150",
    "cupom de desconto",
    "cakto",
    "comprar o pro",
    "cortalive",
    "biblecinemaos",
    "lhnnexus",
    "afiado games",
]


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/SrSatriano",
        "https://srsatriano.github.io/portfolio-matheus-satriano/",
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
        "metric": "<script>1</script>",
        "title": '<script>alert("xss")</script>',
        "summary": 'Payload " onmouseover="alert(1)" & <img src=x>',
        "highlights": ["<b>teste</b>"],
        "stack": ["Python", "<svg/onload=alert(1)>"],
        "created": "2026-12-22",
    }
    svg = bp.card_svg(bp.THEMES["dark"], sample_project, "dark")
    assert "<script>" not in svg
    assert "<svg/onload" not in svg
    ET.fromstring(svg)


def test_catalog_contract_is_purely_technical_and_excludes_private_repos() -> None:
    bp.validate_catalog(bp.DATA)
    names = {p["name"] for p in bp.PROJECTS}
    assert len(bp.PROJECTS) == 12
    assert len(bp.PROTOCOLS) == 7
    assert len(bp.PIPELINE) == 5
    assert len(bp.CASE_STUDIES) == 4
    assert len(bp.READINGS) == 4
    assert all(cs["visibility"] == "Private Core" for cs in bp.CASE_STUDIES)
    assert names.isdisjoint(PRIVATE_PERSONAL_REPOS)


def test_readme_contains_zero_sales_copy_and_zero_private_repos() -> None:
    rendered = bp.build_readme_text()
    lower = rendered.lower()
    assert "{{" not in rendered and "}}" not in rendered
    assert "<samp>" in rendered
    for code in ("cs-01", "cs-02", "cs-03", "cs-04"):
        assert code in lower, f"Escopo privado ausente no README: {code}"
    for repo in PRIVATE_PERSONAL_REPOS:
        assert repo not in lower, f"Repo privado vazado no README: {repo}"
    for term in FORBIDDEN_SALES_TERMS:
        assert term not in lower, f"Conteúdo comercial encontrado no README técnico: {term}"


def test_validate_catalog_rejects_duplicate_and_unsafe_urls() -> None:
    dup = copy.deepcopy(bp.DATA)
    dup["projects"].append(copy.deepcopy(dup["projects"][0]))
    with pytest.raises(ValueError, match="duplicado"):
        bp.validate_catalog(dup)

    xss = copy.deepcopy(bp.DATA)
    xss["projects"][0]["demo"] = "javascript:alert(1)"
    with pytest.raises(ValueError):
        bp.validate_catalog(xss)


def test_every_generated_svg_artifact_is_valid_xml() -> None:
    outputs = bp.build_all_artifacts()
    svg_files = [p for p in outputs if p.suffix == ".svg"]
    assert len(svg_files) == 32  # 2 temas x (4 core + 12 cards)
    for path in svg_files:
        root = ET.fromstring(outputs[path])
        assert root.tag.endswith("svg"), f"SVG inválido: {path}"

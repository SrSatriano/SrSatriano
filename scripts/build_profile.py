#!/usr/bin/env python3
"""Gera os visuais SVG (dark/light) e o README do perfil a partir de data/projects.json.

Uso:
    python scripts/build_profile.py           # gera todos os SVGs e README.md
    python scripts/build_profile.py --check   # valida contratos e verifica se artefatos estão sincronizados

Entradas:
    data/projects.json       projetos, frentes, protocolos de engenharia e metadados
    templates/README.md      template do README com marcadores {{...}}

Saídas (cada SVG existe em assets/dark/ e assets/light/):
    banner.svg  terminal.svg  protocols.svg  biblecinema.svg  cortalive.svg  lhn-nexus.svg
    overview.svg  categories.svg  languages.svg  timeline.svg  lhn-architecture.svg
    constellation.svg  footer.svg  nav/<id>.svg  sections/<id>.svg  cards/<repo>.svg
    README.md (gerado a partir do template; não edite à mão)

Só usa a biblioteca padrão do Python.
"""
from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter, OrderedDict
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlparse
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DATA: dict[str, Any] = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
OWNER: str = DATA["owner"]
CATS: OrderedDict[str, dict[str, Any]] = OrderedDict((c["id"], c) for c in DATA["categories"])
PROJECTS: list[dict[str, Any]] = DATA["projects"]
PROTOCOLS: list[dict[str, Any]] = DATA.get("protocols", [])
PIPELINE: list[dict[str, Any]] = DATA.get("pipeline", [])
GH = f"https://github.com/{OWNER}"

ALLOWED_URL_SCHEMES = frozenset({"https", "http", "mailto"})

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Courier New', monospace"

LANG_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "C++": "#f34b7d",
    "Rust": "#dea584",
    "Go": "#00ADD8",
    "TypeScript": "#3178c6",
    "JavaScript": "#e3c81b",
    "Solidity": "#AA6746",
    "Kotlin": "#A97BFF",
    "Java": "#b07219",
    "Shell": "#5fb829",
    "HTML": "#e34c26",
}

MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

MILESTONES: dict[str, str] = {
    "2023-06": "Primeiros projetos de IA e finanças",
    "2025-02": "Curso de Python (Senac Rio)",
    "2026-04": "LHN Sovereign V90 público",
    "2026-05": "Módulos open source + portfólio",
    "2026-10": "Site do Satriano Studio",
    "2026-11": "CortaLive Pro e portal lhnnexus.com",
    "2026-12": "BibleCinemaOS v1.11 e protocolos AppSec",
}

THEMES: dict[str, dict[str, Any]] = {
    "dark": dict(
        bg0="#070b14",
        bg1="#0d1526",
        panel="#0c1322",
        track="#131f35",
        stroke="#1e2d47",
        stroke2="#334155",
        specular="#ffffff",
        specular_op=0.07,
        text="#f8fafc",
        text2="#e2e8f0",
        body="#cbd5e1",
        muted="#94a3b8",
        faint="#64748b",
        pill="#152035",
        accent="#22d3ee",
        accent2="#10b981",
        amber="#f59e0b",
        glow=0.22,
        grid="#1e293b",
        grid_op=0.55,
        hero0="#04070e",
        hero1="#091322",
        hero2="#09292c",
        title0="#f8fafc",
        title1="#67e8f9",
        halo="#0891b2",
        warm="#f59e0b",
        term="#060a12",
        term_bar="#0e1627",
    ),
    "light": dict(
        bg0="#ffffff",
        bg1="#f4f7fb",
        panel="#ffffff",
        track="#e9eef5",
        stroke="#d0d7de",
        stroke2="#cbd5e1",
        specular="#ffffff",
        specular_op=0.8,
        text="#0f172a",
        text2="#1e293b",
        body="#334155",
        muted="#475569",
        faint="#64748b",
        pill="#f1f5f9",
        accent="#0284c7",
        accent2="#059669",
        amber="#b45309",
        glow=0.14,
        grid="#cbd5e1",
        grid_op=0.45,
        hero0="#f8fafc",
        hero1="#eff6ff",
        hero2="#ccfbf1",
        title0="#0f172a",
        title1="#0369a1",
        halo="#38bdf8",
        warm="#d97706",
        term="#0b1120",
        term_bar="#162033",
    ),
}

# Ícones vetoriais em grade 24x24.
ICONS: dict[str, str] = {
    "chart": '<path d="M3 17l5-5 4 4 8-8"/><path d="M14 8h6v6"/><path d="M3 21h18"/>',
    "chip": '<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    "play": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
    "cube": '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 12l9-5M12 12v10M12 12L3 7"/>',
    "server": '<rect x="4" y="3" width="16" height="7" rx="1.5"/><rect x="4" y="14" width="16" height="7" rx="1.5"/><path d="M8 6.5h.01M8 17.5h.01M12 6.5h4M12 17.5h4"/>',
    "sprout": '<path d="M12 21v-9"/><path d="M12 12c0-4 3-7 8-7 0 4-3 7-8 7z"/><path d="M12 14c0-3-2-6-7-6 0 3 2 6 7 6z"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13"/><path d="M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
    "film": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 9h4M3 15h4M17 9h4M17 15h4"/>',
    "wave": '<path d="M3 12h1.5M7 8v8M11 4v16M15 9v6M19 11v2"/>',
    "captions": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 13h4M13 13h4M7 16h10"/>',
    "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16.5l.6 1.7 1.7.6-1.7.6-.6 1.7-.6-1.7-1.7-.6 1.7-.6z"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1L20 20M8.1 15.9L20 4"/>',
    "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6l7-3z"/><path d="M9.5 12l1.8 1.8L15 10"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "layers": '<path d="M12 3l9 4.5-9 4.5-9-4.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5L12 21l9-4.5"/>',
    "bank": '<path d="M3 10h18M5 10v8M9.5 10v8M14.5 10v8M19 10v8M2 20h20M12 3l9 5H3z"/>',
    "gamepad": '<rect x="2" y="7" width="20" height="10" rx="4"/><path d="M6 12h4M8 10v4M15.5 11h.01M17.5 13h.01"/>',
    "clapper": '<path d="M4 11v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8H4z"/><path d="M4 11V7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4"/><path d="M8 5l2 6M14 5l2 6"/>',
}


# --------------------------------------------------------------------------- segurança e validação de contratos

def validate_url(url: str) -> str:
    """Valida URL contra allowlist estrita de protocolos (bloqueia javascript:, data:, control chars)."""
    if not isinstance(url, str):
        raise ValueError("URL deve ser string")
    cleaned = url.strip()
    if not cleaned:
        raise ValueError("URL vazia não permitida")
    if any(ord(ch) < 32 or ch in "<>\"'" for ch in cleaned):
        raise ValueError(f"URL contém caracteres inválidos: {url!r}")
    parsed = urlparse(cleaned)
    scheme = parsed.scheme.lower()
    if scheme not in ALLOWED_URL_SCHEMES:
        raise ValueError(f"Protocolo de URL bloqueado ({scheme!r}): {url!r}")
    if scheme in {"http", "https"} and not parsed.netloc:
        raise ValueError(f"URL HTTP/HTTPS sem host válido: {url!r}")
    if scheme == "mailto" and not parsed.path:
        raise ValueError(f"URL mailto sem destinatário: {url!r}")
    return cleaned


def validate_catalog(data: dict[str, Any]) -> None:
    """Audita integridade estrutural, datas ISO, referências e URLs de data/projects.json."""
    if not data.get("owner") or not isinstance(data["owner"], str):
        raise ValueError("owner inválido no catálogo")
    date.fromisoformat(data["updated"])

    cats = {c["id"] for c in data.get("categories", [])}
    if not cats:
        raise ValueError("categories não pode estar vazio")

    projects = data.get("projects", [])
    names = [p["name"] for p in projects]
    if len(names) != len(set(names)):
        raise ValueError("projeto duplicado no JSON")
    name_set = set(names)

    for p in projects:
        if p["cat"] not in cats:
            raise ValueError(f"frente desconhecida em {p['name']}: {p['cat']}")
        date.fromisoformat(p["created"])
        for url_field in ("demo", "download"):
            if p.get(url_field):
                validate_url(p[url_field])

    for key in ("site", "install"):
        if data.get("cortalive", {}).get(key):
            validate_url(data["cortalive"][key])
    for key in ("tiktok", "youtube", "instagram"):
        if data.get("cortalive", {}).get("showcase", {}).get(key):
            validate_url(data["cortalive"]["showcase"][key])
    for key in ("site", "repo", "installer", "portable", "manual_pt", "manual_es", "release_notes"):
        if data.get("biblecinema", {}).get(key):
            validate_url(data["biblecinema"][key])

    for proto in data.get("protocols", []):
        for repo in proto.get("repos", []):
            if repo not in name_set:
                raise ValueError(f"protocolo {proto['id']} referencia repo inexistente: {repo}")


# --------------------------------------------------------------------------- utilidades SVG

def x(s: str) -> str:
    return escape(s, {'"': "&quot;", "'": "&#39;"})


def ccolor(cat: dict[str, Any], theme: str) -> str:
    return cat["color"] if theme == "dark" else cat["color_light"]


def icon(name: str, cx: float, cy: float, size: float, color: str, sw: float = 2.0) -> str:
    s = size / 24.0
    glyph = ICONS.get(name, ICONS["star"])
    return (
        f'<g transform="translate({cx - size/2:.1f} {cy - size/2:.1f}) scale({s:.3f})" fill="none" '
        f'stroke="{color}" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round">'
        f"{glyph}</g>"
    )


def text_width(s: str, size: float, bold: bool = False) -> float:
    w = 0.0
    for ch in s:
        if ch in "il.,:;|!'’ ":
            w += 0.30
        elif ch in "mwMW@":
            w += 0.86
        elif ch.isupper() or ch.isdigit():
            w += 0.64
        else:
            w += 0.53
    return w * size * (1.06 if bold else 1.0)


def wrap(s: str, size: float, max_w: float, max_lines: int) -> list[str]:
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = f"{cur} {wd}".strip()
        if text_width(trial, size) <= max_w:
            cur = trial
            continue
        lines.append(cur)
        cur = wd
        if len(lines) == max_lines:
            break
    else:
        lines.append(cur)
        return [l for l in lines if l]
    last = lines[-1]
    while last and text_width(last + " …", size) > max_w:
        last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
    lines[-1] = last.rstrip(",;:") + " …"
    return lines


def svg_open(W: int, H: int, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="{x(label)}">'
    )


def panel_bg(t: dict[str, Any], W: int, H: int, rx: int = 16) -> str:
    return (
        f'<defs><linearGradient id="pbg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient></defs>'
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="{rx}" fill="url(#pbg)" stroke="{t["stroke"]}"/>'
        f'<line x1="{rx}" y1="1.2" x2="{W - rx}" y2="1.2" stroke="{t["specular"]}" stroke-opacity="{t["specular_op"]}"/>'
    )


def frame(
    t: dict[str, Any],
    W: int,
    H: int,
    title: str,
    subtitle: str,
    label: str,
    body: str,
    ico: str | None = None,
) -> str:
    tx = 28
    head = ""
    if ico:
        head = (
            f'<rect x="24" y="22" width="38" height="38" rx="10" fill="{t["accent"]}" fill-opacity="0.12" '
            f'stroke="{t["accent"]}" stroke-opacity="0.45"/>' + icon(ico, 43, 41, 20, t["accent"])
        )
        tx = 76
    return (
        svg_open(W, H, label)
        + panel_bg(t, W, H)
        + head
        + f'<text x="{tx}" y="40" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="700">{x(title)}</text>'
        + f'<text x="{tx}" y="60" fill="{t["faint"]}" font-family="{SANS}" font-size="12.5">{x(subtitle)}</text>'
        + f"{body}</svg>"
    )


def fmt_date(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def cat_count(cid: str) -> int:
    return sum(1 for p in PROJECTS if p["cat"] == cid)


# --------------------------------------------------------------------------- banner, terminal e protocolos

def banner_svg(t: dict[str, Any], n_public: int, n_langs: int) -> str:
    W, H = 1200, 344
    dark = t is THEMES["dark"]
    seq = [3, -2, 4, 1, -3, 5, 2, -1, 4, -4, 3, 6, -2, 2, 5, -3, 4, 1, 3, -2, 5, 2, -1, 6, 3, -2, 4, 2]
    closes, acc = [], 0
    for d in seq:
        acc += d
        closes.append(acc)
    lo_v, hi_v = min(closes + [0]), max(closes)

    def py(v: float) -> float:
        return 252 - (v - lo_v) / (hi_v - lo_v) * 155

    up, down = ("#10b981", "#f43f5e") if dark else ("#059669", "#dc2626")
    candles, prev = [], 0
    for i, c_v in enumerate(closes):
        o, c = py(prev), py(c_v)
        hi, lo = min(o, c) - 6 - (i % 3) * 3, max(o, c) + 5 + (i % 4) * 2
        cx = 710 + i * 16.5
        col = up if c < o else down
        candles.append(
            f'<line x1="{cx:.1f}" y1="{hi:.0f}" x2="{cx:.1f}" y2="{lo:.0f}" stroke="{col}" stroke-opacity="0.48"/>'
            f'<rect x="{cx - 4.5:.1f}" y="{min(o, c):.0f}" width="9" height="{max(abs(o - c), 2):.0f}" rx="1.5" '
            f'fill="{col}" fill-opacity="0.52"/>'
        )
        prev = c_v
    ma = []
    for i in range(len(closes)):
        win = closes[max(0, i - 3) : i + 1]
        ma.append((710 + i * 16.5, py(sum(win) / len(win))))
    ma_pts = " ".join(f"{a:.1f},{b:.0f}" for a, b in ma)
    area_pts = ma_pts + f" {ma[-1][0]:.1f},{H} {ma[0][0]:.1f},{H}"
    end_x, end_y = ma[-1]
    grid = "".join(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}"/>' for gx in range(0, W, 40)) + "".join(
        f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}"/>' for gy in range(0, H, 40)
    )
    chips = [
        ("C++20", "#f34b7d"),
        ("Rust", "#dea584"),
        ("Python", "#3572A5"),
        ("TypeScript", "#3178c6"),
        ("Go", "#00ADD8"),
        ("Kotlin", "#A97BFF"),
        ("Solidity", "#AA6746"),
    ]
    chip_svg, cx = [], 56.0
    for label, c in chips:
        w = text_width(label, 12.5, True) + 32
        chip_svg.append(
            f'<rect x="{cx:.0f}" y="274" width="{w:.0f}" height="29" rx="14.5" fill="{t["panel"]}" '
            f'fill-opacity="0.88" stroke="{c}" stroke-opacity="0.72"/><circle cx="{cx + 14:.0f}" cy="288.5" r="4.5" '
            f'fill="{c}"/><text x="{cx + 25:.0f}" y="293" fill="{t["text2"]}" font-family="{SANS}" font-size="12.5" '
            f'font-weight="600">{label}</text>'
        )
        cx += w + 9

    gov_tags = [("ZERO TRUST", t["accent"]), ("TDD & ABUSO", t["accent2"]), ("LOCAL-FIRST", t["amber"])]
    gov_svg, gx = [], 56.0
    for tag, c in gov_tags:
        w = text_width(tag, 10, True) + 20
        gov_svg.append(
            f'<rect x="{gx:.0f}" y="226" width="{w:.0f}" height="24" rx="12" fill="{c}" fill-opacity="0.12" '
            f'stroke="{c}" stroke-opacity="0.52"/><text x="{gx + w/2:.1f}" y="242" text-anchor="middle" '
            f'fill="{c}" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="0.8">{x(tag)}</text>'
        )
        gx += w + 8

    return f'''{svg_open(W, H, "Matheus Rodrigues Satriano: engenharia back-end, sistemas quant, IA local e cibersegurança por design")}
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['hero0']}"/><stop offset="0.52" stop-color="{t['hero1']}"/><stop offset="1" stop-color="{t['hero2']}"/></linearGradient>
  <linearGradient id="title" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['title0']}"/><stop offset="1" stop-color="{t['title1']}"/></linearGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/><stop offset="0.5" stop-color="{t['accent']}" stop-opacity="0.18"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0.26"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  <radialGradient id="halo" cx="0.86" cy="0.32" r="0.55"><stop offset="0" stop-color="{t['halo']}" stop-opacity="0.32"/><stop offset="1" stop-color="{t['halo']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="warm" cx="0.12" cy="0.92" r="0.45"><stop offset="0" stop-color="{t['warm']}" stop-opacity="{0.13 if dark else 0.08}"/><stop offset="1" stop-color="{t['warm']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0.14"/><stop offset="0.52" stop-color="#fff" stop-opacity="0.95"/></linearGradient>
  <mask id="gm"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g stroke="{t['grid']}" stroke-opacity="{t['grid_op']}" mask="url(#gm)">{grid}</g>
  <rect width="{W}" height="{H}" fill="url(#halo)"/>
  <rect width="{W}" height="{H}" fill="url(#warm)"/>
  <polygon points="{area_pts}" fill="url(#area)"/>
  <g>{"".join(candles)}</g>
  <polyline points="{ma_pts}" fill="none" stroke="{t['accent']}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{end_x:.1f}" cy="{end_y:.0f}" r="12" fill="{t['accent']}" fill-opacity="0.2"><animate attributeName="r" values="6;16;6" dur="2.4s" repeatCount="indefinite"/><animate attributeName="fill-opacity" values="0.35;0;0.35" dur="2.4s" repeatCount="indefinite"/></circle>
  <circle cx="{end_x:.1f}" cy="{end_y:.0f}" r="4.8" fill="{t['accent']}"/>
  <rect x="-220" y="0" width="220" height="{H}" fill="url(#scan)"><animate attributeName="x" from="-220" to="{W}" dur="7.5s" repeatCount="indefinite"/></rect>
  <rect x="854" y="28" width="308" height="32" rx="16" fill="{t['panel']}" fill-opacity="0.82" stroke="{t['accent2']}" stroke-opacity="0.5"/>
  <circle cx="874" cy="44" r="4.5" fill="{t['accent2']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
  <text x="888" y="48.5" fill="{t['text2']}" font-family="{MONO}" font-size="11.5" font-weight="600">SECURITY BY DESIGN · {len(PROTOCOLS)} PROTOCOLOS</text>
  <text x="56" y="70" fill="{t['accent']}" font-family="{MONO}" font-size="14" letter-spacing="1.6">$ whoami --perfil {OWNER} --strict<tspan fill="{t['accent']}">▍<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>
  <text x="56" y="126" fill="url(#title)" font-family="{SANS}" font-size="46" font-weight="800">Matheus Rodrigues Satriano</text>
  <text x="56" y="164" fill="{t['body']}" font-family="{SANS}" font-size="20">Back-end · sistemas quant · IA local · cibersegurança aplicada</text>
  <text x="56" y="198" fill="{t['faint']}" font-family="{SANS}" font-size="14.5">{n_public} projetos públicos · {len(CATS)} frentes · {len(PROTOCOLS)} protocolos de governança · {n_langs} linguagens · docs pt-BR</text>
  {"".join(gov_svg)}
  {"".join(chip_svg)}
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{t['stroke']}"/>
<line x1="20" y1="1.2" x2="{W-20}" y2="1.2" stroke="{t['specular']}" stroke-opacity="{t['specular_op']}"/>
</svg>'''


def terminal_svg(t: dict[str, Any]) -> str:
    W = 1000
    green, blue, amber, pink, violet = "#34d399", "#67e8f9", "#fbbf24", "#f472b6", "#c4b5fd"
    lines = [
        ("$ ", "cat protocolos.txt", amber, "#e2e8f0"),
        ("› ", "Anti-Vibe Coding · Contratos primeiro · TDD com casos hostis · Zero Trust", green, "#f8fafc"),
        ("› ", "7 domínios: SaaS RLS · Web CSP/XSS · FinTech ACID · Quant/IA · Mobile MASVS · Desktop DPAPI · Luau", blue, "#e2e8f0"),
        ("$ ", "ls ecossistema/", amber, "#e2e8f0"),
        ("› ", "LHN Nexus (lhnnexus.com) · LHN Sovereign V90 (Bybit V5 + Risk Engine + IA local)", violet, "#e2e8f0"),
        ("› ", "BibleCinemaOS Studio Pro v1.11 (Windows · MCP · DPAPI · ES/EN/PT)", amber, "#e2e8f0"),
        ("› ", "CortaLive Pro (live → cortes 9:16 até 4K + Whisper local · em produção no Afiado Games)", pink, "#e2e8f0"),
        ("$ ", "echo $REGRA_DE_OURO", amber, "#e2e8f0"),
        ("› ", "Se o dado não precisa sair da máquina, o sistema nasce local — com contrato, teste e auditoria.", green, "#f8fafc"),
    ]
    total = 21.0
    H = 62 + len(lines) * 29 + 34
    out = [
        svg_open(W, H, "Terminal: " + " / ".join(l[1] for l in lines)),
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{t["term"]}" stroke="{t["stroke"]}"/>',
        f'<path d="M0.5 14.5a14 14 0 0 1 14-14h{W-29}a14 14 0 0 1 14 14v20.5h-{W-1}z" fill="{t["term_bar"]}"/>',
        '<circle cx="24" cy="18" r="5.5" fill="#ff5f57"/><circle cx="44" cy="18" r="5.5" fill="#febc2e"/>'
        '<circle cx="64" cy="18" r="5.5" fill="#28c840"/>',
        f'<text x="{W/2}" y="22" text-anchor="middle" fill="#94a3b8" font-family="{MONO}" font-size="12">'
        f"satriano@nexus: ~/engenharia --zero-trust</text>",
        "<defs>",
    ]
    starts, cur = [], 0.35
    for prompt, body, _, _ in lines:
        full = min(W - 60, len(prompt + body) * 8.9 + 28)
        dur = max(0.45, len(body) * 0.025)
        starts.append((cur, cur + dur, full))
        cur += dur + (0.55 if prompt == "$ " else 0.22)
    for i, (a, b, full) in enumerate(starts):
        out.append(
            f'<clipPath id="c{i}"><rect x="28" y="{48 + i*29}" width="{full:.0f}" height="26">'
            f'<animate attributeName="width" values="0;0;{full:.0f};{full:.0f}" '
            f'keyTimes="0;{a/total:.3f};{b/total:.3f};1" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>'
        )
    out.append("</defs>")
    for i, (prompt, body, pc, bc) in enumerate(lines):
        y = 66 + i * 29
        out.append(
            f'<g clip-path="url(#c{i})"><text x="32" y="{y}" font-family="{MONO}" font-size="13.8">'
            f'<tspan fill="{pc}" font-weight="700">{x(prompt)}</tspan><tspan fill="{bc}">{x(body)}</tspan></text></g>'
        )
    out.append(
        f'<rect x="32" y="{66 + len(lines)*29 - 15}" width="8.5" height="17" fill="{green}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>'
    )
    out.append("</svg>")
    return "\n".join(out)


def protocols_svg(t: dict[str, Any], theme: str) -> str:
    """Blueprint visual dos 7 protocolos de engenharia/cibersegurança + pipeline de 5 fases."""
    W, H = 1000, 560
    dark = theme == "dark"
    body: list[str] = []

    # Grade 4 + 3 dos 7 protocolos
    row1 = PROTOCOLS[:4]
    row2 = PROTOCOLS[4:7]

    def draw_proto_card(p: dict[str, Any], bx: float, by: float, bw: float, bh: float) -> str:
        c = p["color"] if dark else p["color_light"]
        lines = wrap(p["summary"], 11.2, bw - 28, 3)
        parts = [
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="13" fill="{t["panel"]}" stroke="{t["stroke"]}"/>',
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="13" fill="{c}" fill-opacity="{0.055 if dark else 0.04}"/>',
            f'<rect x="{bx:.1f}" y="{by + 16:.1f}" width="3.5" height="{bh - 32:.1f}" rx="2" fill="{c}"/>',
            f'<rect x="{bx + 14:.1f}" y="{by + 14:.1f}" width="28" height="28" rx="8" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-opacity="0.45"/>',
            icon(p["icon"], bx + 28, by + 28, 16, c),
            f'<text x="{bx + 50:.1f}" y="{by + 25:.1f}" fill="{c}" font-family="{MONO}" font-size="10.5" font-weight="700">{x(p["code"])}</text>',
            f'<text x="{bx + 50:.1f}" y="{by + 40:.1f}" fill="{t["faint"]}" font-family="{SANS}" font-size="10.5">{x(p["standard"])}</text>',
            f'<text x="{bx + 14:.1f}" y="{by + 64:.1f}" fill="{t["text"]}" font-family="{SANS}" font-size="14" font-weight="700">{x(p["short"])}</text>',
        ]
        for li, ln in enumerate(lines):
            parts.append(
                f'<text x="{bx + 14:.1f}" y="{by + 84 + li * 15.5:.1f}" fill="{t["body"]}" font-family="{SANS}" font-size="11.2">{x(ln)}</text>'
            )
        return "".join(parts)

    pad, gap = 24.0, 12.0
    bw1 = (W - 2 * pad - gap * 3) / 4
    for i, p in enumerate(row1):
        body.append(draw_proto_card(p, pad + i * (bw1 + gap), 84, bw1, 146))

    bw2 = (W - 2 * pad - gap * 2) / 3
    for i, p in enumerate(row2):
        body.append(draw_proto_card(p, pad + i * (bw2 + gap), 244, bw2, 142))

    # Faixa inferior: Pipeline Governado de 5 Fases
    py_box = 408.0
    body.append(
        f'<rect x="24" y="{py_box}" width="{W - 48}" height="128" rx="14" fill="{t["panel"]}" stroke="{t["accent"]}" stroke-opacity="0.35"/>'
        f'<text x="40" y="{py_box + 26}" fill="{t["accent"]}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">'
        f'PIPELINE GOVERNADO DE 5 FASES · ANTI-VIBE CODING · MEMORIAS/</text>'
    )
    phase_colors = [t["accent"], "#f43f5e" if dark else "#dc2626", t["accent2"], t["amber"], "#a78bfa" if dark else "#7c3aed"]
    pw = 166.0
    pgap = 22.0
    sx = 40.0
    for i, ph in enumerate(PIPELINE[:5]):
        px = sx + i * (pw + pgap)
        c = phase_colors[i % len(phase_colors)]
        body.append(
            f'<rect x="{px:.1f}" y="{py_box + 40}" width="{pw:.1f}" height="72" rx="10" fill="{t["bg0"]}" stroke="{c}" stroke-opacity="0.5"/>'
            f'<text x="{px + 12:.1f}" y="{py_box + 60}" fill="{c}" font-family="{MONO}" font-size="10.5" font-weight="700">FASE {x(ph["phase"])}</text>'
            f'<text x="{px + 12:.1f}" y="{py_box + 79}" fill="{t["text"]}" font-family="{SANS}" font-size="12" font-weight="700">{x(ph["title"])}</text>'
        )
        short_desc = wrap(ph["detail"], 9.8, pw - 22, 1)[0]
        body.append(
            f'<text x="{px + 12:.1f}" y="{py_box + 98}" fill="{t["muted"]}" font-family="{SANS}" font-size="9.8">{x(short_desc)}</text>'
        )
        if i < 4:
            ax = px + pw + pgap / 2
            body.append(
                f'<path d="M{ax - 4:.1f} {py_box + 71} l5 5 -5 5" fill="none" stroke="{c}" stroke-width="2" '
                f'stroke-linecap="round" stroke-linejoin="round"><animate attributeName="opacity" values="0.3;1;0.3" '
                f'dur="1.8s" begin="{i * 0.3:.1f}s" repeatCount="indefinite"/></path>'
            )

    return frame(
        t,
        W,
        H,
        "Protocolos de Engenharia, Cibersegurança & Governança",
        "7 domínios auditados · contratos antes de código · TDD com cenários hostis · zero segredos",
        "Protocolos de engenharia e cibersegurança em 7 domínios e pipeline governado de 5 fases",
        "\n".join(body),
        "shield",
    )


def biblecinema_svg(t: dict[str, Any], theme: str) -> str:
    """Arte de destaque do BibleCinemaOS Studio Pro v1.11.0."""
    W, H = 1000, 380
    dark = theme == "dark"
    gold = "#fbbf24" if dark else "#b45309"
    amber = "#f59e0b" if dark else "#d97706"
    cyan = t["accent"]
    emerald = t["accent2"]
    bg0, bg1, bg2 = ("#0d0a07", "#18120c", "#1f1810") if dark else ("#fffcf5", "#fef9eb", "#fef3c7")
    bc = DATA["biblecinema"]

    out = [
        svg_open(
            W,
            H,
            f"BibleCinemaOS Studio Pro {bc['version']}: estúdio desktop nativo para Windows com 8 mundos, Modo Simple, MCP, chaves cifradas no DPAPI e entrega 16:9, 9:16 e DaVinci Resolve.",
        ),
        f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg0}"/><stop offset="0.58" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
  <linearGradient id="tt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{gold}"/><stop offset="1" stop-color="{'#fde68a' if dark else '#92400e'}"/></linearGradient>
  <radialGradient id="halo" cx="0.82" cy="0.45" r="0.48"><stop offset="0" stop-color="{amber}" stop-opacity="{0.26 if dark else 0.16}"/><stop offset="1" stop-color="{amber}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{gold}" fill-opacity="0.22"/></pattern>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>''',
        '<g clip-path="url(#clip)">',
        f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.55"/>',
        f'<rect width="{W}" height="{H}" fill="url(#halo)"/>',
        # Selo
        f'<rect x="38" y="30" width="234" height="27" rx="13.5" fill="{amber}" fill-opacity="0.16" stroke="{gold}" stroke-opacity="0.65"/>',
        f'<circle cx="54" cy="43.5" r="4.2" fill="{gold}"><animate attributeName="opacity" values="1;0.3;1" dur="1.5s" repeatCount="indefinite"/></circle>',
        f'<text x="66" y="48" fill="{gold}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">NOVO · DEZ 2026 · {x(bc["version"])}</text>',
        # Título
        icon("clapper", 56, 98, 32, gold, 2.1),
        f'<text x="84" y="110" fill="url(#tt)" font-family="{SANS}" font-size="40" font-weight="900">BibleCinemaOS Studio Pro</text>',
        f'<text x="38" y="144" fill="{t["text"]}" font-family="{SANS}" font-size="17.5" font-weight="600">Estúdio desktop nativo para cinema bíblico — do roteiro ao DaVinci Resolve.</text>',
        f'<text x="38" y="168" fill="{t["muted"]}" font-family="{SANS}" font-size="13">Windows 10/11 · ES / EN / PT · 8 mundos + Modo Simple · servidor MCP integrado</text>',
    ]

    # 4 cartões de destaque técnico / segurança
    cards = [
        ("spark", "8 Mundos + Modo Simple", "História → proposta → filme", gold),
        ("chip", "IA Flexível & MCP", "MCP, Ollama ou chave grátis", cyan),
        ("shield", "Hardening Desktop", "DPAPI, anti-../, nosniff", emerald),
        ("film", "Entrega Profissional", "16:9 · 9:16 · OTIO · SHA-256", amber),
    ]
    cw, cgap, cy = 148, 12, 196
    for i, (ic, title, sub, col) in enumerate(cards):
        cx = 38 + i * (cw + cgap)
        out.append(
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="100" rx="13" fill="{t["panel"]}" fill-opacity="0.86" stroke="{col}" stroke-opacity="0.45"/>'
            f'<rect x="{cx + 12}" y="{cy + 12}" width="28" height="28" rx="8" fill="{col}" fill-opacity="0.14"/>'
            + icon(ic, cx + 26, cy + 26, 16, col)
            + f'<text x="{cx + 12}" y="{cy + 62}" fill="{t["text"]}" font-family="{SANS}" font-size="12" font-weight="700">{x(title)}</text>'
            + f'<text x="{cx + 12}" y="{cy + 80}" fill="{t["muted"]}" font-family="{SANS}" font-size="10.5">{x(sub)}</text>'
        )

    # Rodapé esquerdo
    out.append(
        f'<rect x="38" y="314" width="628" height="38" rx="11" fill="{t["panel"]}" fill-opacity="0.82" stroke="{t["stroke"]}"/>'
        f'<text x="54" y="337" fill="{t["body"]}" font-family="{MONO}" font-size="11.5">'
        f'Auditoria v1.10/v1.11: arranque 4x mais rápido (~13,8s → ~3,6s) · WCAG 4.5:1 · Manual 22 págs.</text>'
    )

    # Painel direito: Pipeline do Estúdio
    rx = 690
    out.append(
        f'<rect x="{rx}" y="30" width="276" height="322" rx="16" fill="{t["panel"]}" fill-opacity="0.92" stroke="{gold}" stroke-opacity="0.5"/>'
        f'<text x="{rx + 18}" y="58" fill="{gold}" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.2">PIPELINE DE PRODUÇÃO</text>'
    )
    stages = [
        ("01", "Scriptwriter & 8 Mundos", "roteiro + aprovação única", gold),
        ("02", "Stage 3D & Blender", "ferramentas livres integradas", cyan),
        ("03", "Cut, VFX & Sound", "trilha composta no PC", amber),
        ("04", "Deliver & Hardening", "16:9 · 9:16 · OTIO · SHA-256", emerald),
    ]
    for i, (num, st, sub, col) in enumerate(stages):
        sy = 74 + i * 54
        out.append(
            f'<rect x="{rx + 16}" y="{sy}" width="244" height="44" rx="10" fill="{t["bg0"]}" stroke="{col}" stroke-opacity="0.4"/>'
            f'<text x="{rx + 28}" y="{sy + 26}" fill="{col}" font-family="{MONO}" font-size="11" font-weight="700">{num}</text>'
            f'<text x="{rx + 54}" y="{sy + 20}" fill="{t["text"]}" font-family="{SANS}" font-size="12.5" font-weight="700">{x(st)}</text>'
            f'<text x="{rx + 54}" y="{sy + 35}" fill="{t["muted"]}" font-family="{SANS}" font-size="10.5">{x(sub)}</text>'
        )
    # Selos verificados no painel direito
    badges = [("DPAPI ✓", emerald), ("Anti-../ ✓", cyan), ("WCAG 4.5:1", gold)]
    bx = rx + 16
    for lbl, col in badges:
        bw = text_width(lbl, 10, True) + 16
        out.append(
            f'<rect x="{bx:.0f}" y="304" width="{bw:.0f}" height="24" rx="12" fill="{col}" fill-opacity="0.14" stroke="{col}" stroke-opacity="0.55"/>'
            f'<text x="{bx + bw/2:.1f}" y="320" text-anchor="middle" fill="{col}" font-family="{MONO}" font-size="10" font-weight="700">{x(lbl)}</text>'
        )
        bx += bw + 7

    out.append("</g>")
    out.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{gold}" stroke-opacity="0.45"/>')
    out.append("</svg>")
    return "\n".join(out)


def footer_svg(t: dict[str, Any]) -> str:
    W, H = 1200, 128

    def wave(amp: float, y0: float, period: float) -> str:
        pts = [f"M0 {H}", f"L0 {y0}"]
        xx = 0.0
        while xx <= W * 2 + period:
            pts.append(f"Q{xx + period/4:.0f} {y0 - amp} {xx + period/2:.0f} {y0} T{xx + period:.0f} {y0}")
            xx += period
        pts.append(f"L{W*2 + period:.0f} {H}Z")
        return " ".join(pts)

    cols = [t["accent"], t["accent2"], "#0891b2"]
    layers = []
    for i, (amp, y0, per, dur, op) in enumerate([(14, 56, 300, 16, 0.24), (10, 72, 240, 11, 0.42), (8, 90, 200, 8, 0.88)]):
        layers.append(
            f'<path d="{wave(amp, y0, per)}" fill="{cols[i]}" fill-opacity="{op}">'
            f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{per*2} 0" '
            f'dur="{dur}s" repeatCount="indefinite"/></path>'
        )
    return (
        svg_open(W, H, "")
        + f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs>'
        + f'<g clip-path="url(#c)">{"".join(layers)}</g>'
        + f'<text x="{W/2}" y="{H-14}" text-anchor="middle" fill="#ffffff" font-family="{MONO}" font-size="12" '
        + f'font-weight="600" letter-spacing="2.2">ZERO TRUST · CONTRATOS · TDD · LOCAL-FIRST · {OWNER.upper()}</text></svg>'
    )


# --------------------------------------------------------------------------- cards, faixas e navegação

def card_svg(t: dict[str, Any], p: dict[str, Any], theme: str) -> str:
    cat = CATS[p["cat"]]
    color = ccolor(cat, theme)
    W, H = 460, 204
    out = [
        svg_open(W, H, f'{p["title"]}: {p["summary"]}'),
        "<defs>",
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/>'
        f'<stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>',
        f'<radialGradient id="glow" cx="1" cy="0" r="0.9"><stop offset="0" stop-color="{color}" '
        f'stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>',
        f'<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" '
        f'fill="{color}" fill-opacity="0.32"/></pattern>',
        '<linearGradient id="fd" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.9"/>'
        '<stop offset="0.6" stop-color="#fff" stop-opacity="0"/></linearGradient>',
        f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask>',
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="url(#bg)" stroke="{t["stroke"]}"/>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="url(#glow)"/>',
        f'<line x1="14" y1="1.2" x2="{W-14}" y2="1.2" stroke="{t["specular"]}" stroke-opacity="{t["specular_op"]}"/>',
        f'<rect x="{W-200}" y="1" width="199" height="{H-2}" rx="14" fill="url(#dots)" mask="url(#m)"/>',
        f'<rect x="0" y="20" width="4" height="{H-40}" rx="2" fill="{color}"/>',
        f'<rect x="20" y="16" width="30" height="30" rx="8" fill="{color}" fill-opacity="0.14" stroke="{color}" '
        f'stroke-opacity="0.45"/>',
        icon(cat["icon"], 35, 31, 17, color),
        f'<text x="60" y="35" fill="{color}" font-family="{MONO}" font-size="10.5" font-weight="700" '
        f'letter-spacing="1.1">{x(cat["short"].upper())}</text>',
    ]
    pills = []
    if p.get("new"):
        pills.append(("NOVO", "#f43f5e" if theme == "dark" else "#dc2626"))
    if p.get("featured") and not p.get("new"):
        pills.append(("★ DESTAQUE", t["amber"]))
    if p.get("ci"):
        pills.append(("CI", t["accent2"]))
    if p.get("demo"):
        pills.append(("ONLINE", t["accent"]))
    if p.get("license"):
        pills.append((p["license"].upper(), t["muted"]))
    px = W - 18.0
    for label, c in pills:
        w = text_width(label, 9.5, True) + 14
        px -= w
        out.append(
            f'<rect x="{px:.1f}" y="21" width="{w:.1f}" height="19" rx="9.5" fill="{c}" fill-opacity="0.13" '
            f'stroke="{c}" stroke-opacity="0.55"/><text x="{px + w/2:.1f}" y="34" text-anchor="middle" '
            f'fill="{c}" font-family="{SANS}" font-size="9.5" font-weight="700">{x(label)}</text>'
        )
        px -= 6
    title_str = p["title"]
    if text_width(title_str, 18.5, True) > W - 44:
        title_str = title_str[: int((W - 44) / 10.5)] + "…"
    out.append(
        f'<text x="22" y="74" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="700">'
        f'{x(title_str)}</text>'
    )
    repo = f'{OWNER}/{p["name"]}'
    if text_width(repo, 11.5) > W - 44:
        repo = repo[: int((W - 44) / 6.6)] + "…"
    out.append(f'<text x="22" y="93" fill="{t["faint"]}" font-family="{MONO}" font-size="11.5">{x(repo)}</text>')
    for i, line in enumerate(wrap(p["summary"], 12.4, W - 44, 3)):
        out.append(
            f'<text x="22" y="{117 + i*17}" fill="{t["body"]}" font-family="{SANS}" font-size="12.4">'
            f"{x(line)}</text>"
        )
    lc = LANG_COLORS.get(p["lang"], "#94a3b8")
    out.append(f'<line x1="20" y1="{H-44}" x2="{W-20}" y2="{H-44}" stroke="{t["stroke"]}"/>')
    out.append(f'<circle cx="28" cy="{H-22}" r="5.5" fill="{lc}"/>')
    out.append(
        f'<text x="39" y="{H-18}" fill="{t["text2"]}" font-family="{SANS}" font-size="12" font-weight="600">'
        f'{x(p["lang"])}</text>'
    )
    sx = 39 + text_width(p["lang"], 12, True) + 14
    for s in p["stack"]:
        if s == p["lang"]:
            continue
        w = text_width(s, 10.5) + 14
        if sx + w > W - 16:
            break
        out.append(
            f'<rect x="{sx:.1f}" y="{H-33}" width="{w:.1f}" height="20" rx="6" fill="{t["pill"]}" '
            f'stroke="{t["stroke2"]}"/><text x="{sx + w/2:.1f}" y="{H-19}" text-anchor="middle" '
            f'fill="{t["muted"]}" font-family="{SANS}" font-size="10.5">{x(s)}</text>'
        )
        sx += w + 6
    out.append("</svg>")
    return "\n".join(out)


def section_svg(t: dict[str, Any], cat: dict[str, Any], theme: str) -> str:
    W, H = 1000, 112
    c = ccolor(cat, theme)
    n = cat_count(cat["id"])
    intro = wrap(cat["intro"], 12.5, W - 290, 2)
    return (
        svg_open(W, H, f'{cat["title"]}: {n} projetos')
        + f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c}" '
        f'stop-opacity="0.22"/><stop offset="0.65" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>'
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{t["bg0"]}" stroke="{t["stroke"]}"/>'
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="url(#g)"/>'
        f'<rect x="0" y="20" width="5" height="{H-40}" rx="2.5" fill="{c}"/>'
        f'<circle cx="56" cy="{H/2}" r="27" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-opacity="0.5"/>'
        + icon(cat["icon"], 56, H / 2, 26, c)
        + f'<text x="98" y="44" fill="{t["text"]}" font-family="{SANS}" font-size="23" font-weight="700">{x(cat["title"])}</text>'
        + "".join(
            f'<text x="98" y="{68 + i*17}" fill="{t["muted"]}" font-family="{SANS}" font-size="12.5">{x(l)}</text>'
            for i, l in enumerate(intro)
        )
        + f'<rect x="{W-152}" y="{H/2-17}" width="126" height="34" rx="17" fill="{c}" fill-opacity="0.14" '
        f'stroke="{c}" stroke-opacity="0.6"/><text x="{W-89}" y="{H/2+5}" text-anchor="middle" fill="{c}" '
        f'font-family="{SANS}" font-size="14" font-weight="700">{n} projeto{"s" if n > 1 else ""}</text></svg>'
    )


def nav_svg(t: dict[str, Any], title: str, sub: str, ico: str, c: str) -> str:
    W, H = 250, 104
    parts = sub.split()
    return (
        svg_open(W, H, f"{title}: {sub}")
        + f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}" '
        f'stop-opacity="0.2"/><stop offset="0.7" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>'
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{t["bg0"]}" stroke="{t["stroke"]}"/>'
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="url(#g)"/>'
        f'<rect x="0.5" y="{H-5}" width="{W-1}" height="4.5" rx="2" fill="{c}" fill-opacity="0.82"/>'
        f'<rect x="18" y="18" width="40" height="40" rx="12" fill="{c}" fill-opacity="0.15" stroke="{c}" '
        f'stroke-opacity="0.5"/>'
        + icon(ico, 38, 38, 22, c)
        + f'<text x="18" y="83" fill="{t["text"]}" font-family="{SANS}" font-size="15" font-weight="700">{x(title)}</text>'
        + f'<text x="70" y="36" fill="{c}" font-family="{SANS}" font-size="22" font-weight="800">{x(parts[0])}</text>'
        + f'<text x="70" y="52" fill="{t["muted"]}" font-family="{SANS}" font-size="11">{x(" ".join(parts[1:]))}</text>'
        + f'<text x="{W-22}" y="42" text-anchor="end" fill="{c}" font-family="{SANS}" font-size="20">→</text></svg>'
    )


# --------------------------------------------------------------------------- gráficos

def overview_svg(t: dict[str, Any], stats: list[tuple[str, str, str, str]]) -> str:
    W, H = 1000, 178
    n, gap, pad = len(stats), 14, 24
    tw = (W - 2 * pad - gap * (n - 1)) / n
    body = []
    for i, (val, label, color, ico) in enumerate(stats):
        tx = pad + i * (tw + gap)
        body.append(
            f'<rect x="{tx:.1f}" y="84" width="{tw:.1f}" height="72" rx="12" fill="{t["panel"]}" '
            f'stroke="{t["stroke"]}"/><rect x="{tx:.1f}" y="84" width="4" height="72" rx="2" fill="{color}"/>'
        )
        body.append(icon(ico, tx + tw - 22, 104, 16, color, 2.2))
        body.append(
            f'<text x="{tx+18:.1f}" y="120" fill="{color}" font-family="{SANS}" font-size="27" '
            f'font-weight="800">{x(val)}</text>'
        )
        body.append(
            f'<text x="{tx+18:.1f}" y="141" fill="{t["muted"]}" font-family="{SANS}" font-size="11.5">{x(label)}</text>'
        )
    label = "; ".join(f"{v} {l}" for v, l, _, _ in stats)
    return frame(
        t,
        W,
        H,
        "Em números",
        f"Retrato dos repositórios públicos e governança em {fmt_date(DATA['updated'])}",
        label,
        "\n".join(body),
        "chart",
    )


def bars_svg(
    t: dict[str, Any],
    title: str,
    subtitle: str,
    rows: list[tuple[str, int, str, str | None]],
    label_w: int,
    ico: str,
) -> str:
    W, row_h = 1000, 36
    H = 96 + row_h * len(rows) + 12
    mx = max(v for _, v, _, _ in rows)
    bar_max = W - label_w - 80
    body = []
    for i, (name, v, c, ic) in enumerate(rows):
        y = 94 + i * row_h
        w = max(bar_max * v / mx, 8)
        tx = 28
        if ic:
            body.append(icon(ic, 38, y + 12, 16, c))
            tx = 56
        body.append(f'<text x="{tx}" y="{y+17}" fill="{t["text2"]}" font-family="{SANS}" font-size="13.5">{x(name)}</text>')
        body.append(f'<rect x="{label_w}" y="{y+2}" width="{bar_max}" height="20" rx="10" fill="{t["track"]}"/>')
        body.append(f'<rect x="{label_w}" y="{y+2}" width="{w:.1f}" height="20" rx="10" fill="{c}"/>')
        body.append(
            f'<text x="{label_w + w + 10:.1f}" y="{y+17}" fill="{t["text"]}" font-family="{SANS}" '
            f'font-size="13" font-weight="700">{v}</text>'
        )
    label = f"{title}: " + ", ".join(f"{n} {v}" for n, v, _, _ in rows)
    return frame(t, W, H, title, subtitle, label, "\n".join(body), ico)


def timeline_svg(t: dict[str, Any], theme: str) -> str:
    by_month: dict[str, list[dict[str, Any]]] = {}
    for p in PROJECTS:
        by_month.setdefault(p["created"][:7], []).append(p)
    keys = sorted(by_month)
    W, H, pad, axis_y = 1000, 316, 86, 160
    step = (W - 2 * pad) / max(len(keys) - 1, 1)
    body = [
        f'<line x1="{pad-24}" y1="{axis_y}" x2="{W-pad+24}" y2="{axis_y}" stroke="{t["stroke2"]}" stroke-width="2" '
        f'stroke-dasharray="2 6" stroke-linecap="round"/>'
    ]
    for i, k in enumerate(keys):
        cx = pad + i * step
        items = sorted(by_month[k], key=lambda p: list(CATS).index(p["cat"]))
        y, m = k.split("-")
        body.append(
            f'<circle cx="{cx:.1f}" cy="{axis_y}" r="8.5" fill="{t["bg0"]}" stroke="{t["accent"]}" stroke-width="2.8"/>'
            f'<circle cx="{cx:.1f}" cy="{axis_y}" r="3.2" fill="{t["accent"]}"/>'
        )
        body.append(
            f'<text x="{cx:.1f}" y="{axis_y-22}" text-anchor="middle" fill="{t["text"]}" font-family="{SANS}" '
            f'font-size="13" font-weight="700">{MONTHS[int(m)-1]} {y}</text>'
        )
        tag = f'+{len(items)} repo{"s" if len(items) > 1 else ""}'
        tw = text_width(tag, 11, True) + 14
        body.append(
            f'<rect x="{cx - tw/2:.1f}" y="{axis_y-62}" width="{tw:.1f}" height="20" rx="10" fill="{t["accent"]}" '
            f'fill-opacity="0.14"/><text x="{cx:.1f}" y="{axis_y-48}" text-anchor="middle" fill="{t["accent"]}" '
            f'font-family="{SANS}" font-size="11" font-weight="700">{tag}</text>'
        )
        per_row = 8
        for j, p in enumerate(items):
            r_, c_ = divmod(j, per_row)
            n_in_row = min(per_row, len(items) - r_ * per_row)
            dx = cx - (n_in_row - 1) * 6.5 + c_ * 13
            body.append(f'<circle cx="{dx:.1f}" cy="{axis_y + 28 + r_*13}" r="4.5" fill="{ccolor(CATS[p["cat"]], theme)}"/>')
        base = axis_y + 28 + ((len(items) - 1) // per_row) * 13 + 24
        for li, line in enumerate(wrap(MILESTONES.get(k, ""), 10.8, max(step - 6, 90), 2)):
            body.append(
                f'<text x="{cx:.1f}" y="{base + li*14}" text-anchor="middle" fill="{t["muted"]}" '
                f'font-family="{SANS}" font-size="10.8">{x(line)}</text>'
            )
    lx = 28.0
    for c in CATS.values():
        body.append(
            f'<circle cx="{lx+5:.1f}" cy="{H-22}" r="4.8" fill="{ccolor(c, theme)}"/>'
            f'<text x="{lx+14:.1f}" y="{H-18}" fill="{t["muted"]}" font-family="{SANS}" font-size="11">{x(c["short"])}</text>'
        )
        lx += text_width(c["short"], 11) + 32
    label = "Linha do tempo: " + "; ".join(f"{k}: {len(by_month[k])} repositórios" for k in keys)
    return frame(
        t,
        W,
        H,
        "Linha do tempo",
        "Quando cada repositório público nasceu (um ponto por projeto, cor = frente)",
        label,
        "\n".join(body),
        "star",
    )


# --------------------------------------------------------------------------- diagramas

def box(t: dict[str, Any], bx: float, by: float, w: float, h: float, title: str, sub: str, c: str, ico: str) -> str:
    return (
        f'<rect x="{bx}" y="{by}" width="{w}" height="{h}" rx="12" fill="{t["panel"]}" stroke="{c}" '
        f'stroke-opacity="0.65" stroke-width="1.5"/>'
        f'<rect x="{bx}" y="{by}" width="{w}" height="{h}" rx="12" fill="{c}" fill-opacity="0.07"/>'
        + icon(ico, bx + 24, by + h / 2, 18, c)
        + f'<text x="{bx+44}" y="{by + h/2 - 3}" fill="{t["text"]}" font-family="{SANS}" font-size="13.5" '
        f'font-weight="700">{x(title)}</text>'
        f'<text x="{bx+44}" y="{by + h/2 + 14}" fill="{t["muted"]}" font-family="{SANS}" font-size="11">{x(sub)}</text>'
    )


def flow(x1: float, y1: float, x2: float, y2: float, c: str, dash: bool = True, dur: float = 1.2) -> str:
    mx = (x1 + x2) / 2
    d = f"M{x1} {y1} C{mx} {y1} {mx} {y2} {x2} {y2}"
    anim = (
        f'<animate attributeName="stroke-dashoffset" from="20" to="0" dur="{dur}s" repeatCount="indefinite"/>'
        if dash
        else ""
    )
    return (
        f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="0.22" stroke-width="5"/>'
        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="6 4">{anim}</path>'
        f'<circle cx="{x2}" cy="{y2}" r="3.5" fill="{c}"/>'
    )


def cortalive_svg(t: dict[str, Any], theme: str) -> str:
    """Arte de destaque do CortaLive: fluxo de corte + celular com o corte vertical."""
    W, H = 1000, 430
    dark = theme == "dark"
    pink = "#f472b6" if dark else "#db2777"
    amber = "#fbbf24" if dark else "#d97706"
    red = "#f43f5e" if dark else "#dc2626"
    bg0, bg1, bg2 = ("#12081a", "#190d23", "#280f20") if dark else ("#fff7fb", "#fdf2f8", "#ffedd5")
    out = [
        svg_open(
            W,
            H,
            "CortaLive: transforma vídeos e lives em cortes verticais com legenda e IA. "
            "Fluxo: vídeo ou live, picos de áudio, transcrição local com Whisper, IA dá nota de 0 a 10, "
            "corte vertical 1080x1920. Básico grátis e MIT; Pro grava lives e publica sozinho.",
        ),
        f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg0}"/><stop offset="0.6" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
  <linearGradient id="tt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{pink}"/><stop offset="1" stop-color="{amber}"/></linearGradient>
  <radialGradient id="halo" cx="0.8" cy="0.5" r="0.45"><stop offset="0" stop-color="{pink}" stop-opacity="{0.35 if dark else 0.25}"/><stop offset="1" stop-color="{pink}" stop-opacity="0"/></radialGradient>
  <linearGradient id="game" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset="1" stop-color="#7c3aed"/></linearGradient>
  <linearGradient id="cam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#334155"/><stop offset="1" stop-color="#0f172a"/></linearGradient>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{pink}" fill-opacity="0.22"/></pattern>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="scr"><rect x="702" y="44" width="212" height="352" rx="22"/></clipPath>
</defs>''',
        '<g clip-path="url(#clip)">',
        f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.6"/>',
        f'<rect width="{W}" height="{H}" fill="url(#halo)"/>',
    ]
    out.append(
        f'<rect x="40" y="34" width="214" height="28" rx="14" fill="{red}" fill-opacity="0.14" stroke="{red}" '
        f'stroke-opacity="0.6"/><circle cx="56" cy="48" r="4.5" fill="{red}"><animate attributeName="opacity" '
        f'values="1;0.25;1" dur="1.4s" repeatCount="indefinite"/></circle>'
        f'<text x="68" y="53" fill="{red}" font-family="{MONO}" font-size="11.5" font-weight="800" '
        f'letter-spacing="1.2">EM PRODUÇÃO · DESDE NOV 2026</text>'
    )
    out.append(icon("scissors", 62, 104, 34, pink, 2.2))
    out.append(f'<text x="90" y="118" fill="url(#tt)" font-family="{SANS}" font-size="50" font-weight="900">CortaLive</text>')
    out.append(
        f'<text x="40" y="156" fill="{t["text"]}" font-family="{SANS}" font-size="19" font-weight="600">'
        f"Vídeos e lives viram cortes verticais com legenda e IA.</text>"
    )
    out.append(
        f'<text x="40" y="180" fill="{t["muted"]}" font-family="{SANS}" font-size="13.5">'
        f"Prontos para TikTok, YouTube Shorts e Instagram Reels · Whisper local no PC</text>"
    )
    steps = [
        ("film", "Vídeo ou", "live gravada"),
        ("wave", "Picos de", "áudio + chat"),
        ("captions", "Whisper", "no seu PC"),
        ("spark", "IA dá nota", "de 0 a 10"),
        ("phone", "Corte 9:16", "até 4K"),
    ]
    bw, gap, sx, sy = 92, 15, 40, 206
    for i, (ic, l1, l2) in enumerate(steps):
        bx = sx + i * (bw + gap)
        out.append(
            f'<rect x="{bx}" y="{sy}" width="{bw}" height="98" rx="14" fill="{t["panel"]}" fill-opacity="0.84" '
            f'stroke="{pink}" stroke-opacity="0.45"/>'
        )
        out.append(f'<circle cx="{bx + bw/2}" cy="{sy + 30}" r="18" fill="{pink}" fill-opacity="0.14"/>' + icon(ic, bx + bw / 2, sy + 30, 20, pink))
        out.append(
            f'<text x="{bx + bw/2}" y="{sy + 68}" text-anchor="middle" fill="{t["text"]}" font-family="{SANS}" '
            f'font-size="12" font-weight="700">{x(l1)}</text><text x="{bx + bw/2}" y="{sy + 84}" '
            f'text-anchor="middle" fill="{t["muted"]}" font-family="{SANS}" font-size="11">{x(l2)}</text>'
        )
        out.append(
            f'<text x="{bx + 10}" y="{sy + 17}" fill="{pink}" font-family="{MONO}" font-size="10" '
            f'font-weight="700" opacity="0.8">0{i+1}</text>'
        )
        if i < len(steps) - 1:
            ax = bx + bw + gap / 2
            out.append(
                f'<path d="M{ax-3} {sy+44} l5 5 -5 5" fill="none" stroke="{pink}" stroke-width="2" '
                f'stroke-linecap="round" stroke-linejoin="round"><animate attributeName="opacity" '
                f'values="0.3;1;0.3" dur="1.5s" begin="{i*0.3}s" repeatCount="indefinite"/></path>'
            )
    plans = [
        ("Básico", "grátis · código aberto (MIT)", "corta vídeos e lives que você já tem", t["accent2"]),
        ("Pro", f'{DATA["cortalive"]["price"]} · até 4K', "grava lives, lê o chat e publica sozinho", amber),
    ]
    for i, (name, tag, desc, c) in enumerate(plans):
        px = 40 + i * 268
        out.append(
            f'<rect x="{px}" y="324" width="256" height="70" rx="14" fill="{t["panel"]}" fill-opacity="0.88" '
            f'stroke="{c}" stroke-opacity="0.6"/><rect x="{px}" y="324" width="5" height="70" rx="2.5" fill="{c}"/>'
            f'<text x="{px+20}" y="350" fill="{c}" font-family="{SANS}" font-size="16" font-weight="800">{name}</text>'
            f'<text x="{px+20 + text_width(name, 16, True) + 10:.0f}" y="350" fill="{t["muted"]}" '
            f'font-family="{SANS}" font-size="11.5">{x(tag)}</text>'
            f'<text x="{px+20}" y="374" fill="{t["body"]}" font-family="{SANS}" font-size="12.5">{x(desc)}</text>'
        )
    out.append(
        f'<rect x="692" y="34" width="232" height="372" rx="32" fill="#0b0b10" stroke="{pink}" '
        f'stroke-opacity="0.55" stroke-width="2"/>'
    )
    out.append('<g clip-path="url(#scr)">')
    out.append(
        '<rect x="702" y="44" width="212" height="150" fill="url(#cam)"/>'
        '<circle cx="808" cy="112" r="26" fill="#94a3b8"/><ellipse cx="808" cy="186" rx="52" ry="38" fill="#94a3b8"/>'
        '<circle cx="799" cy="108" r="3" fill="#0f172a"/><circle cx="817" cy="108" r="3" fill="#0f172a"/>'
        '<ellipse cx="808" cy="124" rx="7" ry="5" fill="#0f172a"><animate attributeName="ry" values="5;8;5" '
        'dur="1.2s" repeatCount="indefinite"/></ellipse>'
    )
    out.append(
        '<rect x="702" y="194" width="212" height="202" fill="url(#game)"/>'
        '<polygon points="702,330 750,280 790,312 840,262 914,326 914,396 702,396" fill="#312e81" opacity="0.9"/>'
        '<polygon points="702,360 770,322 830,352 880,330 914,346 914,396 702,396" fill="#1e1b4b"/>'
        f'<circle cx="850" cy="300" r="16" fill="{amber}" opacity="0.9"><animate attributeName="r" values="10;24;10" '
        f'dur="1.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.95;0.2;0.95" dur="1.6s" '
        f'repeatCount="indefinite"/></circle>'
    )
    out.append(
        '<rect x="716" y="58" width="184" height="26" rx="6" fill="#000" fill-opacity="0.55"/>'
        f'<text x="808" y="76" text-anchor="middle" fill="#fff" font-family="{SANS}" font-size="12.5" '
        f'font-weight="900" letter-spacing="0.5">ELE NÃO ACREDITOU</text>'
    )
    words = [("QUE", 731), ("JOGADA", 791), ("INSANA", 866)]
    for i, (w_, wx) in enumerate(words):
        vals = ";".join("#fde047" if j == i else "#ffffff" for j in range(3)) + ";" + ("#fde047" if i == 0 else "#ffffff")
        out.append(
            f'<text x="{wx}" y="236" text-anchor="middle" fill="#ffffff" stroke="#000" stroke-width="3" '
            f'paint-order="stroke" font-family="{SANS}" font-size="15" font-weight="900">{w_}'
            f'<animate attributeName="fill" values="{vals}" dur="2.4s" calcMode="discrete" '
            f'repeatCount="indefinite"/></text>'
        )
    out.append(
        f'<path d="M896 300c-4-5-12-1-9 5l9 8 9-8c3-6-5-10-9-5z" fill="{red}"><animateTransform '
        f'attributeName="transform" type="translate" values="0 10;0 -40" dur="2.2s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="1;0" dur="2.2s" repeatCount="indefinite"/></path>'
    )
    out.append(
        '<rect x="716" y="380" width="184" height="4" rx="2" fill="#ffffff" fill-opacity="0.25"/>'
        f'<rect x="716" y="380" width="120" height="4" rx="2" fill="{pink}"><animate attributeName="width" '
        f'values="0;184" dur="6s" repeatCount="indefinite"/></rect>'
    )
    out.append("</g>")
    out.append('<rect x="776" y="38" width="64" height="10" rx="5" fill="#0b0b10"/>')
    for i, (lbl, c) in enumerate([("9:16", pink), ("legenda", amber), ("capa + post", t["accent"])]):
        ty = 120 + i * 48
        w_ = text_width(lbl, 11.5, True) + 22
        out.append(
            f'<rect x="{678 - w_:.0f}" y="{ty}" width="{w_:.0f}" height="26" rx="13" fill="{t["panel"]}" '
            f'stroke="{c}" stroke-opacity="0.7"/><text x="{678 - w_/2:.0f}" y="{ty+17}" text-anchor="middle" '
            f'fill="{c}" font-family="{SANS}" font-size="11.5" font-weight="700">{x(lbl)}</text>'
        )
    out.append("</g>")
    out.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{pink}" stroke-opacity="0.45"/>')
    out.append("</svg>")
    return "\n".join(out)


def lhn_svg(t: dict[str, Any], theme: str) -> str:
    """Arquitetura em 5 camadas do LHN Sovereign V90 com Risk Engine Gatekeeper."""
    W, H = 1000, 428
    q = ccolor(CATS["quant"], theme)
    a = ccolor(CATS["ai"], theme)
    inf = ccolor(CATS["infra"], theme)
    amber = t["amber"]
    red = "#f43f5e" if theme == "dark" else "#dc2626"
    body = []
    # Operador (esquerda)
    body.append(box(t, 28, 108, 206, 62, "Painel Next.js", "porta 9090 · operação", q, "chart"))
    body.append(box(t, 28, 206, 206, 62, "LHN Mirror", "Android · biometria local", q, "phone"))
    body.append(box(t, 28, 304, 206, 58, "Kill-Switch CLI", "cancelamento imediato", red, "lock"))

    # Core FastAPI + Gatekeeper central
    body.append(
        f'<rect x="330" y="96" width="270" height="266" rx="18" fill="{q}" fill-opacity="0.08" stroke="{q}" stroke-width="1.8"/>'
        + icon("server", 465, 130, 26, q)
        + f'<text x="465" y="164" text-anchor="middle" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="800">Core FastAPI :9002</text>'
        + f'<text x="465" y="184" text-anchor="middle" fill="{t["muted"]}" font-family="{SANS}" font-size="11.5">orquestração · replay · backfill · labeler</text>'
        # Gatekeeper interno destacado
        + f'<rect x="350" y="206" width="230" height="134" rx="13" fill="{t["panel"]}" stroke="{red}" stroke-opacity="0.72" stroke-width="1.6"/>'
        + f'<rect x="350" y="206" width="230" height="134" rx="13" fill="{red}" fill-opacity="0.07"/>'
        + icon("shield", 374, 232, 18, red)
        + f'<text x="392" y="236" fill="{red}" font-family="{MONO}" font-size="11" font-weight="700">GATEKEEPER OBRIGATÓRIO</text>'
        + f'<text x="366" y="262" fill="{t["text"]}" font-family="{SANS}" font-size="14" font-weight="700">Risk Engine &amp; Guardrails</text>'
        + f'<text x="366" y="282" fill="{t["muted"]}" font-family="{SANS}" font-size="11">• drawdown diário &amp; margem</text>'
        + f'<text x="366" y="299" fill="{t["muted"]}" font-family="{SANS}" font-size="11">• schema + trava Fat-Finger</text>'
        + f'<text x="366" y="316" fill="{t["muted"]}" font-family="{SANS}" font-size="11">• heartbeat &amp; cancel-on-disconnect</text>'
    )

    # 4 camadas externas (direita)
    right = [
        ("01 · Bybit V5 Edge", "REST + WS · sem saque", amber, "chart", 92),
        ("02 · IA Local", "Keras / TF · zero leak", a, "chip", 168),
        ("04 · OMS / Execução", "ordens idempotentes", t["accent2"], "layers", 244),
        ("05 · Workspace Local", "auditoria & reconciliação", inf, "server", 320),
    ]
    for title, sub, c, ic, by in right:
        body.append(box(t, 710, by, 260, 58, title, sub, c, ic))
        body.append(flow(600, 228, 710, by + 29, c))

    body.append(flow(234, 139, 330, 174, q))
    body.append(flow(234, 237, 330, 228, q))
    body.append(flow(234, 333, 330, 286, red))

    body.append(
        f'<text x="28" y="40" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="700">'
        f"Arquitetura em 5 Camadas · LHN Sovereign V90</text>"
        f'<text x="28" y="62" fill="{t["faint"]}" font-family="{SANS}" font-size="12.5">'
        f"A IA sugere sinais; o Risk Engine determinístico valida limites, exposição e schema antes de qualquer ordem.</text>"
    )
    body.append(
        f'<text x="28" y="{H-18}" fill="{t["faint"]}" font-family="{MONO}" font-size="11">'
        f"zero look-ahead bias · API keys sem permissão de saque · auditoria local · PolyForm Noncommercial</text>"
    )
    label = (
        "Arquitetura em 5 camadas do LHN Sovereign V90: Painel Next.js, LHN Mirror e Kill-Switch "
        "conectam ao Core FastAPI com Risk Engine Gatekeeper obrigatório, integrando Bybit V5, IA local, OMS e Workspace."
    )
    return svg_open(W, H, label) + panel_bg(t, W, H) + "".join(body) + "</svg>"


def nexus_svg(t: dict[str, Any], theme: str) -> str:
    """Ecossistema LHN Nexus: o site lhnnexus.com e as quatro frentes de produto."""
    W, H = 1000, 420
    dark = theme == "dark"
    gold = "#fbbf24" if dark else "#b45309"
    cyan = "#38bdf8" if dark else "#0284c7"
    violet = "#a78bfa" if dark else "#7c3aed"
    pink = "#f472b6" if dark else "#db2777"
    hub = "#2dd4bf" if dark else "#0d9488"
    body = [
        f'<defs><radialGradient id="nh" cx="0.5" cy="0.52" r="0.42"><stop offset="0" stop-color="{hub}" '
        f'stop-opacity="{0.20 if dark else 0.12}"/><stop offset="1" stop-color="{hub}" stop-opacity="0"/>'
        f'</radialGradient></defs><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#nh)"/>'
    ]
    body.append(
        f'<text x="30" y="42" fill="{t["text"]}" font-family="{SANS}" font-size="19" font-weight="700">'
        f"Ecossistema LHN Nexus</text>"
        f'<text x="30" y="64" fill="{t["faint"]}" font-family="{SANS}" font-size="12.5">'
        f"Um portal, quatro frentes: institucional, mercado, CRM e criação de conteúdo — modo vitrine fail-closed.</text>"
    )
    body.append(
        f'<rect x="370" y="140" width="260" height="150" rx="18" fill="{t["panel"]}" stroke="{hub}" '
        f'stroke-width="2"/><rect x="370" y="140" width="260" height="150" rx="18" fill="{hub}" fill-opacity="0.08"/>'
        + icon("cube", 500, 176, 30, hub)
        + f'<text x="500" y="218" text-anchor="middle" fill="{t["text"]}" font-family="{SANS}" font-size="21" '
        f'font-weight="800">LHN Nexus</text>'
        f'<text x="500" y="240" text-anchor="middle" fill="{hub}" font-family="{MONO}" font-size="13">lhnnexus.com</text>'
        f'<text x="500" y="266" text-anchor="middle" fill="{t["muted"]}" font-family="{SANS}" font-size="11.5">'
        f"Next.js 15 · React 19 · CSP · 9 idiomas</text>"
    )
    left = [
        ("LHN Holding", "visão do grupo e governança", gold, "briefcase", 110),
        ("LHN Finance", "mesa analítica e simuladores", cyan, "chart", 250),
    ]
    right = [
        ("Nexus CRM", "pipeline e agentes comerciais", violet, "list", 110),
        ("CortaLive Pro", "cortes verticais com IA", pink, "scissors", 250),
    ]
    for title, sub, col, ic, by in left:
        body.append(box(t, 30, by, 240, 62, title, sub, col, ic))
        body.append(flow(370, 215, 270, by + 31, col))
    for title, sub, col, ic, by in right:
        body.append(box(t, 730, by, 240, 62, title, sub, col, ic))
        body.append(flow(630, 215, 730, by + 31, col))
    body.append(
        f'<rect x="320" y="322" width="360" height="30" rx="15" fill="{t["pill"]}" stroke="{hub}" stroke-opacity="0.6"/>'
        f'<circle cx="340" cy="337" r="4.5" fill="{hub}"><animate attributeName="opacity" values="1;0.25;1" '
        f'dur="2s" repeatCount="indefinite"/></circle>'
        f'<text x="508" y="342" text-anchor="middle" fill="{t["text2"]}" font-family="{SANS}" font-size="12.5" '
        f'font-weight="600">Lançamento oficial: 15 fev 2027 · 00h (Brasília)</text>'
    )
    body.append(
        f'<text x="30" y="{H-22}" fill="{t["faint"]}" font-family="{SANS}" font-size="11.5">'
        f"Vitrine pública em modo seguro fail-closed: headers restritivos, dados ilustrativos identificados e liberação no servidor.</text>"
    )
    label = (
        "Ecossistema LHN Nexus: o portal lhnnexus.com reúne LHN Holding, LHN Finance, Nexus CRM e CortaLive Pro; "
        "lançamento oficial em 15 de fevereiro de 2027"
    )
    return svg_open(W, H, label) + panel_bg(t, W, H) + "".join(body) + "</svg>"


def short_title(p: dict[str, Any]) -> str:
    s = p["title"].split(":")[0]
    return s if len(s) <= 25 else s[:24] + "…"


def constellation_svg(t: dict[str, Any], theme: str) -> str:
    W, H = 1000, 940
    cx, cy, R_hub, R_node = 500, 478, 150, 262
    cats = list(CATS.values())
    slots = len(PROJECTS) + len(cats)
    step = 2 * math.pi / slots
    body = [
        f'<circle cx="{cx}" cy="{cy}" r="{R_node}" fill="none" stroke="{t["stroke2"]}" stroke-dasharray="2 8"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{R_hub}" fill="none" stroke="{t["stroke"]}" stroke-dasharray="3 7"/>',
    ]
    hubs, slot = [], 0.5
    for cat in cats:
        c = ccolor(cat, theme)
        items = [p for p in PROJECTS if p["cat"] == cat["id"]]
        angs = [-math.pi / 2 + (slot + j) * step for j in range(len(items))]
        slot += len(items) + 1
        ha = sum(angs) / len(angs)
        hx, hy = cx + R_hub * math.cos(ha), cy + R_hub * math.sin(ha)
        hubs.append((cat, c, hx, hy))
        a0, a1 = angs[0] - step * 0.45, angs[-1] + step * 0.45
        ra = R_node + 2
        large = 1 if a1 - a0 > math.pi else 0
        body.append(
            f'<path d="M{cx + ra*math.cos(a0):.1f} {cy + ra*math.sin(a0):.1f} A{ra} {ra} 0 {large} 1 '
            f'{cx + ra*math.cos(a1):.1f} {cy + ra*math.sin(a1):.1f}" fill="none" stroke="{c}" '
            f'stroke-width="4" stroke-linecap="round" stroke-opacity="0.55"/>'
        )
        body.append(
            f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{c}" stroke-opacity="0.45" '
            f'stroke-width="1.5" stroke-dasharray="4 5"/>'
        )
        for p, a in zip(items, angs):
            px, py = cx + R_node * math.cos(a), cy + R_node * math.sin(a)
            mx, my = cx + (R_hub + 50) * math.cos(a), cy + (R_hub + 50) * math.sin(a)
            body.append(
                f'<path d="M{hx:.1f} {hy:.1f} Q{mx:.1f} {my:.1f} {px:.1f} {py:.1f}" fill="none" stroke="{c}" '
                f'stroke-opacity="0.35"/>'
            )
            feat = p.get("featured")
            if feat:
                body.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="{c}" fill-opacity="0.18"/>')
            body.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{6 if feat else 4.5}" fill="{c}" '
                f'stroke="{t["bg0"]}" stroke-width="1.5"/>'
            )
            deg = math.degrees(a)
            right = math.cos(a) >= 0
            lr = R_node + 16
            lx, ly = cx + lr * math.cos(a), cy + lr * math.sin(a)
            rot = deg if right else deg + 180
            body.append(
                f'<text x="{lx:.1f}" y="{ly:.1f}" transform="rotate({rot:.1f} {lx:.1f} {ly:.1f})" '
                f'text-anchor="{"start" if right else "end"}" dominant-baseline="central" '
                f'fill="{t["text2"] if feat else t["muted"]}" font-family="{SANS}" font-size="11.2" '
                f'font-weight="{700 if feat else 400}">{x(short_title(p))}</text>'
            )
    for cat, c, hx, hy in hubs:
        body.append(
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="25" fill="{t["bg0"]}" stroke="{c}" stroke-width="2"/>'
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="25" fill="{c}" fill-opacity="0.15"/>'
            + icon(cat["icon"], hx, hy, 22, c)
        )
    q = ccolor(CATS["quant"], theme)
    body.append(
        f'<circle cx="{cx}" cy="{cy}" r="64" fill="{q}" fill-opacity="0.08"><animate attributeName="r" '
        f'values="58;72;58" dur="4s" repeatCount="indefinite"/></circle>'
        f'<circle cx="{cx}" cy="{cy}" r="50" fill="{t["bg0"]}" stroke="{q}" stroke-width="2.5"/>'
        f'<text x="{cx}" y="{cy-4}" text-anchor="middle" fill="{t["text"]}" font-family="{SANS}" font-size="18" '
        f'font-weight="800">LHN</text><text x="{cx}" y="{cy+14}" text-anchor="middle" fill="{q}" '
        f'font-family="{SANS}" font-size="10.5" font-weight="700">SOVEREIGN V90</text>'
    )
    lx = 28.0
    for cat in cats:
        c = ccolor(cat, theme)
        body.append(
            icon(cat["icon"], lx + 8, H - 26, 14, c)
            + f'<text x="{lx+20:.1f}" y="{H-22}" fill="{t["muted"]}" font-family="{SANS}" font-size="11.5">'
            f'{x(cat["short"])} ({cat_count(cat["id"])})</text>'
        )
        lx += text_width(f'{cat["short"]} (00)', 11.5) + 38
    head = (
        f'<text x="28" y="40" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="700">'
        f'Constelação de projetos</text><text x="28" y="62" fill="{t["faint"]}" font-family="{SANS}" '
        f'font-size="12.5">{len(PROJECTS)} repositórios públicos em {len(CATS)} frentes, em órbita do LHN · '
        f"nomes em destaque = projetos recomendados</text>"
    )
    return (
        svg_open(W, H, f"Constelação dos {len(PROJECTS)} repositórios públicos por frente")
        + panel_bg(t, W, H)
        + head
        + "".join(body)
        + "</svg>"
    )


# --------------------------------------------------------------------------- README

def pic(path: str, alt: str, width: str = "100%") -> str:
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/{path}" />'
        f'<source media="(prefers-color-scheme: light)" srcset="assets/light/{path}" />'
        f'<img src="assets/dark/{path}" alt="{x(alt)}" width="{width}" /></picture>'
    )


def card_pic(p: dict[str, Any]) -> str:
    return pic(f"cards/{p['name']}.svg", p["title"] + ": " + p["summary"])


def _esc(s: str) -> str:
    return quote(s.replace("-", "--").replace("_", "__"), safe="")


def shield(label: str, message: str | None, color: str, style: str = "flat-square") -> str:
    path = _esc(label) if message is None else f"{_esc(label)}-{_esc(message)}"
    return f"https://img.shields.io/badge/{path}-{color.lstrip('#')}?style={style}"


def repo_links(p: dict[str, Any]) -> str:
    url = validate_url(f"{GH}/{p['name']}")
    links = [f'<a href="{url}">📂 Código</a>', f'<a href="{url}#readme">📖 README</a>']
    if p.get("download"):
        links.append(f'<a href="{validate_url(p["download"])}">⬇️ Baixar</a>')
    if p.get("demo"):
        links.append(f'<a href="{validate_url(p["demo"])}">🌐 Site</a>')
    links += [f'<a href="{url}/commits">🕒 Commits</a>', f'<a href="{url}/issues">💬 Issues</a>']
    return " · ".join(links)


def detail_cell(p: dict[str, Any]) -> str:
    url = validate_url(f"{GH}/{p['name']}")
    hl = "\n".join(f"<li>{x(h)}</li>" for h in p["highlights"])
    stack = " ".join(f"<code>{x(s)}</code>" for s in p["stack"])
    ci = ""
    if p.get("ci"):
        wf = validate_url(f"{url}/actions/workflows/{p['ci']}")
        ci = f'<a href="{wf}"><img src="{wf}/badge.svg" alt="CI de {x(p["name"])}" /></a> '
    lic = (
        f'<img src="{shield("licença", p["license"], "#475569")}" alt="Licença {x(p["license"])}" /> '
        if p.get("license")
        else ""
    )
    return (
        f'<h4><a href="{url}">{x(p["title"])}</a></h4>\n{ci}{lic}\n<ul>\n{hl}\n</ul>\n'
        f"<sub><b>Stack:</b> {stack}</sub><br/>\n<sub>{repo_links(p)}</sub>"
    )


def repo_url(name: str) -> str:
    return validate_url(f"{GH}/{name}")


def protocols_table_md() -> str:
    lines = [
        "| Código | Domínio | Padrão & Compliance | Invariante Principal | Aplicado em |",
        "|:---:|---|---|---|---|",
    ]
    title_by_repo = {p["name"]: p["title"] for p in PROJECTS}
    for proto in PROTOCOLS:
        repo_refs = " · ".join(
            f"[{title_by_repo.get(r, r)}]({repo_url(r)})" for r in proto.get("repos", [])[:3]
        )
        lines.append(
            f"| `{proto['code']}` | **{proto['title']}** | `{proto['standard']}` | {proto['summary']} | {repo_refs} |"
        )
    return "\n".join(lines)


def catalog_md() -> str:
    parts = []
    for cid, cat in CATS.items():
        items = [p for p in PROJECTS if p["cat"] == cid]
        parts.append(
            f'<a id="frente-{cid}"></a>\n\n{pic(f"sections/{cid}.svg", cat["title"] + ": " + str(len(items)) + " projetos")}\n'
        )
        parts.append(
            f'<details open>\n<summary><b>{cat["emoji"]} {x(cat["title"])}: ver os {len(items)} projetos</b></summary>\n<br/>\n'
        )
        parts.append("<table>")
        for p in items:
            url = repo_url(p["name"])
            parts.append(
                f'<tr>\n<td width="48%" valign="top"><a href="{url}">'
                f"{card_pic(p)}</a></td>\n"
                f'<td valign="top">\n\n{detail_cell(p)}\n\n</td>\n</tr>'
            )
        parts.append('</table>\n\n</details>\n\n<p align="right"><a href="#topo">⬆ voltar ao topo</a></p>\n')
    return "\n".join(parts)


def featured_md() -> str:
    feats = [p for p in PROJECTS if p.get("featured") and p["name"] != "LHN-V90-IA"]
    feats.sort(key=lambda p: (not p.get("new"), p["created"] < "2026-12-01"))
    rows = []
    for i in range(0, len(feats), 2):
        cells = "".join(
            f'<td width="50%"><a href="{repo_url(p["name"])}">{card_pic(p)}</a></td>'
            for p in feats[i : i + 2]
        )
        rows.append(f"<tr>{cells}</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def nav_md() -> str:
    tiles = [
        (f"#frente-{cid}", f"nav/{cid}.svg", f'{c["title"]}: {cat_count(cid)} projetos') for cid, c in CATS.items()
    ]
    tiles.append(("#indice", "nav/indice.svg", f"Índice A–Z: {len(PROJECTS)} projetos"))
    return "\n".join(f'<a href="{href}">{pic(path, alt, "24%")}</a>' for href, path, alt in tiles)


def index_md() -> str:
    lines = ["| Projeto | Frente | Linguagem | O que é | Links |", "|---|---|:---:|---|---|"]
    for cid, cat in CATS.items():
        for p in [q for q in PROJECTS if q["cat"] == cid]:
            first = p["summary"].split(". ")[0].split(": ")[0].rstrip(".")
            if len(first) > 110:
                first = first[:107].rsplit(" ", 1)[0] + "…"
            ci = " · ✅ CI" if p.get("ci") else ""
            if p.get("new"):
                first = "🔥 **Novo.** " + first
            demo = f" · [🌐]({validate_url(p['demo'])})" if p.get("demo") else ""
            url = repo_url(p["name"])
            lines.append(
                f"| [{p['title']}]({url}) | {cat['emoji']} {cat['short']} | {p['lang']} | "
                f"{first} | [código]({url}){demo}{ci} |"
            )
    return "\n".join(lines)


def stats_md(n: int, n_langs: int, n_ci: int, n_mit: int) -> str:
    items = [
        ("repos públicos", str(n), "#10b981"),
        ("protocolos AppSec", str(len(PROTOCOLS)), "#22d3ee"),
        ("frentes", str(len(CATS)), "#38bdf8"),
        ("linguagens", str(n_langs), "#a78bfa"),
        ("CI no GitHub Actions", str(n_ci), "#2dd4bf"),
        ("licença MIT", str(n_mit), "#f59e0b"),
        ("docs", "pt-BR", "#64748b"),
    ]
    return "\n".join(f'<img src="{shield(l, m, c)}" alt="{x(l)}: {x(m)}" />' for l, m, c in items)


def promo_active(today: date | None = None) -> dict[str, Any] | None:
    """Cupom do CortaLive, só enquanto estiver no prazo."""
    promo = DATA.get("cortalive", {}).get("promo")
    if not promo:
        return None
    ref = today or date.fromisoformat(DATA["updated"])
    return promo if ref <= date.fromisoformat(promo["until"]) else None


def cortalive_blocks(today: date | None = None) -> dict[str, str]:
    cl = DATA["cortalive"]
    promo = promo_active(today)
    sc = cl["showcase"]
    price_cell = f'{cl["price"]}<br/><sub>pagamento único</sub>'
    promo_md = ""
    buy_label = f'Comprar o Pro · {cl["price"]}'
    if promo:
        d, m = promo["until"][8:10], promo["until"][5:7]
        price_cell = (
            f'~~{cl["price"]}~~ **{promo["price"]}**<br/><sub>com o cupom <code>{promo["code"]}</code> '
            f"até {d}/{m}</sub>"
        )
        promo_md = (
            f'> [!TIP]\n> **Cupom `{promo["code"]}`:** {promo["discount"]} de desconto no Pro até '
            f'{promo["until_label"]}. Sai por **{promo["price"]}** à vista ou {promo["installments"]} '
            f'(preço cheio: {cl["price"]} ou {cl["installments"]}). No checkout, clique em '
            f"“Aplicar cupom” e digite o código.\n"
        )
        buy_label = f'Comprar o Pro · {promo["price"]} com cupom'
    return {
        "CL_PRICE_CELL": price_cell,
        "CL_PROMO": promo_md,
        "CL_BUY_BADGE": (
            f'<a href="{validate_url(cl["site"])}"><img src="{shield(buy_label, None, "#d97706", "for-the-badge")}"'
            f' alt="{x(buy_label)}" /></a>'
        ),
        "CL_SITE": validate_url(cl["site"]),
        "CL_INSTALL": validate_url(cl["install"]),
        "CL_SINCE": cl["live_since"],
        "CL_SHOWCASE": sc["name"],
        "CL_TIKTOK": validate_url(sc["tiktok"]),
        "CL_YOUTUBE": validate_url(sc["youtube"]),
        "CL_INSTAGRAM": validate_url(sc["instagram"]),
    }


def biblecinema_blocks() -> dict[str, str]:
    bc = DATA["biblecinema"]
    return {
        "BC_VERSION": bc["version"],
        "BC_SITE": validate_url(bc["site"]),
        "BC_REPO": validate_url(bc["repo"]),
        "BC_INSTALLER": validate_url(bc["installer"]),
        "BC_PORTABLE": validate_url(bc["portable"]),
        "BC_MANUAL_PT": validate_url(bc["manual_pt"]),
        "BC_MANUAL_ES": validate_url(bc["manual_es"]),
        "BC_NOTES": validate_url(bc["release_notes"]),
    }


def render_readme(blocks: dict[str, str]) -> str:
    tpl = (ROOT / "templates" / "README.md").read_text(encoding="utf-8")

    def sub_pic(m: re.Match[str]) -> str:
        parts = [s.strip() for s in m.group(1).split("|")]
        return pic(parts[0], parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else "100%")

    out = re.sub(r"\{\{pic:([^}]*)\}\}", sub_pic, tpl)
    for k, v in blocks.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[^}]*\}\}", out)
    if left:
        raise SystemExit(f"marcadores sem valor no template: {left}")
    return (
        "<!-- Gerado por scripts/build_profile.py a partir de templates/README.md e data/projects.json. "
        "Não edite à mão. -->\n" + out
    )


def build_readme_text(today: date | None = None) -> str:
    n = len(PROJECTS)
    langs = Counter(p["lang"] for p in PROJECTS if not p.get("no_lang"))
    n_ci = sum(1 for p in PROJECTS if p.get("ci"))
    n_mit = sum(1 for p in PROJECTS if p.get("license") == "MIT")
    return render_readme(
        {
            "STATS": stats_md(n, len(langs), n_ci, n_mit),
            "NAV": nav_md(),
            "PROTOCOLS_TABLE": protocols_table_md(),
            "FEATURED": featured_md(),
            "CATALOG": catalog_md(),
            "INDEX": index_md(),
            "COUNT": str(n),
            "PROTO_COUNT": str(len(PROTOCOLS)),
            "UPDATED": fmt_date(DATA["updated"]),
            **cortalive_blocks(today=today),
            **biblecinema_blocks(),
        }
    )


def build_all_artifacts(today: date | None = None) -> dict[Path, str]:
    validate_catalog(DATA)
    n = len(PROJECTS)
    langs = Counter(p["lang"] for p in PROJECTS if not p.get("no_lang"))
    n_ci = sum(1 for p in PROJECTS if p.get("ci"))
    n_mit = sum(1 for p in PROJECTS if p.get("license") == "MIT")

    outputs: dict[Path, str] = {}
    for theme, t in THEMES.items():
        base = ROOT / "assets" / theme
        files: dict[str, str] = {
            "banner.svg": banner_svg(t, n, len(langs)),
            "terminal.svg": terminal_svg(t),
            "protocols.svg": protocols_svg(t, theme),
            "biblecinema.svg": biblecinema_svg(t, theme),
            "footer.svg": footer_svg(t),
            "overview.svg": overview_svg(
                t,
                [
                    (str(n), "repositórios públicos", "#10b981" if theme == "dark" else "#059669", "list"),
                    (str(len(PROTOCOLS)), "protocolos AppSec", t["accent"], "shield"),
                    (str(len(langs)), "linguagens principais", "#a78bfa" if theme == "dark" else "#7c3aed", "chip"),
                    (str(n_ci), "com CI automatizado", "#2dd4bf" if theme == "dark" else "#0d9488", "server"),
                    (str(n_mit), "licenciados como MIT", t["amber"], "briefcase"),
                    ("100%", "docs em português", "#f472b6" if theme == "dark" else "#db2777", "sprout"),
                ],
            ),
            "categories.svg": bars_svg(
                t,
                "Projetos por frente",
                "Cada repositório público aparece em uma frente principal",
                [(c["title"], cat_count(cid), ccolor(c, theme), c["icon"]) for cid, c in CATS.items()],
                350,
                "cube",
            ),
            "languages.svg": bars_svg(
                t,
                "Linguagem principal",
                "Linguagem predominante de cada repositório, segundo o GitHub",
                [(lang, v, LANG_COLORS.get(lang, "#94a3b8"), None) for lang, v in langs.most_common()],
                150,
                "chip",
            ),
            "timeline.svg": timeline_svg(t, theme),
            "lhn-architecture.svg": lhn_svg(t, theme),
            "cortalive.svg": cortalive_svg(t, theme),
            "lhn-nexus.svg": nexus_svg(t, theme),
            "constellation.svg": constellation_svg(t, theme),
        }
        for p in PROJECTS:
            files[f"cards/{p['name']}.svg"] = card_svg(t, p, theme)
        for cid, cat in CATS.items():
            files[f"sections/{cid}.svg"] = section_svg(t, cat, theme)
            files[f"nav/{cid}.svg"] = nav_svg(t, cat["short"], f"{cat_count(cid)} projetos", cat["icon"], ccolor(cat, theme))
        files["nav/indice.svg"] = nav_svg(
            t, "Índice A–Z", f"{n} projetos", "list", t["text2"] if theme == "light" else "#e2e8f0"
        )
        for rel, content in files.items():
            outputs[base / rel] = content

    outputs[ROOT / "README.md"] = build_readme_text(today=today)
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera e valida o perfil GitHub SrSatriano.")
    parser.add_argument("--check", action="store_true", help="Valida contratos e verifica sincronia sem alterar arquivos.")
    args = parser.parse_args()

    outputs = build_all_artifacts()
    if args.check:
        mismatches = []
        for path, expected in outputs.items():
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                mismatches.append(str(path.relative_to(ROOT)))
        if mismatches:
            raise SystemExit(f"Artefatos desatualizados ({len(mismatches)}): {', '.join(mismatches[:10])}")
        print(f"check ok: {len(outputs)} artefatos sincronizados e contratos válidos")
        return

    for theme in THEMES:
        base = ROOT / "assets" / theme
        for sub in ("cards", "sections", "nav"):
            if (base / sub).exists():
                for old in (base / sub).glob("*.svg"):
                    old.unlink()

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    n = len(PROJECTS)
    langs = Counter(p["lang"] for p in PROJECTS if not p.get("no_lang"))
    n_ci = sum(1 for p in PROJECTS if p.get("ci"))
    n_mit = sum(1 for p in PROJECTS if p.get("license") == "MIT")
    print(f"ok: {n} projetos, {len(PROTOCOLS)} protocolos, {len(langs)} linguagens, {n_ci} com CI, {n_mit} MIT")


if __name__ == "__main__":
    main()

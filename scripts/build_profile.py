#!/usr/bin/env python3
"""Gera os visuais SVG técnicos (dark/light) e o README enxuto do perfil @SrSatriano.

Uso:
    python scripts/build_profile.py           # gera todos os SVGs e README.md
    python scripts/build_profile.py --check   # valida contratos e verifica sincronia exata

Só usa a biblioteca padrão do Python.
"""
from __future__ import annotations

import argparse
import json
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
CASE_STUDIES: list[dict[str, Any]] = DATA.get("case_studies", [])
READINGS: list[dict[str, Any]] = DATA.get("readings", [])
GH = f"https://github.com/{OWNER}"
PORTFOLIO_URL = f"https://{OWNER.lower()}.github.io/portfolio-matheus-satriano/"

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
}

MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

THEMES: dict[str, dict[str, Any]] = {
    "dark": dict(
        bg0="#05070b",
        bg1="#0a0e16",
        panel="#0c111a",
        track="#121926",
        stroke="#1c2433",
        stroke2="#2a3548",
        specular="#ffffff",
        specular_op=0.075,
        text="#f4f6fa",
        text2="#e2e8f0",
        body="#b8c2d3",
        muted="#8592a6",
        faint="#5d697d",
        pill="#121926",
        accent="#10b981",
        ice="#38bdf8",
        amber="#f59e0b",
        rose="#f43f5e",
        glow=0.18,
        grid="#1a2232",
        grid_op=0.52,
        hero0="#030407",
        hero1="#070b12",
        hero2="#081715",
        title0="#ffffff",
        title1="#a7f3d0",
        halo="#10b981",
        halo2="#38bdf8",
    ),
    "light": dict(
        bg0="#ffffff",
        bg1="#f6f8fb",
        panel="#ffffff",
        track="#e9eef5",
        stroke="#d5dde6",
        stroke2="#cbd5e1",
        specular="#ffffff",
        specular_op=0.85,
        text="#090d16",
        text2="#1e293b",
        body="#334155",
        muted="#475569",
        faint="#64748b",
        pill="#f1f5f9",
        accent="#059669",
        ice="#0284c7",
        amber="#b45309",
        rose="#dc2626",
        glow=0.11,
        grid="#d8e0ea",
        grid_op=0.5,
        hero0="#ffffff",
        hero1="#f8fafc",
        hero2="#ecfdf5",
        title0="#090d16",
        title1="#047857",
        halo="#10b981",
        halo2="#0284c7",
    ),
}

ICONS: dict[str, str] = {
    "chart": '<path d="M3 17l5-5 4 4 8-8"/><path d="M14 8h6v6"/><path d="M3 21h18"/>',
    "chip": '<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    "server": '<rect x="4" y="3" width="16" height="7" rx="1.5"/><rect x="4" y="14" width="16" height="7" rx="1.5"/><path d="M8 6.5h.01M8 17.5h.01M12 6.5h4M12 17.5h4"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6l7-3z"/><path d="M9.5 12l1.8 1.8L15 10"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "layers": '<path d="M12 3l9 4.5-9 4.5-9-4.5z"/><path d="M3 12l9 4.5 9-4.5"/><path d="M3 16.5L12 21l9-4.5"/>',
    "bank": '<path d="M3 10h18M5 10v8M9.5 10v8M14.5 10v8M19 10v8M2 20h20M12 3l9 5H3z"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "gamepad": '<rect x="2" y="7" width="20" height="10" rx="4"/><path d="M6 12h4M8 10v4M15.5 11h.01M17.5 13h.01"/>',
    "terminal": '<path d="M4 17l6-6-6-6"/><path d="M12 19h8"/>',
}


# --------------------------------------------------------------------------- segurança e contratos

def validate_url(url: str) -> str:
    """Allowlist estrita de protocolos de URL (bloqueia javascript:, data:, vbscript:, file:)."""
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
    """Valida integridade estrutural, datas ISO, URLs e referências de data/projects.json."""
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

    for proto in data.get("protocols", []):
        for repo in proto.get("repos", []):
            if repo not in name_set:
                raise ValueError(f"protocolo {proto['id']} referencia repo inexistente: {repo}")

    seen_cs: set[str] = set()
    for cs in data.get("case_studies", []):
        cid = cs.get("id")
        if not cid or cid in seen_cs:
            raise ValueError(f"case_study id inválido ou duplicado: {cid!r}")
        seen_cs.add(cid)
        if cs.get("visibility") != "Private Core":
            raise ValueError(f"case_study {cid} deve declarar visibility='Private Core'")
        if len(cs.get("diagramNodes", [])) != 5:
            raise ValueError(f"case_study {cid} precisa de 5 diagramNodes")


# --------------------------------------------------------------------------- utilidades SVG

def x(s: str) -> str:
    return escape(s, {'"': "&quot;", "'": "&#39;"})


def ccolor(cat: dict[str, Any], theme: str) -> str:
    return cat["color"] if theme == "dark" else cat["color_light"]


def icon(name: str, cx: float, cy: float, size: float, color: str, sw: float = 1.9) -> str:
    s = size / 24.0
    glyph = ICONS.get(name, ICONS["shield"])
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
    ico: str,
) -> str:
    head = (
        f'<rect x="24" y="22" width="38" height="38" rx="10" fill="{t["accent"]}" fill-opacity="0.12" '
        f'stroke="{t["accent"]}" stroke-opacity="0.45"/>' + icon(ico, 43, 41, 19, t["accent"])
    )
    return (
        svg_open(W, H, label)
        + panel_bg(t, W, H)
        + head
        + f'<text x="74" y="40" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="700">{x(title)}</text>'
        + f'<text x="74" y="60" fill="{t["faint"]}" font-family="{SANS}" font-size="12.5">{x(subtitle)}</text>'
        + f"{body}</svg>"
    )


def fmt_date(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


# --------------------------------------------------------------------------- SVGs técnicos

def banner_svg(t: dict[str, Any], n_public: int, n_ci: int) -> str:
    """Hero arquitetural Precision Obsidian/Light: telemetria, order book depth e governança."""
    W, H = 1200, 326
    dark = t is THEMES["dark"]
    grid = "".join(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}"/>' for gx in range(0, W, 48)) + "".join(
        f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}"/>' for gy in range(0, H, 48)
    )

    # Order book depth bars + latency curve à direita
    depth_svg: list[str] = []
    bids = [0.32, 0.48, 0.62, 0.74, 0.88, 0.96]
    asks = [0.92, 0.78, 0.61, 0.44, 0.35, 0.24]
    rx, rw = 772, 378
    depth_svg.append(
        f'<rect x="{rx}" y="44" width="{rw}" height="238" rx="14" fill="{t["panel"]}" fill-opacity="0.88" stroke="{t["stroke2"]}"/>'
        f'<line x1="{rx}" y1="78" x2="{rx + rw}" y2="78" stroke="{t["stroke"]}"/>'
        f'<circle cx="{rx + 18}" cy="61" r="4.2" fill="{t["accent"]}"><animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></circle>'
        f'<text x="{rx + 30}" y="65" fill="{t["text2"]}" font-family="{MONO}" font-size="11" font-weight="700">SYSTEM TELEMETRY // ZERO-TRUST</text>'
        f'<text x="{rx + rw - 16}" y="65" text-anchor="end" fill="{t["accent"]}" font-family="{MONO}" font-size="10.5">ARMED</text>'
    )
    # Depth bars (Bids emerald esquerda, Asks rose direita)
    mid_x = rx + rw / 2
    for i, (b, a) in enumerate(zip(bids, asks)):
        y = 94 + i * 18
        bw = b * 148
        aw = a * 148
        depth_svg.append(
            f'<rect x="{mid_x - 4 - bw:.1f}" y="{y}" width="{bw:.1f}" height="12" rx="2" fill="{t["accent"]}" fill-opacity="{0.22 + i*0.07:.2f}"/>'
            f'<rect x="{mid_x + 4:.1f}" y="{y}" width="{aw:.1f}" height="12" rx="2" fill="{t["rose"]}" fill-opacity="{0.18 + (5-i)*0.06:.2f}"/>'
        )
    # Linha de latência p99 na base do painel
    pts = [(rx + 18 + i * 28, 250 - v) for i, v in enumerate([8, 12, 9, 18, 14, 11, 24, 15, 10, 13, 19, 12, 9])]
    poly = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    depth_svg.append(
        f'<line x1="{rx + 16}" y1="210" x2="{rx + rw - 16}" y2="210" stroke="{t["stroke"]}"/>'
        f'<text x="{rx + 18}" y="228" fill="{t["muted"]}" font-family="{MONO}" font-size="10">HOT PATH · C++20 / RUST / eBPF</text>'
        f'<text x="{rx + rw - 18}" y="228" text-anchor="end" fill="{t["ice"]}" font-family="{MONO}" font-size="10">{n_ci}/{n_public} CI GREEN</text>'
        f'<polyline points="{poly}" fill="none" stroke="{t["ice"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="4" fill="{t["ice"]}"/>'
        f'<text x="{rx + 18}" y="269" fill="{t["faint"]}" font-family="{MONO}" font-size="10">GATEKEEPER: RISK ENGINE + TDD ABUSE SUITE</text>'
    )

    chips = [
        ("C++20", "#f34b7d"),
        ("Rust", "#dea584"),
        ("Python", "#3572A5"),
        ("TypeScript", "#3178c6"),
        ("eBPF", t["amber"]),
        ("OWASP / Zero Trust", t["accent"]),
    ]
    chip_svg, cx = [], 52.0
    for label, c in chips:
        w = text_width(label, 12, True) + 28
        chip_svg.append(
            f'<rect x="{cx:.0f}" y="256" width="{w:.0f}" height="28" rx="7" fill="{t["panel"]}" '
            f'stroke="{c}" stroke-opacity="0.55"/><circle cx="{cx + 12:.0f}" cy="270" r="3.8" '
            f'fill="{c}"/><text x="{cx + 22:.0f}" y="274" fill="{t["text2"]}" font-family="{MONO}" font-size="11.5" '
            f'font-weight="600">{x(label)}</text>'
        )
        cx += w + 8

    return f'''{svg_open(W, H, "Matheus Rodrigues Satriano: Engenharia de Sistemas, Baixa Latência, IA Local e Cibersegurança")}
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['hero0']}"/><stop offset="0.58" stop-color="{t['hero1']}"/><stop offset="1" stop-color="{t['hero2']}"/></linearGradient>
  <linearGradient id="title" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['title0']}"/><stop offset="1" stop-color="{t['title1']}"/></linearGradient>
  <radialGradient id="halo" cx="0.82" cy="0.30" r="0.52"><stop offset="0" stop-color="{t['halo']}" stop-opacity="{0.18 if dark else 0.12}"/><stop offset="1" stop-color="{t['halo']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="halo2" cx="0.16" cy="0.88" r="0.45"><stop offset="0" stop-color="{t['halo2']}" stop-opacity="{0.12 if dark else 0.08}"/><stop offset="1" stop-color="{t['halo2']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/><stop offset="0.5" stop-color="{t['accent']}" stop-opacity="0.12"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g stroke="{t['grid']}" stroke-opacity="{t['grid_op']}">{grid}</g>
  <rect width="{W}" height="{H}" fill="url(#halo)"/>
  <rect width="{W}" height="{H}" fill="url(#halo2)"/>
  <rect x="-200" y="0" width="200" height="{H}" fill="url(#scan)"><animate attributeName="x" from="-200" to="{W}" dur="8s" repeatCount="indefinite"/></rect>
  <text x="52" y="72" fill="{t['accent']}" font-family="{MONO}" font-size="13" letter-spacing="1.8">$ whoami --strict --zero-trust<tspan fill="{t['accent']}">▍<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>
  <text x="52" y="132" fill="url(#title)" font-family="{SANS}" font-size="46" font-weight="800">Matheus Rodrigues Satriano</text>
  <text x="52" y="169" fill="{t['body']}" font-family="{SANS}" font-size="19.5">Engenharia de Sistemas · Baixa Latência · IA Local · Cibersegurança</text>
  <text x="52" y="204" fill="{t['muted']}" font-family="{MONO}" font-size="13">{len(PROTOCOLS)} protocolos AppSec · {n_public} módulos MIT · {len(CASE_STUDIES)} escopos privados · {n_ci} CI</text>
  <line x1="52" y1="228" x2="720" y2="228" stroke="{t['stroke']}"/>
  {"".join(chip_svg)}
  {"".join(depth_svg)}
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{t['stroke']}"/>
<line x1="18" y1="1.2" x2="{W-18}" y2="1.2" stroke="{t['specular']}" stroke-opacity="{t['specular_op']}"/>
</svg>'''


def protocols_svg(t: dict[str, Any], theme: str) -> str:
    """Blueprint técnico dos 7 Protocolos de Engenharia & Cibersegurança + Pipeline de 5 Fases."""
    W, H = 1000, 556
    dark = theme == "dark"
    body: list[str] = []

    def draw_proto_card(p: dict[str, Any], bx: float, by: float, bw: float, bh: float) -> str:
        c = p["color"] if dark else p["color_light"]
        lines = wrap(p["summary"], 11.2, bw - 26, 3)
        parts = [
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="12" fill="{t["panel"]}" stroke="{t["stroke"]}"/>',
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="12" fill="{c}" fill-opacity="{0.05 if dark else 0.035}"/>',
            f'<rect x="{bx:.1f}" y="{by + 16:.1f}" width="3" height="{bh - 32:.1f}" rx="1.5" fill="{c}"/>',
            f'<rect x="{bx + 14:.1f}" y="{by + 14:.1f}" width="26" height="26" rx="7" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-opacity="0.45"/>',
            icon(p["icon"], bx + 27, by + 27, 15, c),
            f'<text x="{bx + 48:.1f}" y="{by + 24:.1f}" fill="{c}" font-family="{MONO}" font-size="10.5" font-weight="700">{x(p["code"])}</text>',
            f'<text x="{bx + 48:.1f}" y="{by + 39:.1f}" fill="{t["faint"]}" font-family="{SANS}" font-size="10">{x(p["standard"].split("·")[0].strip())}</text>',
            f'<text x="{bx + 14:.1f}" y="{by + 62:.1f}" fill="{t["text"]}" font-family="{SANS}" font-size="13.5" font-weight="700">{x(p["short"])}</text>',
        ]
        for li, ln in enumerate(lines):
            parts.append(
                f'<text x="{bx + 14:.1f}" y="{by + 82 + li * 15:.1f}" fill="{t["body"]}" font-family="{SANS}" font-size="11">{x(ln)}</text>'
            )
        return "".join(parts)

    pad, gap = 24.0, 12.0
    bw1 = (W - 2 * pad - gap * 3) / 4
    for i, p in enumerate(PROTOCOLS[:4]):
        body.append(draw_proto_card(p, pad + i * (bw1 + gap), 84, bw1, 144))

    bw2 = (W - 2 * pad - gap * 2) / 3
    for i, p in enumerate(PROTOCOLS[4:7]):
        body.append(draw_proto_card(p, pad + i * (bw2 + gap), 242, bw2, 140))

    py_box = 404.0
    body.append(
        f'<rect x="24" y="{py_box}" width="{W - 48}" height="128" rx="13" fill="{t["panel"]}" stroke="{t["accent"]}" stroke-opacity="0.35"/>'
        f'<text x="40" y="{py_box + 26}" fill="{t["accent"]}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">'
        f"PIPELINE GOVERNADO DE 5 FASES · ANTI-VIBE CODING · TDD HOSTIL · MEMORIAS/</text>"
    )
    phase_colors = [t["ice"], t["rose"], t["accent"], t["amber"], "#a78bfa" if dark else "#7c3aed"]
    pw, pgap, sx = 166.0, 22.0, 40.0
    for i, ph in enumerate(PIPELINE[:5]):
        px = sx + i * (pw + pgap)
        c = phase_colors[i % len(phase_colors)]
        body.append(
            f'<rect x="{px:.1f}" y="{py_box + 40}" width="{pw:.1f}" height="72" rx="9" fill="{t["bg0"]}" stroke="{c}" stroke-opacity="0.48"/>'
            f'<text x="{px + 12:.1f}" y="{py_box + 59}" fill="{c}" font-family="{MONO}" font-size="10.5" font-weight="700">FASE {x(ph["phase"])}</text>'
            f'<text x="{px + 12:.1f}" y="{py_box + 78}" fill="{t["text"]}" font-family="{SANS}" font-size="12" font-weight="700">{x(ph["title"])}</text>'
        )
        short_desc = wrap(ph["detail"], 9.8, pw - 22, 1)[0]
        body.append(
            f'<text x="{px + 12:.1f}" y="{py_box + 97}" fill="{t["muted"]}" font-family="{SANS}" font-size="9.8">{x(short_desc)}</text>'
        )
        if i < 4:
            ax = px + pw + pgap / 2
            body.append(
                f'<path d="M{ax - 4:.1f} {py_box + 71} l5 5 -5 5" fill="none" stroke="{c}" stroke-width="1.8" '
                f'stroke-linecap="round" stroke-linejoin="round"/>'
            )

    return frame(
        t,
        W,
        H,
        "Fundamentos de Engenharia, Cibersegurança & Governança",
        "7 protocolos de domínio · contratos primeiro · testes de abuso · zero segredos versionados",
        "7 protocolos de engenharia e cibersegurança e pipeline governado de 5 fases",
        "\n".join(body),
        "shield",
    )


def architecture_svg(t: dict[str, Any], theme: str) -> str:
    """Arquitetura de referência em 5 camadas com Risk Engine determinístico como gatekeeper."""
    W, H = 1000, 290
    dark = theme == "dark"
    violet = "#a78bfa" if dark else "#7c3aed"
    stages = [
        ("01", "Ingestão & Contratos", "DTOs tipados · allowlist", t["ice"], "layers"),
        ("02", "Features & IA Local", "causal · Ollama / RAG", violet, "chip"),
        ("03", "Risk Gatekeeper", "drawdown · schema · Kill-Switch", t["rose"], "shield"),
        ("04", "Execução / OMS", "idempotente · baixa latência", t["accent"], "chart"),
        ("05", "Auditoria & Telemetria", "replay · eBPF · Zstd", t["amber"], "server"),
    ]
    body: list[str] = []
    sw, gap, sx, sy, sh = 172.0, 22.0, 26.0, 96.0, 146.0
    for i, (num, title, sub, col, ic) in enumerate(stages):
        bx = sx + i * (sw + gap)
        hot = i == 2
        body.append(
            f'<rect x="{bx:.1f}" y="{sy}" width="{sw:.1f}" height="{sh}" rx="13" fill="{t["panel"]}" '
            f'stroke="{col}" stroke-opacity="{0.82 if hot else 0.45}" stroke-width="{1.8 if hot else 1.2}"/>'
            f'<rect x="{bx:.1f}" y="{sy}" width="{sw:.1f}" height="{sh}" rx="13" fill="{col}" fill-opacity="{0.09 if hot else 0.04}"/>'
            f'<rect x="{bx + 14:.1f}" y="{sy + 14}" width="32" height="32" rx="8" fill="{col}" fill-opacity="0.14"/>'
            + icon(ic, bx + 30, sy + 30, 17, col)
            + f'<text x="{bx + sw - 14:.1f}" y="{sy + 34}" text-anchor="end" fill="{col}" font-family="{MONO}" font-size="11" font-weight="700">{num}</text>'
            + f'<text x="{bx + 14:.1f}" y="{sy + 76}" fill="{t["text"]}" font-family="{SANS}" font-size="13.5" font-weight="700">{x(title)}</text>'
        )
        for li, ln in enumerate(wrap(sub, 11.2, sw - 26, 2)):
            body.append(
                f'<text x="{bx + 14:.1f}" y="{sy + 98 + li*16}" fill="{t["muted"]}" font-family="{SANS}" font-size="11.2">{x(ln)}</text>'
            )
        tag = "FAIL-CLOSED" if hot else ("ZERO LEAK" if i == 1 else "DETERMINÍSTICO")
        body.append(
            f'<text x="{bx + 14:.1f}" y="{sy + sh - 14}" fill="{col}" font-family="{MONO}" font-size="9.5" font-weight="700">{tag}</text>'
        )
        if i < len(stages) - 1:
            x1 = bx + sw
            x2 = x1 + gap
            ym = sy + sh / 2
            body.append(
                f'<line x1="{x1:.1f}" y1="{ym}" x2="{x2 - 4:.1f}" y2="{ym}" stroke="{col}" stroke-width="1.8" stroke-dasharray="4 3"/>'
                f'<circle cx="{x2 - 2:.1f}" cy="{ym}" r="3" fill="{col}"/>'
            )

    body.append(
        f'<text x="26" y="{H - 18}" fill="{t["faint"]}" font-family="{MONO}" font-size="11">'
        f"Princípio de execução: modelos sugerem sinais; motores determinísticos validam contratos e limites antes de qualquer efeito colateral.</text>"
    )
    return frame(
        t,
        W,
        H,
        "Arquitetura de Referência em 5 Camadas",
        "Padrão adotado em sistemas quantitativos, pipelines de IA local e serviços críticos",
        "Arquitetura de referência em 5 camadas com Risk Gatekeeper determinístico",
        "\n".join(body),
        "layers",
    )


def card_svg(t: dict[str, Any], p: dict[str, Any], theme: str) -> str:
    cat = CATS[p["cat"]]
    color = ccolor(cat, theme)
    W, H = 468, 198
    out = [
        svg_open(W, H, f'{p["title"]}: {p["summary"]}'),
        "<defs>",
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/>'
        f'<stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>',
        f'<radialGradient id="glow" cx="1" cy="0" r="0.85"><stop offset="0" stop-color="{color}" '
        f'stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>',
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="13" fill="url(#bg)" stroke="{t["stroke"]}"/>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="13" fill="url(#glow)"/>',
        f'<line x1="14" y1="1.2" x2="{W-14}" y2="1.2" stroke="{t["specular"]}" stroke-opacity="{t["specular_op"]}"/>',
        f'<rect x="0" y="18" width="3.5" height="{H-36}" rx="2" fill="{color}"/>',
        f'<rect x="18" y="16" width="28" height="28" rx="7" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-opacity="0.45"/>',
        icon(cat["icon"], 32, 30, 15, color),
        f'<text x="54" y="34" fill="{color}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1">{x(cat["short"].upper())}</text>',
    ]
    pills = []
    if p.get("metric"):
        pills.append((p["metric"], t["ice"]))
    if p.get("ci"):
        pills.append(("CI", t["accent"]))
    if p.get("license"):
        pills.append((p["license"], t["muted"]))
    px = W - 16.0
    for label, c in pills:
        w = text_width(label, 9.5, True) + 14
        px -= w
        out.append(
            f'<rect x="{px:.1f}" y="20" width="{w:.1f}" height="19" rx="9.5" fill="{c}" fill-opacity="0.12" '
            f'stroke="{c}" stroke-opacity="0.5"/><text x="{px + w/2:.1f}" y="33" text-anchor="middle" '
            f'fill="{c}" font-family="{MONO}" font-size="9.2" font-weight="700">{x(label)}</text>'
        )
        px -= 6

    out.append(
        f'<text x="20" y="72" fill="{t["text"]}" font-family="{SANS}" font-size="18.5" font-weight="700">{x(p["title"])}</text>'
    )
    out.append(
        f'<text x="20" y="90" fill="{t["faint"]}" font-family="{MONO}" font-size="11">{x(OWNER + "/" + p["name"])}</text>'
    )
    for i, line in enumerate(wrap(p["summary"], 12.2, W - 40, 3)):
        out.append(
            f'<text x="20" y="{113 + i*16.5}" fill="{t["body"]}" font-family="{SANS}" font-size="12.2">{x(line)}</text>'
        )
    lc = LANG_COLORS.get(p["lang"], "#94a3b8")
    out.append(f'<line x1="18" y1="{H-42}" x2="{W-18}" y2="{H-42}" stroke="{t["stroke"]}"/>')
    out.append(f'<circle cx="26" cy="{H-21}" r="5" fill="{lc}"/>')
    out.append(
        f'<text x="37" y="{H-17}" fill="{t["text2"]}" font-family="{SANS}" font-size="12" font-weight="600">{x(p["lang"])}</text>'
    )
    sx = 37 + text_width(p["lang"], 12, True) + 14
    for s in p["stack"]:
        if s == p["lang"]:
            continue
        w = text_width(s, 10.2) + 13
        if sx + w > W - 16:
            break
        out.append(
            f'<rect x="{sx:.1f}" y="{H-31}" width="{w:.1f}" height="19" rx="5.5" fill="{t["pill"]}" '
            f'stroke="{t["stroke2"]}"/><text x="{sx + w/2:.1f}" y="{H-18}" text-anchor="middle" '
            f'fill="{t["muted"]}" font-family="{MONO}" font-size="10">{x(s)}</text>'
        )
        sx += w + 6
    out.append("</svg>")
    return "\n".join(out)


def footer_svg(t: dict[str, Any]) -> str:
    W, H = 1200, 64
    return (
        svg_open(W, H, "")
        + panel_bg(t, W, H, 12)
        + f'<text x="{W/2}" y="37" text-anchor="middle" fill="{t["muted"]}" font-family="{MONO}" font-size="11.5" '
        f'letter-spacing="2">CONTRATOS · TDD HOSTIL · ZERO TRUST · LOCAL-FIRST · {OWNER.upper()}</text></svg>'
    )


# --------------------------------------------------------------------------- README

def pic(path: str, alt: str, width: str = "100%") -> str:
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/{path}" />'
        f'<source media="(prefers-color-scheme: light)" srcset="assets/light/{path}" />'
        f'<img src="assets/dark/{path}" alt="{x(alt)}" width="{width}" /></picture>'
    )


def repo_url(name: str) -> str:
    return validate_url(f"{GH}/{name}")


def _esc(s: str) -> str:
    return quote(s.replace("-", "--").replace("_", "__"), safe="")


def shield(label: str, message: str, color: str) -> str:
    return f"https://img.shields.io/badge/{_esc(label)}-{_esc(message)}-{color.lstrip('#')}?style=flat-square"


def stats_md(n: int, n_langs: int, n_ci: int) -> str:
    items = [
        ("módulos MIT", f"{n} públicos", "#10b981"),
        ("escopos privados", f"{len(CASE_STUDIES)} case studies", "#f59e0b"),
        ("protocolos AppSec", str(len(PROTOCOLS)), "#38bdf8"),
        ("CI automatizado", f"{n_ci}/{n}", "#2dd4bf"),
        ("linguagens core", str(n_langs), "#a78bfa"),
    ]
    return "\n".join(f'<img src="{shield(l, m, c)}" alt="{x(l)}: {x(m)}" />' for l, m, c in items)


def bento_overview_md() -> str:
    """Tabela Bento de 3 colunas inspirada em perfis técnicos minimalistas (simonw / antfu)."""
    top_mit = [p for p in PROJECTS if p.get("featured")][:4]
    col_mit = "<br/>".join(
        f'• <a href="{repo_url(p["name"])}"><b>{x(p["title"])}</b></a> <code>{x(p["lang"])}</code>'
        for p in top_mit
    )
    col_priv = "<br/>".join(
        f'• <code>{x(cs["code"])}</code> <a href="{PORTFOLIO_URL}#estudos"><b>{x(cs["title"])}</b></a>'
        for cs in CASE_STUDIES
    )
    col_proto = "<br/>".join(
        f'• <code>{x(pr["code"])}</code> <b>{x(pr["short"])}</b> — {x(pr["standard"].split("·")[0].strip())}'
        for pr in PROTOCOLS[:4]
    ) + f'<br/>• <a href="#protocolos"><i>+ {len(PROTOCOLS) - 4} protocolos (P-05..P-07) ↓</i></a>'

    return (
        "<table>\n"
        "<thead><tr>\n"
        '<th width="34%" align="left">⚡ Open-Source Core (MIT)</th>\n'
        '<th width="33%" align="left">🔒 Private Architecture Scopes</th>\n'
        '<th width="33%" align="left">🛡️ AppSec &amp; Governance</th>\n'
        "</tr></thead>\n"
        "<tbody><tr>\n"
        f'<td valign="top">{col_mit}</td>\n'
        f'<td valign="top">{col_priv}</td>\n'
        f'<td valign="top">{col_proto}</td>\n'
        "</tr></tbody>\n"
        "</table>"
    )


def private_scopes_table_md() -> str:
    lines = [
        "| Código | Sistema (Escopo Arquitetural) | Domínio | Hardening Principal | Repositório |",
        "|:---:|---|---|---|:---:|",
    ]
    for cs in CASE_STUDIES:
        code = cs["code"]
        title = cs["title"]
        domain = cs["domain"]
        hard = cs["hardening"][0]
        vis = cs["visibility"]
        lines.append(f"| `{code}` | **{title}** | {domain} | {hard} | `{vis}` |")
    return "\n".join(lines)


def protocols_table_md() -> str:
    lines = [
        "| Código | Domínio | Padrão & Compliance | Invariante Principal |",
        "|:---:|---|---|---|",
    ]
    for proto in PROTOCOLS:
        lines.append(
            f"| `{proto['code']}` | **{proto['title']}** | `{proto['standard']}` | {proto['summary']} |"
        )
    return "\n".join(lines)


def flagship_cards_md() -> str:
    feats = [p for p in PROJECTS if p.get("featured")]
    rows = []
    for i in range(0, len(feats), 2):
        cells = []
        for p in feats[i : i + 2]:
            name = p["name"]
            alt = p["title"] + ": " + p["summary"]
            cells.append(f'<td width="50%"><a href="{repo_url(name)}">{pic(f"cards/{name}.svg", alt)}</a></td>')
        rows.append(f"<tr>{''.join(cells)}</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def modules_table_md() -> str:
    lines = [
        "| Módulo | Frente | Stack | CI | Foco técnico |",
        "|---|---|---|:---:|---|",
    ]
    for p in PROJECTS:
        cat = CATS[p["cat"]]["short"]
        url = repo_url(p["name"])
        stack = " · ".join(f"`{s}`" for s in p["stack"][:3])
        if p.get("ci"):
            wf = validate_url(f"{url}/actions/workflows/{p['ci']}")
            ci = f'[![CI]({wf}/badge.svg)]({wf})'
        else:
            ci = "`docs`"
        first = p["summary"].split(". ")[0].rstrip(".")
        lines.append(f"| [**{p['title']}**]({url}) | {cat} | {stack} | {ci} | {first} |")
    return "\n".join(lines)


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


def build_readme_text() -> str:
    n = len(PROJECTS)
    langs = Counter(p["lang"] for p in PROJECTS)
    n_ci = sum(1 for p in PROJECTS if p.get("ci"))
    return render_readme(
        {
            "STATS": stats_md(n, len(langs), n_ci),
            "BENTO_OVERVIEW": bento_overview_md(),
            "PRIVATE_SCOPES_TABLE": private_scopes_table_md(),
            "PROTOCOLS_TABLE": protocols_table_md(),
            "FLAGSHIP_CARDS": flagship_cards_md(),
            "MODULES_TABLE": modules_table_md(),
            "COUNT": str(n),
            "CASE_COUNT": str(len(CASE_STUDIES)),
            "CI_COUNT": str(n_ci),
            "PROTO_COUNT": str(len(PROTOCOLS)),
            "UPDATED": fmt_date(DATA["updated"]),
        }
    )


def build_all_artifacts() -> dict[Path, str]:
    validate_catalog(DATA)
    n = len(PROJECTS)
    n_ci = sum(1 for p in PROJECTS if p.get("ci"))

    outputs: dict[Path, str] = {}
    for theme, t in THEMES.items():
        base = ROOT / "assets" / theme
        files: dict[str, str] = {
            "banner.svg": banner_svg(t, n, n_ci),
            "protocols.svg": protocols_svg(t, theme),
            "architecture.svg": architecture_svg(t, theme),
            "footer.svg": footer_svg(t),
        }
        for p in PROJECTS:
            files[f"cards/{p['name']}.svg"] = card_svg(t, p, theme)
        for rel, content in files.items():
            outputs[base / rel] = content

    outputs[ROOT / "README.md"] = build_readme_text()
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera e valida o perfil técnico @SrSatriano.")
    parser.add_argument("--check", action="store_true", help="Valida contratos e verifica sincronia exata.")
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
        cards_dir = ROOT / "assets" / theme / "cards"
        if cards_dir.exists():
            for old in cards_dir.glob("*.svg"):
                old.unlink()

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    print(f"ok: {len(PROJECTS)} módulos técnicos MIT, {len(PROTOCOLS)} protocolos, {len(outputs) - 1} SVGs gerados")


if __name__ == "__main__":
    main()

"""Gerador de imagens do blog Agência Colors (SVG -> PNG com cairosvg -> WebP com Pillow)."""
import io
import os
from xml.sax.saxutils import escape

import cairosvg
from PIL import Image

LARANJA = "#FF5A1F"
GRAFITE = "#262a33"
BRANCO = "#FFFFFF"
FUNDO = "#F6F5F2"
CINZA = "#6B7080"
LINHA = "#E4E2DD"
LARANJA_CLARO = "#FFE9E0"
FONTE = "Inter"


def e(t):
    return escape(str(t))


def txt(x, y, t, size=28, weight=400, fill=GRAFITE, anchor="start", family=FONTE):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{e(t)}</text>')


def base(w, h, inner, bg=FUNDO):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{inner}</svg>')


def cabecalho(titulo, subtitulo=None, w=1200, etiqueta=None):
    s = f'<rect x="0" y="0" width="{w}" height="10" fill="{LARANJA}"/>'
    y = 92
    if etiqueta:
        tw = 22 + len(etiqueta) * 11.5
        s += f'<rect x="64" y="40" rx="16" width="{tw}" height="34" fill="{LARANJA_CLARO}"/>'
        s += txt(64 + tw / 2, 63, etiqueta.upper(), 17, 700, LARANJA, "middle")
        y = 128
    s += txt(64, y, titulo, 44, 800)
    if subtitulo:
        s += txt(64, y + 44, subtitulo, 24, 400, CINZA)
    return s


def rodape(w, h, texto="agenciacolors.digital"):
    return (f'<rect x="0" y="{h-56}" width="{w}" height="56" fill="{GRAFITE}"/>'
            + txt(64, h - 20, "Agência Colors", 20, 700, BRANCO)
            + txt(w - 64, h - 20, texto, 20, 400, "#C9CBD1", "end"))


def tabela(x, y, larguras, linhas, alt_linha=62, cab_alt=58, destaque_col=None, fonte=24):
    """linhas[0] é o cabeçalho."""
    w = sum(larguras)
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{cab_alt}" rx="12" fill="{GRAFITE}"/>'
    s += f'<rect x="{x}" y="{y+cab_alt-12}" width="{w}" height="12" fill="{GRAFITE}"/>'
    cx = x
    for i, c in enumerate(linhas[0]):
        s += txt(cx + 22, y + cab_alt / 2 + 8, c, fonte - 2, 700, BRANCO)
        cx += larguras[i]
    yy = y + cab_alt
    total = len(linhas) - 1
    s += f'<rect x="{x}" y="{yy}" width="{w}" height="{alt_linha*total}" fill="{BRANCO}"/>'
    for r, linha in enumerate(linhas[1:]):
        if r % 2 == 1:
            s += f'<rect x="{x}" y="{yy}" width="{w}" height="{alt_linha}" fill="#FBFAF8"/>'
        cx = x
        for i, c in enumerate(linha):
            peso = 700 if i == 0 else 500
            cor = LARANJA if destaque_col == i else GRAFITE
            if destaque_col == i:
                peso = 800
            s += txt(cx + 22, yy + alt_linha / 2 + 8, c, fonte, peso, cor)
            cx += larguras[i]
        yy += alt_linha
        if r < total - 1:
            s += f'<rect x="{x}" y="{yy-1}" width="{w}" height="1" fill="{LINHA}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{yy-y}" rx="12" fill="none" stroke="{LINHA}" stroke-width="2"/>'
    return s, yy


def check(x, y, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LARANJA}"/>'
            f'<path d="M{x-8} {y} l6 6 l11 -12" stroke="{BRANCO}" stroke-width="4" fill="none" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def numero(x, y, n, r=24):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LARANJA}"/>' + txt(x, y + 9, n, 26, 800, BRANCO, "middle"))


def salvar(svg, caminho, w, h, q=86):
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=w, output_height=h)
    im = Image.open(io.BytesIO(png)).convert("RGB")
    im.save(caminho, "WEBP", quality=q, method=6)
    with open(caminho.replace(".webp", ".svg"), "w") as f:
        f.write(svg)
    return os.path.getsize(caminho)

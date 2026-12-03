"""Gerador de imagens do blog Agência Colors (padrão de dez/2026).

Desenha em SVG no tamanho lógico (1200x800 no corpo, 1200x675 na capa),
renderiza com cairosvg em 2x para nitidez e exporta 1600 px em WebP q82 (otimizado para a web).
Sombras de verdade: as formas dos cartões são renderizadas à parte,
desfocadas no Pillow e coladas entre o fundo e o conteúdo.
Fonte: Inter (instalada no sistema). Texto mínimo: 28 px no tamanho lógico.
"""
import io
import os
from xml.sax.saxutils import escape

import cairosvg
from PIL import Image, ImageFilter, ImageFont

LARANJA = "#FF5A1F"
LARANJA_ESCURO = "#E8440B"
LARANJA_CLARO = "#FFE9DF"
GRAFITE = "#262a33"
GRAFITE_2 = "#31353f"
BRANCO = "#FFFFFF"
OFF = "#FAF8F5"
CINZA = "#6B7080"
LINHA = "#ECE8E2"
VERDE = "#1F9D6B"

FONTE = "Inter"
ESCALA = 2
LARGURA_FINAL = 1600  # largura do arquivo enviado ao site
QUALIDADE = 82       # WebP
MIN_TXT = 28

_PESOS = {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}
_DIR_FONTES = "/usr/share/fonts/opentype/inter"
_cache = {}


def _fonte(peso, tam):
    k = (peso, tam)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(os.path.join(_DIR_FONTES, f"Inter-{_PESOS[peso]}.otf"), tam)
    return _cache[k]


def largura(texto, tam, peso=400):
    return _fonte(peso, tam).getlength(texto)


def quebrar(texto, tam, peso, max_w):
    """Quebra por largura real da fonte; "\n" força quebra."""
    if "\n" in texto:
        return [l for parte in texto.split("\n") for l in quebrar(parte, tam, peso, max_w)]
    linhas, atual = [], ""
    for p in texto.split():
        t = (atual + " " + p).strip()
        if largura(t, tam, peso) <= max_w or not atual:
            atual = t
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def e(t):
    return escape(str(t))


class Arte:
    """Uma imagem: fundo, sombras e conteúdo em camadas."""

    def __init__(self, w=1200, h=800):
        self.w, self.h = w, h
        self.defs, self.fundo, self.sombras, self.frente = [], [], [], []
        self._gid = 0
        self.avisos = []

    # --- utilidades ---
    def _id(self, p="g"):
        self._gid += 1
        return f"{p}{self._gid}"

    def texto(self, x, y, t, tam=32, peso=400, cor=GRAFITE, ancora="start", max_w=None, espaco=None):
        """Escreve texto; com max_w quebra em linhas. Devolve o y da última linha."""
        if tam < MIN_TXT:
            self.avisos.append(f"texto menor que {MIN_TXT}px: {t!r}")
        linhas = quebrar(t, tam, peso, max_w or 10 ** 6)
        esp = espaco or round(tam * 1.22)
        for i, l in enumerate(linhas):
            w = largura(l, tam, peso)
            x0 = x - w / 2 if ancora == "middle" else (x - w if ancora == "end" else x)
            if x0 < 0 or x0 + w > self.w:
                self.avisos.append(f"texto passa da borda: {l!r}")
            if max_w and w > max_w + 1:
                self.avisos.append(f"palavra maior que a caixa: {l!r}")
            self.frente.append(
                f'<text x="{x}" y="{y + i * esp}" font-family="{FONTE}" font-size="{tam}" '
                f'font-weight="{peso}" fill="{cor}" text-anchor="{ancora}">{e(l)}</text>')
        return y + (len(linhas) - 1) * esp

    def ret(self, x, y, w, h, r=24, cor=BRANCO, sombra=True, borda=None, camada="frente", opac=1):
        if sombra:
            self.sombras.append(f'<rect x="{x}" y="{y + 10}" width="{w}" height="{h}" rx="{r}" fill="#1b1e26"/>')
        st = f' stroke="{borda}" stroke-width="2"' if borda else ""
        getattr(self, camada).append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{cor}" fill-opacity="{opac}"{st}/>')

    def circulo(self, cx, cy, r, cor=LARANJA, sombra=False, camada="frente", opac=1):
        if sombra:
            self.sombras.append(f'<circle cx="{cx}" cy="{cy + 8}" r="{r}" fill="#1b1e26"/>')
        getattr(self, camada).append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{cor}" fill-opacity="{opac}"/>')

    def bruto(self, svg, camada="frente"):
        getattr(self, camada).append(svg)

    def icone(self, nome, cx, cy, tam=56, cor=BRANCO, fundo=LARANJA, r=None):
        """Ícone de traço dentro de um círculo de cor."""
        r = r or tam * 0.62
        if fundo:
            self.circulo(cx, cy, r, fundo)
        s = tam / 48
        self.frente.append(
            f'<g transform="translate({cx - 24 * s},{cy - 24 * s}) scale({s})" fill="none" stroke="{cor}" '
            f'stroke-width="{3.2}" stroke-linecap="round" stroke-linejoin="round">{ICONES[nome]}</g>')

    # --- fundos prontos ---
    def fundo_claro(self):
        a, b = self._id("lg"), self._id("rg")
        self.defs.append(
            f'<linearGradient id="{a}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FCFBF9"/>'
            f'<stop offset="1" stop-color="#F2EEE8"/></linearGradient>'
            f'<radialGradient id="{b}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{LARANJA}" stop-opacity="0.16"/>'
            f'<stop offset="1" stop-color="{LARANJA}" stop-opacity="0"/></radialGradient>')
        self.fundo.append(f'<rect width="{self.w}" height="{self.h}" fill="url(#{a})"/>')
        self.fundo.append(f'<circle cx="{self.w - 60}" cy="40" r="360" fill="url(#{b})"/>')

    def fundo_escuro(self):
        a, b, c = self._id("lg"), self._id("rg"), self._id("rg")
        self.defs.append(
            f'<linearGradient id="{a}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a1d24"/>'
            f'<stop offset="0.6" stop-color="{GRAFITE}"/><stop offset="1" stop-color="#363b47"/></linearGradient>'
            f'<radialGradient id="{b}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{LARANJA}" stop-opacity="0.45"/>'
            f'<stop offset="1" stop-color="{LARANJA}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{c}" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#7a86ff" stop-opacity="0.10"/>'
            f'<stop offset="1" stop-color="#7a86ff" stop-opacity="0"/></radialGradient>')
        self.fundo.append(f'<rect width="{self.w}" height="{self.h}" fill="url(#{a})"/>')
        self.fundo.append(f'<circle cx="{self.w * 0.78}" cy="{self.h * 0.5}" r="{self.h * 0.62}" fill="url(#{b})"/>')
        self.fundo.append(f'<circle cx="80" cy="{self.h}" r="420" fill="url(#{c})"/>')
        # grade de pontos discreta
        pts = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#FFFFFF" fill-opacity="0.06"/>'
                      for x in range(40, self.w, 40) for y in range(40, self.h, 40))
        self.fundo.append(pts)

    # --- blocos prontos ---
    def cabecalho(self, etiqueta, titulo, subtitulo=None, x=72, y=74):
        tw = largura(etiqueta.upper(), 28, 700) + 44
        self.ret(x, y, tw, 50, r=25, cor=LARANJA_CLARO, sombra=False)
        self.texto(x + tw / 2, y + 35, etiqueta.upper(), 28, 700, LARANJA_ESCURO, "middle")
        yt = self.texto(x, y + 132, titulo, 56, 800, GRAFITE, max_w=self.w - 2 * x)
        if subtitulo:
            yt = self.texto(x, yt + 52, subtitulo, 30, 400, CINZA, max_w=self.w - 2 * x)
        return yt

    def rodape(self, direita="agenciacolors.digital", claro=True):
        y = self.h - 40
        cor = CINZA if claro else "#C9CBD1"
        self.circulo(84, y - 10, 9, LARANJA)
        self.texto(104, y, "Agência Colors", 28, 700, GRAFITE if claro else BRANCO)
        self.texto(self.w - 72, y, direita, 28, 400, cor, "end")

    # --- saída ---
    def _svg(self, partes, fundo_transp=True):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}"><defs>{"".join(self.defs)}</defs>{"".join(partes)}</svg>')

    def _png(self, svg):
        png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=self.w * ESCALA,
                               output_height=self.h * ESCALA)
        return Image.open(io.BytesIO(png)).convert("RGBA")

    def salvar(self, caminho, q=QUALIDADE, largura_final=LARGURA_FINAL):
        """Renderiza em 2x (nitidez) e exporta reduzido para a web.
        Padrão: 1600 px de largura (1600x1067 no corpo, 1600x900 na capa), WebP q82, method 6."""
        base = self._png(self._svg(self.fundo))
        if self.sombras:
            m = self._png(self._svg(self.sombras))
            alfa = m.split()[3].filter(ImageFilter.GaussianBlur(18 * ESCALA))
            alfa = alfa.point(lambda v: int(v * 0.16))
            sombra = Image.new("RGBA", base.size, (20, 22, 30, 0))
            sombra.putalpha(alfa)
            base = Image.alpha_composite(base, sombra)
        base = Image.alpha_composite(base, self._png(self._svg(self.frente)))
        img = base.convert("RGB")
        if largura_final and img.width > largura_final:
            alt = round(img.height * largura_final / img.width)
            img = img.resize((largura_final, alt), Image.LANCZOS)
        img.save(caminho, "WEBP", quality=q, method=6)
        with open(caminho.rsplit(".", 1)[0] + ".svg", "w") as f:
            f.write(self._svg(self.fundo + self.frente))
        for a in self.avisos:
            print("AVISO", os.path.basename(caminho), a)
        return os.path.getsize(caminho)


# Ícones de traço em caixa 48x48
ICONES = {
    "carrinho": '<path d="M6 8h5l5 22h20l5-15H14"/><circle cx="19" cy="38" r="3"/><circle cx="34" cy="38" r="3"/>',
    "loja": '<path d="M8 20l3-11h26l3 11"/><path d="M8 20c0 3 2.5 5 5.3 5s5.3-2 5.3-5c0 3 2.4 5 5.4 5s5.4-2 5.4-5c0 3 2.4 5 5.3 5S40 23 40 20"/><path d="M11 25v15h26V25"/><path d="M20 40v-9h8v9"/>',
    "globo": '<circle cx="24" cy="24" r="16"/><path d="M8 24h32"/><path d="M24 8c5 5 6 11 6 16s-1 11-6 16c-5-5-6-11-6-16s1-11 6-16z"/>',
    "cartao": '<rect x="6" y="12" width="36" height="24" rx="4"/><path d="M6 19h36"/><path d="M12 29h8"/>',
    "porcento": '<path d="M36 12L12 36"/><circle cx="15" cy="15" r="4.5"/><circle cx="33" cy="33" r="4.5"/>',
    "servidor": '<rect x="9" y="8" width="30" height="13" rx="3"/><rect x="9" y="27" width="30" height="13" rx="3"/><path d="M15 14.5h.1M15 33.5h.1"/>',
    "chave": '<path d="M29 9a10 10 0 0 0-9 13L9 33v6h6l11-11a10 10 0 1 0 3-19z"/><circle cx="31" cy="17" r="2"/>',
    "megafone": '<path d="M8 20v8h6l14 8V12l-14 8H8z"/><path d="M34 18c2 1.5 3 3.6 3 6s-1 4.5-3 6"/><path d="M14 28l3 10h5l-2-9"/>',
    "relogio": '<circle cx="24" cy="24" r="16"/><path d="M24 14v10l7 5"/>',
    "check": '<path d="M12 25l8 8 16-17"/>',
    "paginas": '<rect x="13" y="6" width="24" height="30" rx="3"/><path d="M11 12H9a2 2 0 0 0-2 2v26a2 2 0 0 0 2 2h20a2 2 0 0 0 2-2v-2"/><path d="M19 15h12M19 21h12M19 27h7"/>',
    "paleta": '<path d="M24 7C14 7 7 14 7 23c0 8 6 13 13 13 3 0 4-2 3-4-1-2 0-4 3-4h5c5 0 10-4 10-10 0-6-7-11-17-11z"/><circle cx="16" cy="20" r="2"/><circle cx="23" cy="14" r="2"/><circle cx="31" cy="17" r="2"/>',
    "imagem": '<rect x="6" y="9" width="36" height="30" rx="4"/><circle cx="17" cy="19" r="3.5"/><path d="M6 33l11-10 9 8 6-5 10 9"/>',
    "plug": '<path d="M17 6v9M31 6v9"/><path d="M12 15h24v7a12 12 0 0 1-24 0z"/><path d="M24 34v8"/>',
    "lupa": '<circle cx="21" cy="21" r="12"/><path d="M30 30l10 10"/>',
    "raio": '<path d="M27 5L11 27h12l-3 16 17-23H25z"/>',
    "etiqueta": '<path d="M6 24V8a2 2 0 0 1 2-2h16l18 18-18 18z"/><circle cx="15" cy="15" r="3"/>',
    "navegador": '<rect x="5" y="8" width="38" height="32" rx="4"/><path d="M5 16h38"/><path d="M10 12h.1M15 12h.1M20 12h.1"/>',
    "foguete": '<path d="M28 6c7 0 14 7 14 14L26 36l-14-14z"/><path d="M12 22l-6 2 4 8M26 36l-2 6-8-4"/><circle cx="31" cy="17" r="3"/><path d="M12 36l-5 5"/>',
    "suporte": '<path d="M10 26v-4a14 14 0 0 1 28 0v4"/><rect x="7" y="25" width="8" height="12" rx="3"/><rect x="33" y="25" width="8" height="12" rx="3"/><path d="M37 37c0 3-3 5-8 5h-3"/>',
    "calendario": '<rect x="7" y="10" width="34" height="30" rx="4"/><path d="M7 18h34M16 6v8M32 6v8"/><path d="M15 26h4M23 26h4M31 26h2M15 32h4M23 32h4"/>',
    "dinheiro": '<rect x="5" y="13" width="38" height="22" rx="4"/><circle cx="24" cy="24" r="5"/><path d="M11 19v.1M37 29v.1"/>',
    "caixa": '<path d="M6 15l18-8 18 8-18 8z"/><path d="M6 15v18l18 8 18-8V15"/><path d="M24 23v18"/>',
    "seta": '<path d="M8 24h30M28 14l10 10-10 10"/>',
}

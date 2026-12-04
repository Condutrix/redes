"""Gerador de artes da Agência Colors (posts 1080x1350 para Instagram e Facebook).

Uso:
    python3 metodo/colors.py posts.json pasta_saida

posts.json é uma lista de posts. Cada post:
    {
      "arquivo": "colors-10h.jpg",          # nome do JPEG de saída
      "tema": "claro" | "grafite" | "laranja",
      "selo": "SEO e GEO",                  # categoria curta (vira caixa alta)
      "titulo": "Como aparecer no *ChatGPT*",  # *palavras* entre asteriscos ganham destaque
      "texto": "Frase curta de apoio (opcional).",
      "chamada": "Leia o artigo no blog",   # opcional
      "rodape": "Artigo novo no blog"       # opcional (ex.: "Artigo atualizado")
    }

Regras da marca (Guia da Marca Agência Colors): logo pronta (nunca redesenhar, sem sombra),
logo branca sobre laranja, Space Grotesk nos títulos, Inter nos textos, Kanit só na logo,
camaleão sempre inteiro (pode olhar para os dois lados), laranja como cor principal.
"""
import io
import json
import os
import sys

import cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2
W, H = 1080, 1350
M = 80
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "colors")
_cache = {}

LARANJA, GRAFITE, BRANCO = "#FF5A1F", "#262A33", "#FFFFFF"
AMBAR, LARANJA_CLARO, AMARELO = "#FFC233", "#FF8A12", "#FFD60A"
CINZA_TEXTO, CINZA_CLARO = "#6B7180", "#F4F5F8"

TEMAS = {
    "claro": dict(fundo="fundo-claro.jpg", logo="logo-principal-cor.png", titulo=GRAFITE,
                  destaque=("#FF470D", LARANJA_CLARO), texto="#4B5160", selo_bg=BRANCO,
                  selo_txt="#E8410F", selo_ponto=LARANJA, cta_bg=("#FF6C1F", "#E8410F"),
                  cta_txt=BRANCO, rodape=GRAFITE, rodape2=LARANJA, anel=LARANJA, anel_a=0.55),
    "grafite": dict(fundo="fundo-grafite.jpg", logo="logo-principal-cor.png", titulo=BRANCO,
                    destaque=(LARANJA_CLARO, AMBAR), texto="#C9CDD6", selo_bg=(255, 255, 255, 22),
                    selo_txt=AMBAR, selo_ponto=LARANJA, cta_bg=("#FFAB42", "#FF5A1F"),
                    cta_txt=GRAFITE, rodape=BRANCO, rodape2=AMBAR, anel=LARANJA_CLARO, anel_a=0.6),
    "laranja": dict(fundo="fundo-laranja.jpg", logo="logo-principal-branca.png", titulo=BRANCO,
                    destaque=(GRAFITE, GRAFITE), texto="#FFF1E6", selo_bg=GRAFITE,
                    selo_txt=BRANCO, selo_ponto=AMBAR, cta_bg=(GRAFITE, GRAFITE),
                    cta_txt=BRANCO, rodape=BRANCO, rodape2=BRANCO, anel=BRANCO, anel_a=0.7),
}


def hexc(h, a=255):
    if isinstance(h, tuple):
        return h
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def fonte(fam, size, weight=400):
    key = (fam, size, weight)
    if key not in _cache:
        arq = {"titulo": "SpaceGrotesk-Variable.ttf", "texto": "Inter-Variable.ttf"}[fam]
        f = ImageFont.truetype(os.path.join(BASE, "fontes", arq), int(size * S),
                               layout_engine=ImageFont.Layout.RAQM)
        if fam == "titulo":
            f.set_variation_by_axes([weight])
        else:
            f.set_variation_by_axes([32 if size >= 30 else 14, weight])
        _cache[key] = f
    return _cache[key]


def larg(txt, f):
    return f.getlength(txt) / S


def texto(img, xy, txt, f, cor, anchor="ls"):
    ImageDraw.Draw(img).text((xy[0] * S, xy[1] * S), txt, font=f, fill=hexc(cor), anchor=anchor)


def texto_degrade(img, xy, txt, f, c1, c2):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text((xy[0] * S, xy[1] * S), txt, font=f, fill=255, anchor="ls")
    bb = mask.getbbox()
    if not bb:
        return
    a, b = hexc(c1), hexc(c2)
    w = bb[2] - bb[0]
    faixa = Image.new("RGBA", (max(w, 2), 1))
    for i in range(faixa.width):
        t = i / (faixa.width - 1)
        faixa.putpixel((i, 0), tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(4)))
    faixa = faixa.resize((max(w, 2), bb[3] - bb[1]))
    cor = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cor.paste(faixa, (bb[0], bb[1]))
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(cor, (0, 0), mask)
    img.alpha_composite(out)


def svg(img, inner):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W} {H}">{inner}</svg>'
    img.alpha_composite(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA"))


def caixa(img, box, raio, cor):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle([v * S for v in box], radius=raio * S, fill=hexc(cor))
    img.alpha_composite(lay)


def caixa_degrade(img, box, raio, c1, c2):
    x0, y0, x1, y1 = box
    svg(img, f'<defs><linearGradient id="cg" x1="0" x2="1" y1="0" y2="0.4"><stop offset="0" stop-color="{c1}"/>'
             f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
             f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="{raio}" fill="url(#cg)"/>')


def sombra(img, box, raio, cor=(38, 42, 51, 60), blur=24, off=12):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    ImageDraw.Draw(lay).rounded_rectangle([x0 * S, (y0 + off) * S, x1 * S, (y1 + off) * S],
                                          radius=raio * S, fill=cor)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur * S)))


def imagem(img, arq, x, y, largura=None, altura=None, espelhar=False):
    im = Image.open(os.path.join(BASE, arq)).convert("RGBA")
    im = im.crop(im.getbbox())
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if largura:
        w, h = largura, largura * im.height / im.width
    else:
        w, h = altura * im.width / im.height, altura
    im = im.resize((round(w * S), round(h * S)), Image.LANCZOS)
    img.alpha_composite(im, (round(x * S), round(y * S)))
    return w, h


def fundo(arq):
    im = Image.open(os.path.join(BASE, "fundos", arq)).convert("RGB")
    # fundos de story (1080x1920): recorte central 4:5
    alvo = im.width * H / W
    topo = (im.height - alvo) / 2
    im = im.crop((0, round(topo), im.width, round(topo + alvo)))
    return im.resize((W * S, H * S), Image.LANCZOS).convert("RGBA")


def quebrar_titulo(titulo, f, maxw):
    """Quebra em linhas mantendo quais palavras têm destaque (*assim*)."""
    palavras, dest = [], False
    for p in titulo.split():
        ini = p.startswith("*")
        if ini:
            dest = True
        limpa = p.strip("*")
        palavras.append((limpa, dest))
        if p.endswith("*") and (len(p) > 1 or not ini):
            dest = False
    linhas, atual = [], []
    for p in palavras:
        teste = " ".join(w for w, _ in atual + [p])
        if atual and larg(teste, f) > maxw:
            linhas.append(atual)
            atual = [p]
        else:
            atual.append(p)
    if atual:
        linhas.append(atual)
    return linhas


def quebrar(txt, f, maxw):
    linhas, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if cur and larg(t, f) > maxw:
            linhas.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        linhas.append(cur)
    return linhas


def seta(img, x, y, cor, tam=30):
    svg(img, f'<g transform="translate({x},{y}) scale({tam/24})" fill="none" stroke="{cor}" stroke-width="2.6" '
             f'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></g>')


def arte(post, saida):
    t = TEMAS[post.get("tema", "claro")]
    img = fundo(t["fundo"])

    # logo (arquivo pronto da marca, sem efeitos)
    imagem(img, "logos/" + t["logo"], M, 64, largura=270)

    # mede o bloco (selo + título + texto) para centralizar entre a logo e o camaleão
    maxw = W - 2 * M
    escolha = None
    for tam in range(100, 59, -4):
        ft = fonte("titulo", tam, 700)
        linhas = quebrar_titulo(post["titulo"], ft, maxw)
        if len(linhas) <= 4:
            if escolha is None:
                escolha = (tam, ft, linhas)
            # evita palavra sozinha na última linha, sem descer mais de 12 pt
            if len(linhas) == 1 or len(linhas[-1]) > 1 or tam <= escolha[0] - 12:
                if len(linhas) == 1 or len(linhas[-1]) > 1:
                    escolha = (tam, ft, linhas)
                break
    tam, ft, linhas = escolha
    lh = tam * 1.08
    fx = fonte("texto", 33, 400)
    apoio = quebrar(post.get("texto", ""), fx, maxw - 40)[:3] if post.get("texto") else []
    alt_bloco = 50 + 44 + tam * 0.78 + lh * (len(linhas) - 1) + (40 + 46 * len(apoio) if apoio else 0)
    topo_area, fim_area = 225, 850
    y0 = topo_area + max(0, (fim_area - topo_area - alt_bloco) / 2)

    # selo da categoria
    selo = post.get("selo", "Blog").upper()
    fs = fonte("texto", 22, 700)
    sw = larg(selo, fs) + 74
    caixa(img, (M, y0, M + sw, y0 + 50), 25, t["selo_bg"])
    svg(img, f'<circle cx="{M+28}" cy="{y0+25}" r="7" fill="{t["selo_ponto"]}"/>')
    texto(img, (M + 46, y0 + 33), selo, fs, t["selo_txt"])

    # título
    y = y0 + 50 + 44 + tam * 0.78
    for linha in linhas:
        x = M
        for i, (w, dest) in enumerate(linha):
            pal = w + (" " if i < len(linha) - 1 else "")
            if dest:
                texto_degrade(img, (x, y), w, ft, *t["destaque"])
            else:
                texto(img, (x, y), w, ft, t["titulo"])
            x += larg(pal, ft)
        y += lh
    yy = y - lh + 40 + 33

    # texto de apoio
    for ln in apoio:
        texto(img, (M, yy), ln, fx, t["texto"])
        yy += 46

    # camaleão sobre o palco de anéis (inteiro, olhando para o texto)
    cx, base = 765, 1196
    svg(img, f'''
      <defs><radialGradient id="brilho" cx="0.5" cy="0.5" r="0.5">
        <stop offset="0" stop-color="{t['anel']}" stop-opacity="0.35"/>
        <stop offset="1" stop-color="{t['anel']}" stop-opacity="0"/></radialGradient></defs>
      <ellipse cx="{cx}" cy="{base}" rx="270" ry="56" fill="url(#brilho)"/>
      <ellipse cx="{cx}" cy="{base}" rx="240" ry="46" fill="none" stroke="{t['anel']}" stroke-opacity="{t['anel_a']}" stroke-width="2.5"/>
      <ellipse cx="{cx}" cy="{base}" rx="175" ry="33" fill="none" stroke="{t['anel']}" stroke-opacity="{t['anel_a']*0.8}" stroke-width="2"/>
      <ellipse cx="{cx}" cy="{base}" rx="300" ry="60" fill="none" stroke="{t['anel']}" stroke-opacity="{t['anel_a']*0.45}" stroke-width="2" stroke-dasharray="3 9"/>
    ''')
    cw = 560
    ch = cw * 1160 / 2000
    imagem(img, "camaleao-dourado.png", cx - cw / 2, base - ch + 18, largura=cw, espelhar=True)

    # chamada para o artigo
    chamada = post.get("chamada", "Leia o artigo no blog")
    fc = fonte("texto", 28, 700)
    bw = larg(chamada, fc) + 120
    box = (M, 1094, M + bw, 1170)
    sombra(img, box, 38, cor=(38, 42, 51, 70) if post.get("tema") != "grafite" else (0, 0, 0, 90))
    c1, c2 = t["cta_bg"]
    caixa_degrade(img, box, 38, c1, c2)
    texto(img, (M + 38, 1142), chamada, fc, t["cta_txt"])
    seta(img, M + bw - 70, 1117, t["cta_txt"] if isinstance(t["cta_txt"], str) else BRANCO)

    # rodapé
    fr = fonte("texto", 26, 600)
    texto(img, (M, 1268), "agenciacolors.digital", fr, t["rodape"])
    rod = post.get("rodape", "Artigo novo no blog")
    texto(img, (W - M, 1268), rod, fonte("texto", 24, 500), t["rodape2"], anchor="rs")

    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(saida, "JPEG", quality=95, subsampling=0, optimize=True)
    return saida


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    posts = json.load(open(sys.argv[1], encoding="utf-8"))
    os.makedirs(sys.argv[2], exist_ok=True)
    for p in posts:
        caminho = os.path.join(sys.argv[2], p["arquivo"])
        arte(p, caminho)
        print(caminho)


if __name__ == "__main__":
    main()

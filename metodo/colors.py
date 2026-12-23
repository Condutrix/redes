"""Gerador de artes da Agência Colors, versão 3 (posts 1080x1350 para Instagram e Facebook).

Uso:
    python3 metodo/colors.py posts.json pasta_saida

A arte nasce de uma imagem do acervo da marca (metodo/colors/acervo, ver acervo.json):
a foto ou ilustração é a protagonista, e a tipografia e as cores do kit vão por cima.
Cada post escolhe um "layout" pelo tipo do artigo:

  manchete   foto no alto que escurece para grafite; título grande, até 3 pontos e um
             dado em vidro sobre a foto (guia, "como fazer", dúvida direta, IA)
  lista      foto no alto e painel claro com 4 ou 6 itens numerados (passo a passo,
             checklist, "X formas de")
  numero     foto no alto e painel laranja com um número grande e 2 ou 3 cartões
             (preço, prazo, dado do artigo)
  capa       foto inteira com título e resumo num bloco de vidro embaixo
             (institucional, bastidores, "o que é")
  frase      ilustração ou textura de fundo com uma frase forte do artigo (opinião)

Regra do dia: os 3 posts do dia usam 3 layouts diferentes e 3 imagens diferentes do
acervo, e a imagem tem de combinar com o assunto do artigo (acervo.json traz os temas de
cada uma). Não repetir a mesma imagem dentro de 7 dias. Use só fatos do artigo.

Campos comuns:
    arquivo   nome do JPEG de saída
    dia       data do post (AAAA-MM-DD); o gerador avisa se layout ou foto repetirem no dia
    layout    um dos layouts acima
    foto      nome da imagem do acervo (sem .jpg), por exemplo "16-inteligencia-artificial"
    foco      0 a 1, ponto horizontal do recorte da foto (0 esquerda, 1 direita; padrão 0.5)
    foco_y    0 a 1, ponto vertical do recorte (padrão 0.4)
    selo      categoria curta (vira caixa alta)
    titulo    texto do título; *palavras* entre asteriscos ganham o degradê da marca
    link      endereço do artigo (aparece na barra do rodapé)
    rodape    "Artigo novo" | "Artigo atualizado" (etiqueta no canto de cima)
    chamada   rótulo da barra do artigo no rodapé (padrão "Leia o artigo completo no blog");
              escreva uma chamada curta que combine com o artigo: "Leia o guia completo",
              "Veja o passo a passo no blog", "Veja o que entra no preço"

Campos por layout:
    manchete  pontos: [texto] (até 3), dado: {"numero": "900 mi", "texto": "..."} (opcional)
    lista     itens: [{"titulo", "texto"}] (4 ou 6), destaque_foto (selo sobre a foto, opcional)
    numero    numero ("R$ 500|a R$ 1.500": a barra quebra a linha), rotulo,
              cartoes: [{"titulo", "valor"}] (2 ou 3), nota (opcional)
    capa      resumo (1 ou 2 frases)
    frase     frase, autor (opcional)

Regras da marca (Guia da Marca Agência Colors): logo pronta (nunca redesenhar, sem sombra),
logo branca sobre foto escura ou laranja, Space Grotesk nos títulos, Inter nos textos,
laranja como cor principal, sem travessão. As imagens do acervo recebem só um acabamento leve
(contraste, cor e um grão fino) e nunca ampliação forte. Não use imagens com a logo dentro
nem recortes que cortem o camaleão ao meio (acervo.json só traz as que servem).
"""

import io
import json
import os
import sys

import cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2
W, H = 1080, 1350
M = 72
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "colors")
_cache = {}

LARANJA, GRAFITE, BRANCO = "#FF5A1F", "#262A33", "#FFFFFF"
AMBAR, LARANJA_CLARO, AMARELO = "#FFC233", "#FF8A12", "#FFD60A"
DEGRADE_LOGO = ("#FF4700", "#FFAB42", "#FFD60A")
ICONES = json.load(open(os.path.join(BASE, "icones.json"), encoding="utf-8"))
ICONES.update({
    "robo": '<rect x="10" y="16" width="28" height="22" rx="6"/><path d="M24 16v-6"/><circle cx="24" cy="8" r="2"/>'
            '<circle cx="18" cy="27" r="2.5"/><circle cx="30" cy="27" r="2.5"/><path d="M6 25v6M42 25v6"/>',
    "mapa": '<path d="M24 42s-12-11-12-21a12 12 0 0 1 24 0c0 10-12 21-12 21z"/><circle cx="24" cy="21" r="4.5"/>',
    "grafico": '<path d="M8 40h32"/><path d="M12 32l9-9 7 6 12-13"/><path d="M33 16h7v7"/>',
    "chat": '<path d="M8 12h32v20H22l-9 8v-8H8z"/><path d="M15 20h18M15 26h11"/>',
    "escudo": '<path d="M24 6l15 6v10c0 10-7 17-15 20-8-3-15-10-15-20V12z"/><path d="m17 24 5 5 9-10"/>',
    "estrela": '<path d="m24 7 5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1z"/>',
    "link": '<path d="M20 28l8-8"/><path d="M22 14l3-3a8 8 0 0 1 12 12l-3 3"/><path d="M26 34l-3 3a8 8 0 0 1-12-12l3-3"/>',
    "texto": '<path d="M10 12h28M10 20h28M10 28h20M10 36h14"/>',
})

TEMAS = {
    "claro": dict(fundo="fundo-claro.jpg", logo="logo-principal-cor.png", titulo=GRAFITE, destaque=("#FF470D", LARANJA_CLARO),
                  texto="#4B5160", suave="#8A8F9C", selo_bg=BRANCO, selo_txt="#E8410F", selo_ponto=LARANJA,
                  cartao=BRANCO, cartao_txt=GRAFITE, cartao_suave="#5D6371", linha="#E6E8EE",
                  barra=BRANCO, barra_txt=GRAFITE, botao=("#FF6C1F", "#E8410F"), botao_txt=BRANCO,
                  brilho=LARANJA, brilho_a=0.18, sombra=(38, 42, 51, 46), numero="#FFD3BF"),
    "grafite": dict(fundo="fundo-grafite.jpg", logo="logo-principal-cor.png", titulo=BRANCO, destaque=(LARANJA_CLARO, AMBAR),
                    texto="#C9CDD6", suave="#8E94A3", selo_bg=(255, 255, 255, 24), selo_txt=AMBAR, selo_ponto=LARANJA,
                    cartao=(255, 255, 255, 16), cartao_txt=BRANCO, cartao_suave="#AEB3BF", linha=(255, 255, 255, 30),
                    barra=(255, 255, 255, 20), barra_txt=BRANCO, botao=("#FFAB42", "#FF5A1F"), botao_txt=GRAFITE,
                    brilho=LARANJA, brilho_a=0.30, sombra=(0, 0, 0, 90), numero=(255, 255, 255, 40)),
    # laranja: fundo escurecido embaixo e texto branco grande; os dados ficam em cartões grafite ou brancos
    "laranja": dict(fundo="fundo-laranja.jpg", logo="logo-principal-branca.png", titulo=BRANCO, destaque=(GRAFITE, GRAFITE),
                    texto="#FFF4EC", suave="#C9CDD6", selo_bg=GRAFITE, selo_txt=BRANCO, selo_ponto=AMBAR,
                    cartao=BRANCO, cartao_txt=GRAFITE, cartao_suave="#5D6371", linha="#EDEEF2",
                    barra=GRAFITE, barra_txt=BRANCO, botao=(BRANCO, BRANCO), botao_txt="#D9400C",
                    brilho=AMARELO, brilho_a=0.22, sombra=(120, 30, 0, 80), numero="#FFD3BF"),
}


# ---------------------------------------------------------------- utilidades
def hexc(h, a=255):
    if isinstance(h, tuple):
        return h
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def rgba_svg(c):
    """Cor para SVG: devolve (cor, opacidade)."""
    if isinstance(c, tuple):
        return "#%02x%02x%02x" % c[:3], round(c[3] / 255, 3)
    return c, 1


def fonte(fam, size, weight=400):
    key = (fam, size, weight)
    if key not in _cache:
        arq = {"titulo": "SpaceGrotesk-Variable.ttf", "texto": "Inter-Variable.ttf"}[fam]
        f = ImageFont.truetype(os.path.join(BASE, "fontes", arq), int(size * S), layout_engine=ImageFont.Layout.RAQM)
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


def texto_degrade(img, xy, txt, f, cores, anchor="ls"):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text((xy[0] * S, xy[1] * S), txt, font=f, fill=255, anchor=anchor)
    bb = mask.getbbox()
    if not bb:
        return
    cs = [hexc(c) for c in cores]
    w = max(bb[2] - bb[0], 2)
    faixa = Image.new("RGBA", (w, 1))
    for i in range(w):
        tt = i / (w - 1) * (len(cs) - 1)
        k = min(int(tt), len(cs) - 2)
        u = tt - k
        faixa.putpixel((i, 0), tuple(int(cs[k][j] + (cs[k + 1][j] - cs[k][j]) * u) for j in range(4)))
    faixa = faixa.resize((w, bb[3] - bb[1]))
    cor = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cor.paste(faixa, (bb[0], bb[1]))
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(cor, (0, 0), mask)
    img.alpha_composite(out)


def svg(img, inner, defs=""):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W} {H}">'
         f'<defs>{defs}</defs>{inner}</svg>')
    img.alpha_composite(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA"))


def caixa(img, box, raio, cor, borda=None, borda_w=2):
    c, a = rgba_svg(cor)
    st = ""
    if borda:
        bc, ba = rgba_svg(borda)
        st = f' stroke="{bc}" stroke-opacity="{ba}" stroke-width="{borda_w}"'
    x0, y0, x1, y1 = box
    svg(img, f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="{raio}" fill="{c}" fill-opacity="{a}"{st}/>')


def caixa_degrade(img, box, raio, cores, vertical=False):
    x0, y0, x1, y1 = box
    stops = "".join(f'<stop offset="{i/(len(cores)-1)}" stop-color="{c}"/>' for i, c in enumerate(cores))
    d = 'x1="0" x2="0" y1="0" y2="1"' if vertical else 'x1="0" x2="1" y1="0" y2="0.4"'
    svg(img, f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="{raio}" fill="url(#cg)"/>',
        f'<linearGradient id="cg" {d}>{stops}</linearGradient>')


def sombra(img, box, raio, cor=(38, 42, 51, 60), blur=26, off=14):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    ImageDraw.Draw(lay).rounded_rectangle([x0 * S, (y0 + off) * S, x1 * S, (y1 + off) * S], radius=raio * S, fill=cor)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur * S)))


def brilho(img, cx, cy, rx, ry, cor, a):
    svg(img, f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#rb)"/>',
        f'<radialGradient id="rb"><stop offset="0" stop-color="{cor}" stop-opacity="{a}"/>'
        f'<stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient>')


def icone(img, nome, cx, cy, tam=48, cor=BRANCO, fundo=LARANJA, r=None, fundo2=None):
    r = r or tam * 0.66
    defs, circ = "", ""
    if fundo2:
        defs = (f'<linearGradient id="ic" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{fundo}"/>'
                f'<stop offset="1" stop-color="{fundo2}"/></linearGradient>')
        circ = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ic)"/>'
    elif fundo:
        fc, fa = rgba_svg(fundo)
        circ = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fc}" fill-opacity="{fa}"/>'
    s = tam / 48
    svg(img, circ + f'<g transform="translate({cx-24*s},{cy-24*s}) scale({s})" fill="none" stroke="{cor}" '
                    f'stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{ICONES[nome]}</g>', defs)


def imagem(img, arq, x, y, largura=None, altura=None, espelhar=False):
    caminho = arq if os.path.isabs(arq) else os.path.join(BASE, arq)
    im = Image.open(caminho).convert("RGBA")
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


def foto_recortada(img, arq, box, raio=0, foco=0.5, foco_y=0.5):
    """Cola uma foto preenchendo a caixa (recorte), com cantos arredondados."""
    caminho = arq if os.path.isabs(arq) else os.path.join(BASE, arq)
    im = Image.open(caminho).convert("RGB")
    x0, y0, x1, y1 = box
    bw, bh = round((x1 - x0) * S), round((y1 - y0) * S)
    esc = max(bw / im.width, bh / im.height)
    im = im.resize((max(bw, round(im.width * esc)), max(bh, round(im.height * esc))), Image.LANCZOS)
    lx = round((im.width - bw) * foco)
    ly = round((im.height - bh) * foco_y)
    im = im.crop((lx, ly, lx + bw, ly + bh)).convert("RGBA")
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=raio * S, fill=255)
    img.paste(im, (round(x0 * S), round(y0 * S)), mask)


def fundo(arq):
    im = Image.open(os.path.join(BASE, "fundos", arq)).convert("RGB")
    alvo = im.width * H / W
    topo = (im.height - alvo) / 2
    im = im.crop((0, round(topo), im.width, round(topo + alvo)))
    return im.resize((W * S, H * S), Image.LANCZOS).convert("RGBA")


def palavras_destaque(txt):
    palavras, dest = [], False
    for p in txt.split():
        ini = p.startswith("*")
        if ini:
            dest = True
        palavras.append((p.replace("*", ""), dest))
        fim = p.rstrip("?!.,:;")
        if fim.endswith("*") and (len(fim) > 1 or not ini):
            dest = False
    return palavras


def quebrar_titulo(txt, f, maxw):
    linhas, atual = [], []
    for p in palavras_destaque(txt):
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
    for w in [x for x in txt.split(" ") if x]:
        t = (cur + " " + w).strip()
        if cur and larg(t, f) > maxw:
            linhas.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        linhas.append(cur)
    return linhas


def titulo(img, t, txt, x, y_topo, maxw, tmax=96, tmin=52, max_linhas=3, peso=700, cor=None, centro=False):
    """Desenha o maior título que cabe; evita palavra sozinha na última linha. Devolve a base da última linha."""
    escolha = None
    for tam in range(tmax, tmin - 1, -2):
        ft = fonte("titulo", tam, peso)
        linhas = quebrar_titulo(txt, ft, maxw)
        cabe = len(linhas) <= max_linhas and all(larg(" ".join(w for w, _ in l), ft) <= maxw for l in linhas)
        if cabe:
            if escolha is None:
                escolha = (tam, ft, linhas)
            if len(linhas) == 1 or len(linhas[-1]) > 1:
                escolha = (tam, ft, linhas)
                break
            if tam < escolha[0] - 12:
                break
    if escolha is None:
        ft = fonte("titulo", tmin, peso)
        escolha = (tmin, ft, quebrar_titulo(txt, ft, maxw))
    tam, ft, linhas = escolha
    lh = tam * 1.06
    y = y_topo + tam * 0.78
    for linha in linhas:
        lw = larg(" ".join(w for w, _ in linha), ft)
        xx = x - lw / 2 if centro else x
        for i, (w, dest) in enumerate(linha):
            if dest and t["destaque"][0] != t["destaque"][1]:
                texto_degrade(img, (xx, y), w, ft, t["destaque"])
            else:
                texto(img, (xx, y), w, ft, t["destaque"][0] if dest else (cor or t["titulo"]))
            xx += larg(w + (" " if i < len(linha) - 1 else ""), ft)
        y += lh
    return y - lh


def paragrafo(img, txt, x, y, maxw, f, cor, lh, max_linhas=4):
    for ln in quebrar(txt, f, maxw)[:max_linhas]:
        texto(img, (x, y), ln, f, cor)
        y += lh
    return y - lh


def selo(img, t, txt, x, y):
    fs = fonte("texto", 21, 700)
    txt = txt.upper()
    sw = larg(txt, fs) + 70
    caixa(img, (x, y, x + sw, y + 48), 24, t["selo_bg"])
    svg(img, f'<circle cx="{x+27}" cy="{y+24}" r="7" fill="{t["selo_ponto"]}"/>')
    texto(img, (x + 44, y + 32), txt, fs, t["selo_txt"])
    return x + sw


def seta(img, x, y, cor, tam=30):
    svg(img, f'<g transform="translate({x},{y}) scale({tam/24})" fill="none" stroke="{cor}" stroke-width="2.6" '
             f'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></g>')


def circuito(img, cor, a=0.35, lado="direita", y0=140):
    """Linhas de circuito finas, no espírito dos fundos da marca."""
    xs = [W - 30, W - 62, W - 94] if lado == "direita" else [30, 62, 94]
    d = 1 if lado == "esquerda" else -1
    partes = []
    for i, x in enumerate(xs):
        y1 = y0 + i * 70
        y2 = y1 + 170 + i * 40
        x2 = x + d * (60 + i * 26)
        partes.append(f'<path d="M{x} {y0-40} V{y1} L{x2} {y1+60} V{y2}" fill="none" stroke="{cor}" '
                      f'stroke-opacity="{a}" stroke-width="2"/><circle cx="{x2}" cy="{y2}" r="5" fill="{cor}" '
                      f'fill-opacity="{min(1, a*1.6):.2f}"/>')
    svg(img, "".join(partes))


def pontos_grade(img, x, y, cols, rows, gap, cor, a=0.35, r=2.4):
    svg(img, "".join(f'<circle cx="{x+i*gap}" cy="{y+j*gap}" r="{r}" fill="{cor}" fill-opacity="{a}"/>'
                     for i in range(cols) for j in range(rows)))


def camaleao(img, cx, base, largura, olha="esquerda", aneis=False, anel_cor=LARANJA, anel_a=0.55):
    """Camaleão inteiro em pé. olha: para que lado a cabeça aponta."""
    if aneis:
        rx = largura * 0.52
        svg(img, f'''
          <ellipse cx="{cx}" cy="{base}" rx="{rx*1.12}" ry="{rx*0.21}" fill="url(#rb)"/>
          <ellipse cx="{cx}" cy="{base}" rx="{rx}" ry="{rx*0.19}" fill="none" stroke="{anel_cor}" stroke-opacity="{anel_a}" stroke-width="2.5"/>
          <ellipse cx="{cx}" cy="{base}" rx="{rx*0.72}" ry="{rx*0.135}" fill="none" stroke="{anel_cor}" stroke-opacity="{anel_a*0.8}" stroke-width="2"/>
          <ellipse cx="{cx}" cy="{base}" rx="{rx*1.25}" ry="{rx*0.24}" fill="none" stroke="{anel_cor}" stroke-opacity="{anel_a*0.45}" stroke-width="2" stroke-dasharray="3 9"/>''',
            f'<radialGradient id="rb"><stop offset="0" stop-color="{anel_cor}" stop-opacity="0.35"/>'
            f'<stop offset="1" stop-color="{anel_cor}" stop-opacity="0"/></radialGradient>')
    else:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([(cx - largura * 0.34) * S, (base - 8) * S, (cx + largura * 0.34) * S, (base + 8) * S],
                                    fill=(20, 22, 28, 80))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(7 * S)))
    h = largura * 1160 / 2000
    # o arquivo original olha para a direita
    imagem(img, "camaleao-dourado.png", cx - largura / 2, base - h + largura * 0.03, largura=largura,
           espelhar=(olha == "esquerda"))


def cabecalho(img, t, post, logo=True):
    if logo:
        imagem(img, "logos/" + t["logo"], M, 58, largura=232)
    f = fonte("texto", 20, 700)
    txt = post.get("rodape", "Artigo novo").upper()
    w = larg(txt, f) + 64
    x1 = W - M
    caixa(img, (x1 - w, 66, x1, 110), 22, t["barra"], borda=t["linha"] if post["tema"] == "claro" else None)
    svg(img, f'<circle cx="{x1-w+24}" cy="88" r="6" fill="{AMBAR if post["tema"] == "laranja" else LARANJA}"/>')
    texto(img, (x1 - w + 40, 95), txt, f, t["barra_txt"])


def rodape(img, t, post):
    """Barra de endereço do artigo + botão: liga o post ao artigo do site."""
    y0, y1 = 1214, 1290
    sombra(img, (M, y0, W - M, y1), 38, cor=t["sombra"], blur=18, off=8)
    caixa(img, (M, y0, W - M, y1), 38, t["barra"], borda=t["linha"] if post["tema"] == "claro" else None)
    link = post.get("link", "agenciacolors.digital").replace("https://", "").replace("http://", "").rstrip("/")
    chamada = post.get("chamada", "Leia no blog")
    fc = fonte("texto", 24, 700)
    bw = larg(chamada, fc) + 86
    bx1 = W - M - 8
    bx0 = bx1 - bw
    caixa_degrade(img, (bx0, y0 + 8, bx1, y1 - 8), 30, list(t["botao"]))
    texto(img, (bx0 + 26, y0 + 47), chamada, fc, t["botao_txt"])
    seta(img, bx1 - 50, y0 + 26, t["botao_txt"], 24)
    icone(img, "link", M + 40, (y0 + y1) / 2, tam=26, cor=AMBAR if post["tema"] == "laranja" else LARANJA, fundo=None)
    fd, fl = fonte("texto", 23, 700), fonte("texto", 23, 500)
    maxw = bx0 - (M + 66) - 18
    dominio, _, resto = link.partition("/")
    resto = "/" + resto if resto else ""
    if resto and larg(dominio + resto, fl) > maxw:
        while resto and larg(dominio + resto + "…", fl) > maxw:
            resto = resto[:-1]
        resto = resto.rstrip("-/") + "…"
    texto(img, (M + 66, y0 + 46), dominio, fd, t["barra_txt"])
    if resto:
        texto(img, (M + 66 + larg(dominio, fd), y0 + 46), resto, fl, t["suave"])


def lado_camaleao(post, padrao):
    v = post.get("camaleao", padrao)
    if v in ("nao", "não", False, None):
        return None
    if v in ("sim", True):
        return padrao if padrao in ("esquerda", "direita") else "direita"
    return v




# ---------------------------------------------------------------- versão 3: acervo + acabamento
import math
import random
from PIL import ImageEnhance

GRAFITE_FUNDO = "#15171C"
CREME = "#F7F3EE"
ACERVO = os.path.join(BASE, "acervo")
# fotos de banco licenciado: ficam fora do repositório público (ver LEIA-ME, "Fotos de banco")
FOTOS_BANCO = os.environ.get("COLORS_FOTOS_BANCO", "/mnt/project-files/agencia-colors-posts/fotos-banco")


def caminho_foto(nome):
    if os.path.isabs(nome) and os.path.exists(nome):
        return nome
    n = nome[:-4] if nome.endswith(".jpg") else nome
    p = os.path.join(ACERVO, n + ".jpg")
    if os.path.exists(p):
        return p
    b = os.path.join(FOTOS_BANCO, n + ".jpg")
    if os.path.exists(b):
        return b
    raise SystemExit(f"foto do acervo não encontrada: {nome} (veja metodo/colors/acervo.json)")


def ficha_banco(nome):
    """Ficha do acervo.json quando a foto é de banco licenciado e não está nesta máquina."""
    n = nome[:-4] if nome.endswith(".jpg") else nome
    if os.path.exists(os.path.join(ACERVO, n + ".jpg")) or os.path.exists(os.path.join(FOTOS_BANCO, n + ".jpg")):
        return None
    with open(os.path.join(BASE, "acervo.json"), encoding="utf-8") as f:
        return next((e for e in json.load(f)["imagens"] if e["nome"] == n and e.get("banco")), None)


def previa_banco(e):
    """Prévia neutra no lugar da foto de banco: o círculo marca onde fica o rosto."""
    w, h = e["tamanho"]
    im = Image.new("RGB", (w, h), "#8A8F9C")
    d = ImageDraw.Draw(im)
    for x in range(-h, w, 120):
        d.line([(x, h), (x + h, 0)], fill="#7D8290", width=26)
    cx, cy, r = e["rosto"][0] * w, e["rosto"][1] * h, 0.15 * h
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#FF5A1F")
    d.text((cx, cy), "ROSTO", font=ImageFont.load_default(76), fill="white", anchor="mm")
    d.text((cx, cy + r + 60), f"PRÉVIA, FOTO {e['nome'][:2]}", font=ImageFont.load_default(76), fill="white", anchor="mm")
    return im


def tratar(im):
    """Acabamento leve da marca: contraste, cor e um toque quente nas altas luzes."""
    im = ImageEnhance.Contrast(im).enhance(1.07)
    im = ImageEnhance.Color(im).enhance(1.05)
    quente = Image.new("RGB", im.size, (255, 122, 48))
    return Image.blend(im, quente, 0.035)


def foto(img, nome, box, foco=0.5, foco_y=0.4, raio=0):
    ficha = ficha_banco(nome)
    im = previa_banco(ficha) if ficha else tratar(Image.open(caminho_foto(nome)).convert("RGB"))
    x0, y0, x1, y1 = box
    bw, bh = round((x1 - x0) * S), round((y1 - y0) * S)
    esc = max(bw / im.width, bh / im.height)
    im = im.resize((max(bw, round(im.width * esc)), max(bh, round(im.height * esc))), Image.LANCZOS)
    lx, ly = round((im.width - bw) * foco), round((im.height - bh) * foco_y)
    im = im.crop((lx, ly, lx + bw, ly + bh)).convert("RGBA")
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=raio * S, fill=255)
    img.paste(im, (round(x0 * S), round(y0 * S)), mask)


def degrade_v(img, box, cor, a0, a1, meio=None):
    """Retângulo com degradê vertical de opacidade (a0 no topo, a1 embaixo)."""
    x0, y0, x1, y1 = box
    stops = f'<stop offset="0" stop-color="{cor}" stop-opacity="{a0}"/>'
    if meio:
        stops += f'<stop offset="{meio[0]}" stop-color="{cor}" stop-opacity="{meio[1]}"/>'
    stops += f'<stop offset="1" stop-color="{cor}" stop-opacity="{a1}"/>'
    svg(img, f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#dv)"/>',
        f'<linearGradient id="dv" x1="0" x2="0" y1="0" y2="1">{stops}</linearGradient>')


def vidro(img, box, raio, tinta=(20, 22, 28), a=0.42, blur=22, borda=(255, 255, 255, 46)):
    """Cartão de vidro: desfoca o que está atrás e aplica uma tinta."""
    x0, y0, x1, y1 = [round(v * S) for v in box]
    pedaco = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(blur * S))
    tinta_l = Image.new("RGBA", pedaco.size, tinta + (round(255 * a),))
    pedaco.alpha_composite(tinta_l)
    mask = Image.new("L", pedaco.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pedaco.width - 1, pedaco.height - 1], radius=raio * S, fill=255)
    img.paste(pedaco, (x0, y0), mask)
    if borda:
        caixa(img, box, raio, (0, 0, 0, 0), borda=borda, borda_w=1.5)


def espiral(img, cx, cy, r, voltas=2.6, cores=("#FF4700", "#FFAB42"), w=2.4, a=0.6, giro=0):
    """Espiral do rabo do camaleão, em linha fina, como assinatura gráfica."""
    pts = []
    n = 260
    b = math.log(r / 8) / (voltas * 2 * math.pi)
    for i in range(n + 1):
        th = i / n * voltas * 2 * math.pi
        rr = 8 * math.exp(b * th)
        pts.append(f"{cx + rr*math.cos(th+giro):.1f},{cy + rr*math.sin(th+giro):.1f}")
    svg(img, f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#ep)" stroke-width="{w}" '
             f'stroke-linecap="round" stroke-opacity="{a}"/>',
        f'<linearGradient id="ep" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{cores[0]}"/>'
        f'<stop offset="1" stop-color="{cores[1]}"/></linearGradient>')


def grao(img, a=7):
    """Grão fino de filme, para tirar o ar de imagem plana."""
    random.seed(7)
    w, h = img.size[0] // 2, img.size[1] // 2
    ruido = Image.effect_noise((w, h), 40).resize(img.size, Image.BILINEAR)
    lay = Image.merge("RGBA", (ruido, ruido, ruido, Image.new("L", img.size, a)))
    img.alpha_composite(lay)


def texto_esp(img, xy, txt, f, cor, esp=0.12):
    """Texto com espaçamento entre letras (rótulos em caixa alta)."""
    x, y = xy
    tam = f.size / S
    for ch in txt:
        texto(img, (x, y), ch, f, cor)
        x += larg(ch, f) + tam * esp
    return x


def larg_esp(txt, f, esp=0.12):
    return sum(larg(ch, f) for ch in txt) + len(txt) * f.size / S * esp


def topo(img, post, logo="logo-principal-branca.png", tag_escura=True):
    imagem(img, "logos/" + logo, M, 56, largura=210)
    f = fonte("texto", 17, 700)
    txt = post.get("rodape", "Artigo novo").upper()
    w = larg_esp(txt, f, 0.14) + 58
    x1 = W - M
    if tag_escura:
        vidro(img, (x1 - w, 62, x1, 106), 22, a=0.38)
        cor = BRANCO
    else:
        caixa(img, (x1 - w, 62, x1, 106), 22, BRANCO)
        cor = GRAFITE
    svg(img, f'<circle cx="{x1-w+24}" cy="84" r="5.5" fill="{LARANJA}"/>')
    texto_esp(img, (x1 - w + 38, 90.5), txt, f, cor, 0.14)


def rotulo(img, txt, x, y, cor, ponto=LARANJA):
    """Categoria em caixa alta com um traço laranja antes."""
    f = fonte("texto", 19, 800)
    svg(img, f'<rect x="{x}" y="{y-8}" width="34" height="4" rx="2" fill="{ponto}"/>')
    return texto_esp(img, (x + 48, y), txt.upper(), f, cor, 0.16)


def cta(img, post, estilo="escuro", y0=1186, y1=1290):
    """Chamada do artigo: rótulo, endereço do artigo e botão de seta. Liga o post ao site."""
    link = post.get("link", "agenciacolors.digital").replace("https://", "").replace("http://", "").rstrip("/")
    chamada = post.get("chamada", "Leia o artigo completo no blog")
    if estilo == "escuro":
        vidro(img, (M, y0, W - M, y1), 30, a=0.30, borda=(255, 255, 255, 40))
        c_rot, c_dom, c_slug, bot, bot2, seta_c = AMBAR, BRANCO, "#AEB3BF", "#FF4700", "#FFAB42", BRANCO
    elif estilo == "claro":
        sombra(img, (M, y0, W - M, y1), 30, cor=(38, 42, 51, 40), blur=20, off=10)
        caixa(img, (M, y0, W - M, y1), 30, BRANCO)
        c_rot, c_dom, c_slug, bot, bot2, seta_c = "#E8410F", GRAFITE, "#7A808D", "#FF4700", "#FF8A12", BRANCO
    else:  # laranja
        sombra(img, (M, y0, W - M, y1), 30, cor=(90, 20, 0, 70), blur=20, off=10)
        caixa(img, (M, y0, W - M, y1), 30, GRAFITE)
        c_rot, c_dom, c_slug, bot, bot2, seta_c = AMBAR, BRANCO, "#AEB3BF", "#FFFFFF", "#FFE3D2", "#E8410F"
    cy = (y0 + y1) / 2
    r = (y1 - y0) / 2 - 12
    bx = W - M - 12 - r
    svg(img, f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="url(#bt)"/>',
        f'<linearGradient id="bt" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{bot}"/>'
        f'<stop offset="1" stop-color="{bot2}"/></linearGradient>')
    seta(img, bx - 19, cy - 19, seta_c, 38)
    x = M + 34
    fr = fonte("texto", 17, 800)
    texto_esp(img, (x, cy - 10), chamada.upper(), fr, c_rot, 0.13)
    fd, fl = fonte("texto", 24, 700), fonte("texto", 24, 500)
    maxw = bx - r - 24 - x
    dominio, _, resto = link.partition("/")
    resto = "/" + resto if resto else ""
    if resto and larg(dominio + resto, fl) > maxw:
        while resto and larg(dominio + resto + "…", fl) > maxw:
            resto = resto[:-1]
        resto = resto.rstrip("-/") + "…"
    texto(img, (x, cy + 26), dominio, fd, c_dom)
    if resto:
        texto(img, (x + larg(dominio, fd), cy + 26), resto, fl, c_slug)


def titulo_v3(img, txt, x, y_topo, maxw, cor, destaque, tmax=104, tmin=56, max_linhas=3, lh=1.0):
    t = {"titulo": cor, "destaque": destaque}
    escolha = None
    for tam in range(tmax, tmin - 1, -2):
        ft = fonte("titulo", tam, 700)
        linhas = quebrar_titulo(txt, ft, maxw)
        if len(linhas) <= max_linhas and all(larg(" ".join(w for w, _ in l), ft) <= maxw for l in linhas):
            if escolha is None:
                escolha = (tam, ft, linhas)
            if len(linhas) == 1 or len(linhas[-1]) > 1:
                escolha = (tam, ft, linhas)
                break
            if tam < escolha[0] - 12:
                break
    if escolha is None:
        ft = fonte("titulo", tmin, 700)
        escolha = (tmin, ft, quebrar_titulo(txt, ft, maxw))
    tam, ft, linhas = escolha
    y = y_topo + tam * 0.76
    for linha in linhas:
        xx = x
        for i, (w, dest) in enumerate(linha):
            if dest and destaque[0] != destaque[-1]:
                texto_degrade(img, (xx, y), w, ft, destaque)
            else:
                texto(img, (xx, y), w, ft, destaque[0] if dest else cor)
            xx += larg(w + (" " if i < len(linha) - 1 else ""), ft)
        y += tam * lh
    return y - tam * lh + tam * 0.24  # base visual da última linha


def multilinha(img, txt, x, y, maxw, f, cor, lh, max_linhas=3):
    for ln in quebrar(txt, f, maxw)[:max_linhas]:
        texto(img, (x, y), ln, f, cor)
        y += lh
    return y - lh


# ---------------------------------------------------------------- layouts
def l_manchete(img, post):
    hf = 905
    foto(img, post["foto"], (0, 0, W, hf), post.get("foco", 0.5), post.get("foco_y", 0.4))
    caixa(img, (0, hf - 4, W, H), 0, GRAFITE_FUNDO)
    degrade_v(img, (0, 0, W, 260), "#0E1014", 0.62, 0)
    degrade_v(img, (0, 380, W, hf), GRAFITE_FUNDO, 0, 1, meio=(0.55, 0.72))
    brilho(img, W - 120, 120, 520, 360, "#FF5A1F", 0.20)
    espiral(img, W - 150, 1010, 210, 2.4, ("#FF4700", "#FFD60A"), 2.2, 0.32, giro=1.2)
    dado = post.get("dado")
    if dado:
        bx0, by0, bx1, by1 = W - M - 360, 300, W - M, 486
        vidro(img, (bx0, by0, bx1, by1), 28, a=0.34)
        fn = fonte("titulo", 76, 700)
        texto_degrade(img, (bx0 + 30, by0 + 96), dado["numero"], fn, ["#FF8A12", "#FFC233", "#FFD60A"])
        multilinha(img, dado["texto"], bx0 + 32, by0 + 136, bx1 - bx0 - 60, fonte("texto", 21, 500), "#E9EBF0", 28, 2)
    topo(img, post)
    y = 650
    rotulo(img, post.get("selo", ""), M, y, AMBAR)
    yb = titulo_v3(img, post["titulo"], M, y + 26, W - 2 * M - 40, BRANCO, ("#FF6A1F", "#FFAB42", "#FFD60A"),
                   tmax=112, tmin=70, max_linhas=2, lh=0.98)
    pontos = post.get("pontos", [])[:3]
    if pontos:
        fp = fonte("texto", 27, 600)
        fnum = fonte("titulo", 24, 700)
        yy = yb + 64
        passo = min(66, (1150 - yy) / len(pontos))
        for i, p in enumerate(pontos):
            svg(img, f'<circle cx="{M+20}" cy="{yy-9}" r="20" fill="none" stroke="#FF8A12" stroke-width="2"/>')
            texto(img, (M + 20, yy - 1), str(i + 1), fnum, "#FFC233", anchor="ms")
            texto(img, (M + 60, yy), p, fp, "#F1F2F5")
            yy += passo
    cta(img, post, "escuro")


def l_lista(img, post):
    hf = 600
    foto(img, post["foto"], (0, 0, W, hf), post.get("foco", 0.5), post.get("foco_y", 0.4))
    degrade_v(img, (0, 0, W, 240), "#0E1014", 0.55, 0)
    topo(img, post)
    itens = post["itens"][:6]
    badge = post.get("destaque_foto") or f"{len(itens)} frentes no artigo"
    fb = fonte("texto", 22, 700)
    bw = larg(badge, fb) + 90
    vidro(img, (M, hf - 150, M + bw, hf - 92), 29, a=0.36)
    svg(img, f'<circle cx="{M+30}" cy="{hf-121}" r="9" fill="{LARANJA}"/>')
    texto(img, (M + 52, hf - 113), badge, fb, BRANCO)
    y0 = hf - 56
    sombra(img, (0, y0, W, H + 60), 46, cor=(20, 20, 20, 60), blur=24, off=-6)
    caixa(img, (0, y0, W, H + 60), 46, CREME)
    espiral(img, W - 110, y0 + 150, 170, 2.4, ("#FF4700", "#FFAB42"), 2, 0.22, giro=2.4)
    rotulo(img, post.get("selo", ""), M, y0 + 70, "#E8410F")
    yb = titulo_v3(img, post["titulo"], M, y0 + 92, W - 2 * M - 120, GRAFITE, ("#FF470D", "#FF8A12"),
                   tmax=70, tmin=52, max_linhas=2, lh=1.02)
    cols = 2
    rows = math.ceil(len(itens) / cols)
    gx, gy0, gy1 = 40, yb + 40, 1162
    cw = (W - 2 * M - gx) / cols
    ch = (gy1 - gy0) / rows
    fnum, ft, fx = fonte("titulo", 34, 700), fonte("texto", 25, 700), fonte("texto", 19, 500)
    for i, it in enumerate(itens):
        c, r = i % cols, i // cols
        x = M + c * (cw + gx)
        y = gy0 + r * ch
        if r > 0:
            svg(img, f'<rect x="{x}" y="{y-6}" width="{cw}" height="1.5" fill="#E2DBD2"/>')
        texto_degrade(img, (x, y + 40), f"{i+1:02d}", fnum, ["#FF4700", "#FFAB42"])
        texto(img, (x + 62, y + 38), it["titulo"], ft, GRAFITE)
        multilinha(img, it["texto"], x + 62, y + 66, cw - 66, fx, "#5D6371", 24, 2)
    cta(img, post, "claro")


def l_numero(img, post):
    hf = 640
    foto(img, post["foto"], (0, 0, W, hf), post.get("foco", 0.5), post.get("foco_y", 0.4))
    degrade_v(img, (0, 0, W, 240), "#0E1014", 0.5, 0)
    topo(img, post)
    nota = post.get("nota")
    if nota:
        fb = fonte("texto", 22, 700)
        bw = larg(nota, fb) + 96
        vidro(img, (M, hf - 150, M + bw, hf - 92), 29, a=0.40)
        icone(img, "relogio", M + 32, hf - 121, tam=24, cor="#FFC233", fundo=None)
        texto(img, (M + 58, hf - 113), nota, fb, BRANCO)
    y0 = hf - 56
    sombra(img, (0, y0, W, H + 60), 46, cor=(60, 15, 0, 80), blur=24, off=-6)
    svg(img, f'<rect x="0" y="{y0}" width="{W}" height="{H-y0+60}" rx="46" fill="url(#nl)"/>',
        '<linearGradient id="nl" x1="0" x2="0.35" y1="0" y2="1"><stop offset="0" stop-color="#FF6A1F"/>'
        '<stop offset="0.55" stop-color="#F0500F"/><stop offset="1" stop-color="#C9390A"/></linearGradient>')
    espiral(img, W - 120, y0 + 190, 230, 2.5, ("#FFFFFF", "#FFD60A"), 2, 0.30, giro=2.0)
    rotulo(img, post.get("selo", ""), M, y0 + 68, BRANCO, ponto="#FFD60A")
    yb = titulo_v3(img, post["titulo"], M, y0 + 88, W - 2 * M - 60, BRANCO, (GRAFITE, GRAFITE),
                   tmax=64, tmin=48, max_linhas=2, lh=1.02)
    partes = post["numero"].split("|")
    fn = fonte("titulo", 92, 700)
    fpeq = fonte("titulo", 50, 600)
    yn = yb + 128
    texto(img, (M, yn), partes[0], fn, BRANCO)
    if len(partes) > 1:
        texto(img, (M + larg(partes[0], fn) + 22, yn), partes[1], fpeq, "#FFE3D2")
    if post.get("rotulo"):
        texto(img, (M, yn + 40), post["rotulo"], fonte("texto", 21, 600), "#FFE3D2")
    cards = post.get("cartoes", [])[:3]
    if cards:
        gx = 18
        cy0, cy1 = 1150 - 184, 1150
        cw = (W - 2 * M - gx * (len(cards) - 1)) / len(cards)
        for i, c in enumerate(cards):
            x = M + i * (cw + gx)
            caixa(img, (x, cy0, x + cw, cy1), 24, BRANCO)
            texto_esp(img, (x + 24, cy0 + 42), c["titulo"].upper(), fonte("texto", 16, 800), "#E8410F", 0.14)
            vs = c["valor"].split("|")
            fv = fonte("titulo", 34, 700)
            fv2 = fonte("texto", 20, 600)
            if vs[0].startswith("R$"):
                texto(img, (x + 24, cy0 + 96), vs[0], fv, GRAFITE)
                if len(vs) > 1:
                    texto(img, (x + 24, cy0 + 128), vs[1], fv2, "#5D6371")
            else:  # "Acima de|R$ 1.500"
                texto(img, (x + 24, cy0 + 70), vs[0], fv2, "#5D6371")
                texto(img, (x + 24, cy0 + 112), " ".join(vs[1:]), fv, GRAFITE)
            svg(img, f'<rect x="{x+24}" y="{cy1-28}" width="44" height="5" rx="2.5" fill="url(#cb)"/>',
                '<linearGradient id="cb" x1="0" x2="1"><stop offset="0" stop-color="#FF4700"/>'
                '<stop offset="1" stop-color="#FFAB42"/></linearGradient>')
    cta(img, post, "laranja")


def l_capa(img, post):
    foto(img, post["foto"], (0, 0, W, H), post.get("foco", 0.5), post.get("foco_y", 0.4))
    degrade_v(img, (0, 0, W, 260), "#0E1014", 0.6, 0)
    degrade_v(img, (0, 470, W, H), GRAFITE_FUNDO, 0, 0.97, meio=(0.38, 0.8))
    topo(img, post)
    y = 760
    rotulo(img, post.get("selo", ""), M, y, AMBAR)
    yb = titulo_v3(img, post["titulo"], M, y + 26, W - 2 * M - 40, BRANCO, ("#FF6A1F", "#FFAB42", "#FFD60A"),
                   tmax=100, tmin=64, max_linhas=3, lh=0.98)
    if post.get("resumo"):
        multilinha(img, post["resumo"], M, yb + 56, W - 2 * M - 80, fonte("texto", 27, 500), "#E3E5EA", 38, 3)
    cta(img, post, "escuro")


def l_frase(img, post):
    foto(img, post["foto"], (0, 0, W, H), post.get("foco", 0.5), post.get("foco_y", 0.4))
    caixa(img, (0, 0, W, H), 0, (14, 16, 20, 150))
    topo(img, post)
    rotulo(img, post.get("selo", ""), M, 430, AMBAR)
    ff = fonte("titulo", 150, 700)
    texto_degrade(img, (M - 6, 560), "“", ff, ["#FF4700", "#FFAB42"])
    yb = titulo_v3(img, post["frase"], M, 560, W - 2 * M - 20, BRANCO, ("#FF6A1F", "#FFAB42", "#FFD60A"),
                   tmax=76, tmin=52, max_linhas=5, lh=1.08)
    if post.get("autor"):
        texto(img, (M, yb + 64), post["autor"], fonte("texto", 24, 600), "#C9CDD6")
    cta(img, post, "escuro")


LAYOUTS = {"manchete": l_manchete, "lista": l_lista, "numero": l_numero, "capa": l_capa, "frase": l_frase}


def arte(post, saida):
    layout = post.get("layout", "manchete")
    if layout not in LAYOUTS:
        raise SystemExit(f"layout desconhecido: {layout} (use {', '.join(LAYOUTS)})")
    if not post.get("foto"):
        raise SystemExit(f"{post.get('arquivo')}: falta o campo foto (imagem do acervo)")
    img = Image.new("RGBA", (W * S, H * S), hexc(GRAFITE_FUNDO))
    LAYOUTS[layout](img, post)
    grao(img, 6)
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(saida, "JPEG", quality=95, subsampling=0, optimize=True)
    return saida


CASAL = {"mulher-cacheada", "homem-barba-oculos", "ilustracao-casal", "ilustracao-mulher-cacheada"}
SEM_ROSTO = {"maos", "outras-pessoas"}


def avisar_rostos(posts):
    """Avisa quando um rosto do acervo se repete no lote (regra do Wesley, 23/12/2026):
    não repetir rosto na mesma semana, o casal do kit entra no máximo em 1 post
    e o camaleão aparece em no máximo um terço dos posts."""
    try:
        acervo = json.load(open(os.path.join(BASE, "acervo.json"), encoding="utf-8"))["imagens"]
    except (OSError, KeyError, ValueError):
        return
    pessoas = {e["nome"]: e.get("pessoas", []) for e in acervo}
    rostos, casal = {}, []
    for p in posts:
        nome = p.get("foto", "")
        nome = nome[:-4] if nome.endswith(".jpg") else nome
        if nome not in pessoas:
            print(f"aviso: {p['arquivo']}: foto {nome} sem o campo pessoas no acervo.json")
            continue
        quem = [q for q in pessoas[nome] if q not in SEM_ROSTO]
        if any(q in CASAL for q in quem):
            casal.append(p["arquivo"])
        for q in quem:
            if q in CASAL:
                continue
            if q in rostos:
                print(f"aviso: rosto {q} repetido no lote ({rostos[q]} e {p['arquivo']})")
            rostos[q] = p["arquivo"]
    if len(casal) > 1:
        print(f"aviso: o casal do acervo aparece em {len(casal)} posts do lote (máximo 1): {', '.join(casal)}")
    cam = [p["arquivo"] for p in posts
           if any(e["nome"] == (p.get("foto", "")[:-4] if p.get("foto", "").endswith(".jpg") else p.get("foto", "")) and e.get("camaleao")
                  for e in acervo)]
    if len(cam) * 3 > len(posts):
        print(f"aviso: o camaleão aparece em {len(cam)} de {len(posts)} posts do lote (máximo um terço)")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    posts = json.load(open(sys.argv[1], encoding="utf-8"))
    vistos = {}
    for p in posts:
        for campo in ("layout", "foto"):
            chave = (p.get("dia", ""), campo, p.get(campo))
            if chave in vistos:
                print(f"aviso: {campo} {p.get(campo)} repetido no mesmo dia ({vistos[chave]} e {p['arquivo']})")
            vistos[chave] = p["arquivo"]
    avisar_rostos(posts)
    os.makedirs(sys.argv[2], exist_ok=True)
    for p in posts:
        caminho = os.path.join(sys.argv[2], p["arquivo"])
        arte(p, caminho)
        previa = ficha_banco(p.get("foto", ""))
        print(caminho + ("  PRÉVIA, NÃO PUBLICAR: gere de novo onde a pasta fotos-banco existe" if previa else ""))


if __name__ == "__main__":
    main()

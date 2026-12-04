"""Gerador de artes da Agência Colors, versão 2 (posts 1080x1350 para Instagram e Facebook).

Uso:
    python3 metodo/colors.py posts.json pasta_saida

posts.json é uma lista de posts. Cada post escolhe um "layout" pelo tipo do artigo:

  capa        página do artigo num navegador (artigo de guia, "o que é", "como fazer")
  lista       cartões numerados com ícones (passo a passo, checklist, "X formas de")
  numero      um número grande do artigo e cartões com o detalhe (preço, prazo, dado)
  pergunta    conversa de chat: pergunta do cliente e resposta curta (dúvida direta, IA)
  comparacao  2 ou 3 colunas lado a lado (A ou B, plataformas, canais)
  cena        foto de cena da marca em destaque, sem camaleão (institucional, bastidores)
  citacao     frase forte do artigo com aspas grandes (opinião, regra de ouro)

Regra do dia: os 3 posts do dia usam 3 layouts diferentes e, quando der, 3 temas de cor
diferentes. Use só fatos que estão no artigo (preços, prazos, números, nomes).

Campos comuns:
    arquivo   nome do JPEG de saída
    dia       data do post (AAAA-MM-DD); o gerador avisa se um layout repetir no mesmo dia
    layout    um dos layouts acima
    tema      "claro" | "grafite" | "laranja" (cada layout tem um padrão)
    selo      categoria curta (vira caixa alta)
    titulo    texto do título; *palavras* entre asteriscos ganham o degradê da marca
    link      endereço do artigo (aparece na barra do rodapé)
    rodape    "Artigo novo" | "Artigo atualizado" (etiqueta no canto de cima)
    chamada   texto do botão do rodapé (padrão "Leia no blog")
    camaleao  "sim" | "nao" | "esquerda" | "direita" (se e onde aparece; cada layout tem padrão)
    imagem    caminho local de uma imagem do artigo (opcional; vira o destaque de capa ou cena)

Campos por layout:
    capa        resumo (1 a 2 frases), cena (arquivo em colors/cenas, opcional), foco (0 a 1)
    lista       itens: [{"icone", "titulo", "texto"}] (3 a 6; 5 ou 6 viram grade de 2 colunas)
    numero      numero ("R$ 500|a R$ 1.500": a barra quebra a linha), rotulo,
                cartoes: [{"titulo", "valor"}] (2 ou 3), nota (opcional, com ícone de relógio)
    pergunta    pergunta, resposta, pontos: [texto] (2 a 4), dado (opcional), janela (opcional)
    comparacao  colunas: [{"nome", "icone", "destaque": true/false, "linhas": [[rotulo, valor]]}]
    cena        cena (arquivo em colors/cenas), foco (0 a 1), texto, tags
    citacao     frase, autor

Ícones (iguais aos das imagens do site): ver colors/icones.json e ICONES abaixo.

Regras da marca (Guia da Marca Agência Colors): logo pronta (nunca redesenhar, sem sombra),
logo branca sobre laranja, Space Grotesk nos títulos, Inter nos textos, Kanit só na logo,
camaleão sempre inteiro (pode olhar para os dois lados), laranja como cor principal, sem travessão.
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


# ---------------------------------------------------------------- layouts
def l_capa(img, t, post):
    """Página do artigo num navegador: conversa direto com o site."""
    lado = lado_camaleao(post, "direita")
    selo(img, t, post.get("selo", "Blog"), M, 190)
    janela = (M, 300, W - M, 1172)
    brilho(img, W / 2, 760, 560, 420, t["brilho"], t["brilho_a"])
    sombra(img, janela, 30, cor=t["sombra"], blur=34, off=20)
    caixa(img, janela, 30, BRANCO)
    x0, y0, x1, y1 = janela
    caixa(img, (x0, y0, x1, y0 + 64), 30, "#F1F2F6")
    caixa(img, (x0, y0 + 34, x1, y0 + 64), 0, "#F1F2F6")
    svg(img, "".join(f'<circle cx="{x0+34+i*24}" cy="{y0+32}" r="7" fill="{c}"/>'
                     for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"])))
    caixa(img, (x0 + 120, y0 + 14, x1 - 24, y0 + 50), 18, BRANCO)
    icone(img, "escudo", x0 + 144, y0 + 32, tam=18, cor="#2BA84A", fundo=None)
    link = post.get("link", "agenciacolors.digital").replace("https://", "").rstrip("/")
    fl = fonte("texto", 19, 500)
    while larg(link, fl) > (x1 - x0 - 210):
        link = link[:-2] + "…"
    texto(img, (x0 + 166, y0 + 39), link, fl, "#4B5160")
    hx0, hy0, hx1, hy1 = x0, y0 + 64, x1, y0 + 440
    if post.get("imagem") and os.path.exists(post["imagem"]):
        foto_recortada(img, post["imagem"], (hx0, hy0, hx1, hy1))
    else:
        cena = post.get("cena", "escritorio-virtual-claro.jpg")
        foto_recortada(img, cena if "/" in cena else "cenas/" + cena, (hx0, hy0, hx1, hy1), foco=post.get("foco", 0.5),
                       foco_y=post.get("foco_y", 0.5))
    caixa_degrade(img, (hx0, hy1 - 6, hx1, hy1 + 2), 0, list(DEGRADE_LOGO))
    tx = x0 + 44
    tt = dict(t, destaque=("#FF470D", LARANJA_CLARO))
    yb = titulo(img, tt, post["titulo"], tx, hy1 + 40, (x1 - x0) - 88, tmax=62, tmin=42, max_linhas=3, cor=GRAFITE)
    f = fonte("texto", 26, 400)
    yr = paragrafo(img, post.get("resumo", ""), tx, yb + 58, (x1 - x0) - 88, f, "#4B5160", 38, max_linhas=3)
    yl = max(yr + 40, y1 - 90)
    for i, wl in enumerate([0.88, 0.64]):
        if yl + i * 28 + 12 < y1 - 30:
            caixa(img, (tx, yl + i * 28, tx + (x1 - x0 - 88) * wl, yl + i * 28 + 12), 6, "#ECEEF2")
    if lado:
        cx = W - M - 150 if lado == "direita" else M + 150
        camaleao(img, cx, y0 + 4, 300, olha="esquerda" if lado == "direita" else "direita")


def l_lista(img, t, post):
    itens = post["itens"][:6]
    lado = lado_camaleao(post, "nao" if len(itens) >= 5 else "direita")
    selo(img, t, post.get("selo", "Blog"), M, 190)
    maxw = W - 2 * M - (290 if lado else 0)
    yb = titulo(img, t, post["titulo"], M, 266, maxw, tmax=80, tmin=52, max_linhas=3)
    n = len(itens)
    if not lado:
        pontos_grade(img, W - M - 236, 150, 10, 5, 26, LARANJA, a=0.22)
    gy0 = max(yb + 70, 500)
    gy1 = 1176
    brilho(img, W / 2, (gy0 + gy1) / 2, 560, 360, t["brilho"], t["brilho_a"])
    if n >= 5:
        gap = 20
        rows = (n + 1) // 2
        cw = (W - 2 * M - gap) / 2
        ch = (gy1 - gy0 - gap * (rows - 1)) / rows
        for k, it in enumerate(itens):
            bx0 = M + (k % 2) * (cw + gap)
            by0 = gy0 + (k // 2) * (ch + gap)
            box = (bx0, by0, bx0 + cw, by0 + ch)
            sombra(img, box, 26, cor=t["sombra"], blur=18, off=10)
            caixa(img, box, 26, t["cartao"], borda=t["linha"] if post["tema"] == "grafite" else None)
            icone(img, it.get("icone", "check"), bx0 + 56, by0 + 54, tam=32, fundo=LARANJA, fundo2=LARANJA_CLARO, r=29)
            texto(img, (bx0 + cw - 28, by0 + 68), f"{k+1:02d}", fonte("titulo", 40, 700), t["numero"], anchor="rs")
            ft = fonte("titulo", 28, 700)
            yt = by0 + 122
            for ln in quebrar(it["titulo"], ft, cw - 60)[:2]:
                texto(img, (bx0 + 30, yt), ln, ft, t["cartao_txt"])
                yt += 33
            if it.get("texto"):
                sobra = int((by0 + ch - 16 - yt) // 28) + 1
                paragrafo(img, it["texto"], bx0 + 30, yt, cw - 58, fonte("texto", 21, 400), t["cartao_suave"], 28, max(1, sobra))
    else:
        gap = 18
        ch = min(176, (gy1 - gy0 - gap * (n - 1)) / n)
        for k, it in enumerate(itens):
            by0 = gy0 + k * (ch + gap)
            box = (M, by0, W - M, by0 + ch)
            sombra(img, box, 26, cor=t["sombra"], blur=18, off=10)
            caixa(img, box, 26, t["cartao"], borda=t["linha"] if post["tema"] == "grafite" else None)
            icone(img, it.get("icone", "check"), M + 66, by0 + ch / 2, tam=38, fundo=LARANJA, fundo2=LARANJA_CLARO, r=34)
            texto(img, (W - M - 34, by0 + ch / 2 + 18), f"{k+1:02d}", fonte("titulo", 48, 700), t["numero"], anchor="rs")
            tem_txt = bool(it.get("texto"))
            texto(img, (M + 128, by0 + ch / 2 - 10 if tem_txt else by0 + ch / 2 + 11), it["titulo"],
                  fonte("titulo", 31, 700), t["cartao_txt"])
            if tem_txt:
                paragrafo(img, it["texto"], M + 128, by0 + ch / 2 + 28, W - 2 * M - 250, fonte("texto", 22, 400), t["cartao_suave"], 28, 2)
    if lado:
        cx = W - M - 135
        camaleao(img, cx, gy0 + 6, 260, olha="esquerda")


def l_numero(img, t, post):
    """Número grande do artigo num cartão grafite, camaleão sobre anéis dentro do cartão e cartões de detalhe."""
    lado = lado_camaleao(post, "direita")
    laranja = post["tema"] == "laranja"
    selo(img, t, post.get("selo", "Blog"), M, 190)
    yb = titulo(img, t, post["titulo"], M, 266, W - 2 * M, tmax=84, tmin=54, max_linhas=3)
    cartoes = post.get("cartoes", [])[:3]
    cy0 = max(yb + 64, 440)
    cy1 = cy0 + (462 if cartoes else 600)
    box = (M, cy0, W - M, cy1)
    sombra(img, box, 36, cor=(60, 15, 0, 130) if laranja else t["sombra"], blur=30, off=18)
    caixa(img, box, 36, GRAFITE)
    pontos_grade(img, W - M - 300, cy0 + 40, 10, 4, 26, BRANCO, a=0.09)
    brilho(img, M + 300, cy0 + 240, 380, 190, LARANJA, 0.24)
    caixa_degrade(img, (M + 48, cy0 + 46, M + 110, cy0 + 52), 3, list(DEGRADE_LOGO))
    texto(img, (M + 48, cy0 + 92), post.get("rotulo", "").upper(), fonte("texto", 22, 700), AMBAR)
    zona_cam = 330 if lado else 0
    if lado:
        cx = W - M - 190 if lado == "direita" else M + 190
        camaleao(img, cx, cy1 - 70, 300, olha="esquerda" if lado == "direita" else "direita", aneis=True,
                 anel_cor=LARANJA, anel_a=0.6)
    partes = [p.strip() for p in post["numero"].split("|")]
    tem_nota = bool(post.get("nota"))
    topo_n = cy0 + 124
    fundo_n = cy1 - (108 if tem_nota else 48)
    area_w = W - 2 * M - 96 - zona_cam
    x_n = M + 44 if lado != "esquerda" else M + 44 + zona_cam
    for tam in range(156, 56, -4):
        fn = fonte("titulo", tam, 700)
        if all(larg(p, fn) <= area_w for p in partes) and tam * (0.78 + 1.0 * (len(partes) - 1)) <= fundo_n - topo_n:
            break
    yn = topo_n + tam * 0.78 + max(0, ((fundo_n - topo_n) - tam * (0.78 + 1.0 * (len(partes) - 1))) / 2)
    for p in partes:
        texto_degrade(img, (x_n, yn), p, fn, DEGRADE_LOGO)
        yn += tam * 1.0
    if tem_nota:
        fnota = fonte("texto", 24, 600)
        caixa(img, (x_n, cy1 - 78, x_n + larg(post["nota"], fnota) + 82, cy1 - 30), 24, (255, 255, 255, 20))
        icone(img, "relogio", x_n + 26, cy1 - 54, tam=22, cor=GRAFITE, fundo=AMBAR, r=17)
        texto(img, (x_n + 54, cy1 - 46), post["nota"], fnota, "#E8EAEF")
    if cartoes:
        gap = 20
        n = len(cartoes)
        cw = (W - 2 * M - gap * (n - 1)) / n
        ky0, ky1 = cy1 + 28, 1180
        for k, c in enumerate(cartoes):
            bx0 = M + k * (cw + gap)
            b = (bx0, ky0, bx0 + cw, ky1)
            sombra(img, b, 26, cor=(60, 15, 0, 100) if laranja else t["sombra"], blur=16, off=8)
            caixa(img, b, 26, BRANCO if laranja else t["cartao"], borda=t["linha"] if post["tema"] == "grafite" else None)
            icone(img, c.get("icone", "etiqueta"), bx0 + 50, ky0 + 50, tam=26, fundo=LARANJA, fundo2=LARANJA_CLARO, r=24)
            ft = fonte("texto", 20, 700)
            lt = quebrar(c["titulo"].upper(), ft, cw - 110)[:2]
            yt = ky0 + 58 - (len(lt) - 1) * 13
            for ln in lt:
                texto(img, (bx0 + 86, yt), ln, ft, "#7A808D" if (laranja or post["tema"] == "claro") else "#AEB3BF")
                yt += 26
            partes_v = [v.strip() for v in c["valor"].split("|")]
            for tamv in range(38, 22, -2):
                fv = fonte("titulo", tamv, 700)
                if all(larg(v, fv) <= cw - 52 for v in partes_v):
                    break
            yv = ky1 - 34 - (len(partes_v) - 1) * tamv * 1.08
            for v in partes_v:
                texto(img, (bx0 + 28, yv), v, fv, GRAFITE if laranja else t["cartao_txt"])
                yv += tamv * 1.08


def l_pergunta(img, t, post):
    lado = lado_camaleao(post, "direita")
    selo(img, t, post.get("selo", "Blog"), M, 190)
    maxw = W - 2 * M - (300 if lado else 0)
    yb = titulo(img, t, post["titulo"], M, 266, maxw, tmax=82, tmin=54, max_linhas=3)
    jy0 = max(yb + 66, 470)
    janela = (M, jy0, W - M, 1176)
    brilho(img, W / 2, (jy0 + 1176) / 2, 620, 400, LARANJA, 0.24)
    sombra(img, janela, 32, cor=(0, 0, 0, 130), blur=30, off=18)
    caixa(img, janela, 32, "#1B1E25", borda=(255, 255, 255, 34))
    x0, y0, x1, y1 = janela
    svg(img, "".join(f'<circle cx="{x0+34+i*22}" cy="{y0+34}" r="6.5" fill="{c}" fill-opacity="0.85"/>'
                     for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"])))
    texto(img, ((x0 + x1) / 2, y0 + 41), post.get("janela", "Assistente de IA"), fonte("texto", 20, 600), "#9AA0AD", anchor="ms")
    caixa(img, (x0, y0 + 66, x1, y0 + 68), 0, (255, 255, 255, 22))
    # pergunta do cliente
    fq = fonte("texto", 28, 600)
    lq = quebrar(post["pergunta"], fq, 560)
    qw = max(larg(l, fq) for l in lq) + 60
    qh = 26 + 38 * len(lq) + 14
    qx1 = x1 - 30
    qy0 = y0 + 96
    caixa_degrade(img, (qx1 - qw, qy0, qx1, qy0 + qh), 28, ["#FF6C1F", "#E8410F"])
    caixa(img, (qx1 - 36, qy0 + qh - 30, qx1, qy0 + qh), 6, "#E8410F")
    yy = qy0 + 48
    for l in lq:
        texto(img, (qx1 - qw + 30, yy), l, fq, BRANCO)
        yy += 38
    # resposta
    ay0 = qy0 + qh + 30
    svg(img, f'<circle cx="{x0+58}" cy="{ay0+28}" r="28" fill="#2E333D"/>')
    imagem(img, "logos/icone-ac-cor.png", x0 + 37, ay0 + 11, largura=42)
    bx0, bx1 = x0 + 104, x1 - 30
    fr, fp = fonte("texto", 25, 400), fonte("texto", 25, 600)
    lr = quebrar(post.get("resposta", ""), fr, bx1 - bx0 - 60)[:3]
    lps = [quebrar(p, fp, bx1 - bx0 - 124)[:2] for p in post.get("pontos", [])[:4]]
    ah = 46 + 36 * len(lr) + 8 + sum(33 * len(l) + 22 for l in lps) - 22 + 6
    caixa(img, (bx0, ay0, bx1, ay0 + ah), 28, "#2A2F38")
    caixa(img, (bx0, ay0, bx0 + 36, ay0 + 36), 6, "#2A2F38")
    yy = ay0 + 46
    for l in lr:
        texto(img, (bx0 + 30, yy), l, fr, "#DADDE4")
        yy += 36
    yy += 8
    for lp in lps:
        icone(img, "check", bx0 + 48, yy - 8, tam=20, cor=GRAFITE, fundo=AMBAR, r=16)
        for l in lp:
            texto(img, (bx0 + 80, yy), l, fp, BRANCO)
            yy += 33
        yy += 22
    if post.get("dado"):
        dy = ay0 + ah + 26
        fd = fonte("texto", 22, 600)
        dw = larg(post["dado"], fd) + 82
        caixa(img, (bx0, dy, bx0 + dw, dy + 50), 25, (255, 166, 0, 30), borda=(255, 194, 51, 120))
        icone(img, "grafico", bx0 + 32, dy + 25, tam=24, cor=AMBAR, fundo=None)
        texto(img, (bx0 + 56, dy + 33), post["dado"], fd, AMBAR)
    caixa(img, (x0 + 30, y1 - 92, x1 - 30, y1 - 30), 31, "#252932", borda=(255, 255, 255, 28))
    texto(img, (x0 + 64, y1 - 53), post.get("campo", "Pergunte o que quiser"), fonte("texto", 22, 400), "#7D8391")
    svg(img, f'<circle cx="{x1-62}" cy="{y1-61}" r="22" fill="{LARANJA}"/>'
             f'<g transform="translate({x1-74},{y1-73})" fill="none" stroke="#fff" stroke-width="2.6" '
             f'stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></g>')
    if lado:
        camaleao(img, W - M - 150, jy0 + 6, 290, olha="esquerda")


def l_comparacao(img, t, post):
    lado = lado_camaleao(post, "nao")
    selo(img, t, post.get("selo", "Blog"), M, 190)
    yb = titulo(img, t, post["titulo"], M, 266, W - 2 * M - (290 if lado else 0), tmax=78, tmin=52, max_linhas=3)
    cols = post["colunas"][:3]
    n = len(cols)
    gap = 20
    cw = (W - 2 * M - gap * (n - 1)) / n
    gy0 = max(yb + 70, 480)
    gy1 = 1176
    brilho(img, W / 2, (gy0 + gy1) / 2, 560, 360, t["brilho"], t["brilho_a"])
    for k, c in enumerate(cols):
        bx0 = M + k * (cw + gap)
        dest = c.get("destaque")
        box = (bx0, gy0 + (0 if dest else 26), bx0 + cw, gy1)
        sombra(img, box, 28, cor=t["sombra"], blur=20, off=12)
        if dest:
            caixa(img, box, 28, GRAFITE if post["tema"] != "grafite" else "#1B1E25", borda=(255, 255, 255, 30))
        else:
            caixa(img, box, 28, t["cartao"], borda=t["linha"] if post["tema"] == "grafite" else None)
        if dest:
            caixa_degrade(img, (box[0] + 28, box[1] + 18, box[2] - 28, box[1] + 24), 3, list(DEGRADE_LOGO))
        escuro = dest or post["tema"] == "grafite"
        txt_cor = BRANCO if escuro else t["cartao_txt"]
        icone(img, c.get("icone", "check"), bx0 + 58, box[1] + 76, tam=34, fundo=LARANJA, fundo2=LARANJA_CLARO, r=32)
        fn = fonte("titulo", 31 if n == 3 else 38, 700)
        yt = box[1] + 160
        for ln in quebrar(c["nome"], fn, cw - 50)[:2]:
            texto(img, (bx0 + 28, yt), ln, fn, txt_cor)
            yt += 37
        yt += 6
        linhas = c.get("linhas", [])
        passo = min(220, (gy1 - 40 - yt) / max(1, len(linhas)))
        for rot, val in linhas:
            y_ini = yt
            caixa(img, (bx0 + 28, yt, bx0 + cw - 28, yt + 2), 0, (255, 255, 255, 40) if escuro else "#ECEDF2")
            yt += 46
            texto(img, (bx0 + 28, yt), rot.upper(), fonte("texto", 19, 700), AMBAR if escuro else "#E8410F")
            yt += 44
            fv = fonte("titulo", 30 if n == 3 else 34, 700)
            for ln in quebrar(val, fv, cw - 56)[:3]:
                texto(img, (bx0 + 28, yt), ln, fv, txt_cor)
                yt += 36
            yt = max(yt + 10, y_ini + passo)
    if lado:
        camaleao(img, W - M - 135, gy0 + 6, 250, olha="esquerda")


def l_cena(img, t, post):
    """Foto de cena em destaque (escritório com a logo, sala isométrica). Sem camaleão."""
    arq = post["imagem"] if post.get("imagem") and os.path.exists(post["imagem"]) else post.get("cena", "escritorio-colors.jpg")
    if "/" not in arq:
        arq = "cenas/" + arq
    foto_recortada(img, arq, (0, 0, W, 900), foco=post.get("foco", 0.3), foco_y=post.get("foco_y", 0.5))
    escura = t["titulo"] == BRANCO
    base = "#262A33" if escura else "#F8F5F1"
    svg(img, f'<rect y="520" width="{W}" height="400" fill="url(#fd)"/><rect width="{W}" height="220" fill="url(#ft)"/>',
        f'<linearGradient id="fd" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{base}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{base}" stop-opacity="1"/></linearGradient>'
        f'<linearGradient id="ft" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.4"/>'
        f'<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>')
    caixa(img, (0, 918, W, H), 0, base)
    circuito(img, LARANJA, 0.35, "direita", 960)
    selo(img, t, post.get("selo", "Blog"), M, 800)
    yb = titulo(img, t, post["titulo"], M, 878, W - 2 * M - 60, tmax=70, tmin=46, max_linhas=2)
    yy = yb + 54
    if post.get("texto"):
        yy = paragrafo(img, post["texto"], M, yy, W - 2 * M - 80, fonte("texto", 27, 400), t["texto"], 38, 3) + 50
    if post.get("tags"):
        texto(img, (M, min(yy, 1172)), post["tags"], fonte("texto", 23, 600), LARANJA_CLARO if escura else "#E8410F")


def l_citacao(img, t, post):
    lado = lado_camaleao(post, "direita")
    selo(img, t, post.get("selo", "Blog"), M, 190)
    texto_degrade(img, (M - 8, 470), "“", fonte("titulo", 260, 700), DEGRADE_LOGO if post["tema"] != "laranja" else (GRAFITE, GRAFITE))
    yb = titulo(img, t, post["frase"], M, 410, W - 2 * M, tmax=70, tmin=46, max_linhas=5, peso=600)
    caixa_degrade(img, (M, yb + 50, M + 90, yb + 58), 4, list(DEGRADE_LOGO) if post["tema"] != "laranja" else [GRAFITE, GRAFITE])
    if post.get("autor"):
        texto(img, (M, yb + 104), post["autor"], fonte("texto", 25, 600), t["texto"])
    if lado:
        cx = W - M - 220 if lado == "direita" else M + 220
        camaleao(img, cx, 1140, 420, olha="esquerda" if lado == "direita" else "direita", aneis=True,
                 anel_cor=BRANCO if post["tema"] == "laranja" else LARANJA)


LAYOUTS = {"capa": (l_capa, "claro"), "lista": (l_lista, "claro"), "numero": (l_numero, "laranja"),
           "pergunta": (l_pergunta, "grafite"), "comparacao": (l_comparacao, "claro"),
           "cena": (l_cena, "grafite"), "citacao": (l_citacao, "grafite")}


def arte(post, saida):
    fn, tema_padrao = LAYOUTS[post.get("layout", "capa")]
    post = dict(post, layout=post.get("layout", "capa"), tema=post.get("tema", tema_padrao))
    t = TEMAS[post["tema"]]
    img = fundo(t["fundo"])
    if post["tema"] == "laranja":  # contraste: leva o fundo para o laranja da marca, mais escuro embaixo
        svg(img, f'<rect width="{W}" height="{H}" fill="url(#esc)"/>',
            '<linearGradient id="esc" x1="0" x2="0.3" y1="0" y2="1"><stop offset="0" stop-color="#F2531A" stop-opacity="0.78"/>'
            '<stop offset="0.6" stop-color="#E2470F" stop-opacity="0.82"/><stop offset="1" stop-color="#B8340A" stop-opacity="0.9"/></linearGradient>')
        circuito(img, BRANCO, 0.22, "direita", 520)
        circuito(img, BRANCO, 0.16, "esquerda", 980)
    if post["layout"] != "cena":
        brilho(img, W - 160, 210, 420, 300, t["brilho"], t["brilho_a"] * 0.8)
    fn(img, t, post)
    sem_logo = post["layout"] == "cena" and "escritorio-colors" in str(post.get("cena", "escritorio-colors")) and not post.get("imagem")
    cabecalho(img, dict(t, logo="logo-principal-cor.png") if post["layout"] == "cena" else t, post, logo=not sem_logo)
    rodape(img, t, post)
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(saida, "JPEG", quality=95, subsampling=0, optimize=True)
    return saida


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    posts = json.load(open(sys.argv[1], encoding="utf-8"))
    vistos = {}
    for p in posts:
        chave = (p.get("dia", ""), p.get("layout"))
        if chave in vistos:
            print(f"aviso: layout {p.get('layout')} repetido no mesmo dia ({vistos[chave]} e {p['arquivo']})")
        vistos[chave] = p["arquivo"]
    os.makedirs(sys.argv[2], exist_ok=True)
    for p in posts:
        caminho = os.path.join(sys.argv[2], p["arquivo"])
        arte(p, caminho)
        print(caminho)


if __name__ == "__main__":
    main()

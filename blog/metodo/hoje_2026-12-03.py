import os, sys
sys.path.insert(0, "/mnt/project-files/agencia-colors-artigos/imagens")
from gerador import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); os.makedirs(OUT, exist_ok=True)
def S(a, nome): print(nome, a.salvar(f"{OUT}/{nome}.webp"))

def capa(titulo, subtitulo, etiqueta, desenho, nome):
    a = Arte(1200, 675); a.fundo_escuro()
    tw = largura(etiqueta, 28, 700) + 44
    a.ret(72, 92, tw, 52, r=26, cor=LARANJA, sombra=False)
    a.texto(72 + tw / 2, 128, etiqueta, 28, 700, BRANCO, "middle")
    y = a.texto(72, 240, titulo, 70, 800, BRANCO, max_w=600, espaco=82)
    a.texto(72, y + 66, subtitulo, 30, 400, "#C9CBD1", max_w=560)
    desenho(a)
    a.rodape("", claro=False)
    S(a, nome)

def chip(a, x, y, t, fundo, cor, tam=28, peso=700):
    w = largura(t, tam, peso) + 48
    a.ret(x, y, w, 60, r=30, cor=fundo)
    a.texto(x + w / 2, y + 40, t, tam, peso, cor, "middle")

# ---------- N1 capa: vitrine de loja ----------
def vitrine(a):
    x, y, w, h = 730, 118, 380, 420
    a.ret(x, y, w, h, r=28, cor=BRANCO)
    a.bruto(f'<rect x="{x}" y="{y}" width="{w}" height="56" rx="28" fill="#F3F0EB"/><rect x="{x}" y="{y+28}" width="{w}" height="28" fill="#F3F0EB"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        a.circulo(x + 34 + i * 26, y + 28, 7, c)
    for r_ in range(2):
        for c_ in range(2):
            px, py = x + 30 + c_ * 168, y + 82 + r_ * 160
            a.bruto(f'<rect x="{px}" y="{py}" width="152" height="96" rx="14" fill="{LARANJA_CLARO if (r_+c_)%2==0 else "#EEF0F4"}"/>')
            a.bruto(f'<rect x="{px}" y="{py+110}" width="110" height="12" rx="6" fill="#E3E0DA"/>')
            a.bruto(f'<rect x="{px}" y="{py+130}" width="64" height="12" rx="6" fill="{LARANJA}"/>')
    a.icone("carrinho", x + w - 6, y + 6, tam=52, fundo=LARANJA, r=46)
    chip(a, 660, 196, "R$ 40 por ano", LARANJA, BRANCO)
    chip(a, 664, 330, "3% a 5% por venda", BRANCO, GRAFITE)
    chip(a, 700, 500, "R$ 0 a R$ 239 por mês", GRAFITE_2, BRANCO)
capa("Quanto custa uma loja virtual em 2026", "Plataformas, taxas e custos mensais", "GUIA DE PREÇOS 2026", vitrine, "n1-capa")

# ---------- N1 resumo ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Em resumo", "Os 3 tipos de custo da loja virtual")
cards = [("dinheiro", "UMA VEZ", "R$ 5 mil a\nR$ 20 mil+", "Criação da loja"),
         ("calendario", "TODO MÊS", "R$ 0 a\nR$ 239", "Plataforma pronta"),
         ("porcento", "A CADA VENDA", "3% a 5%", "Taxa do pagamento")]
cw, y0 = 330, yt + 70
for i, (ic, lab, val, desc) in enumerate(cards):
    x = 72 + i * (cw + 33)
    a.ret(x, y0, cw, 360, r=28)
    a.icone(ic, x + 70, y0 + 74, tam=48, r=40)
    a.texto(x + 32, y0 + 166, lab, 28, 700, LARANJA_ESCURO)
    yv = a.texto(x + 32, y0 + 222, val, 44, 800, GRAFITE, max_w=cw - 60, espaco=52)
    a.texto(x + 32, yv + 50, desc, 30, 400, CINZA, max_w=cw - 60)
a.texto(72, y0 + 412, "Mais o domínio .com.br: R$ 40 por ano no Registro.br.", 30, 600, GRAFITE)
a.rodape("Preços de 03/12/2026")
S(a, "n1-resumo-custos")

# ---------- N1 plataformas ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Comparação", "Plano de entrada de cada plataforma")
pl = [("Nuvemshop", "Grátis", "plano Começo, só a taxa"),
      ("Tray", "R$ 59/mês", "Lançamento, no plano anual"),
      ("Shopify", "R$ 89/mês", "Basic, no plano anual"),
      ("WooCommerce", "Grátis", "plugin, mais hospedagem")]
cw, ch, y0 = 516, 196, yt + 52
for i, (n, v, nota) in enumerate(pl):
    x = 72 + (i % 2) * (cw + 24); y = y0 + (i // 2) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.bruto(f'<rect x="{x}" y="{y+30}" width="8" height="{ch-60}" rx="4" fill="{LARANJA}"/>')
    a.texto(x + 40, y + 60, n, 32, 700, CINZA)
    a.texto(x + 40, y + 124, v, 52, 800, LARANJA)
    a.texto(x + 40, y + 168, nota, 28, 400, GRAFITE)
a.rodape("Páginas oficiais, 03/12/2026")
S(a, "n1-plataformas")

# ---------- N1 exemplo ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Simulação", "A taxa pesa mais que o plano", "Loja que vende R$ 10 mil por mês na Nuvemshop Essencial")
y0 = yt + 56
a.ret(72, y0, 390, 400, r=28, cor=GRAFITE)
a.texto(108, y0 + 70, "Custo total", 30, 600, "#C9CBD1")
a.texto(108, y0 + 150, "R$ 489", 72, 800, LARANJA)
a.texto(108, y0 + 196, "por mês", 30, 400, "#C9CBD1")
a.bruto(f'<rect x="108" y="{y0+236}" width="288" height="2" fill="#4a4f5c"/>')
a.texto(108, y0 + 290, "A taxa é cerca de\n6 vezes o valor\nda mensalidade.", 30, 600, BRANCO, max_w=320, espaco=40)
bx, bw = 510, 618
rows = [("Taxa do Nuvem Pago (4,19%)", 419, "R$ 419", LARANJA), ("Mensalidade do plano", 67, "R$ 67", GRAFITE), ("Domínio", 3.33, "R$ 3", GRAFITE)]
for i, (n, v, rot, cor) in enumerate(rows):
    y = y0 + 40 + i * 132
    a.texto(bx, y, n, 30, 600, GRAFITE)
    a.texto(bx + bw, y, rot, 34, 800, cor, "end")
    a.ret(bx, y + 22, bw, 40, r=20, cor="#ECE8E2", sombra=False)
    a.ret(bx, y + 22, max(40, bw * v / 419), 40, r=20, cor=cor, sombra=False)
a.rodape("Plano anual, taxa mínima")
S(a, "n1-exemplo-taxa")

# ---------- N1 checklist ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Checklist", "O que pedir no orçamento da loja")
itens = [("etiqueta", "Plataforma e mensalidade"), ("caixa", "Cadastro dos produtos"), ("cartao", "Pix, cartão e frete prontos"),
         ("paleta", "Layout da loja"), ("calendario", "Prazo e etapas"), ("suporte", "Suporte depois do lançamento")]
cw, ch, y0 = 336, 200, yt + 60
for i, (ic, t) in enumerate(itens):
    x = 72 + (i % 3) * (cw + 24); y = y0 + (i // 3) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.icone(ic, x + 64, y + 64, tam=44, r=36)
    a.circulo(x + cw - 44, y + 52, 18, "#E6F5EE")
    a.bruto(f'<path d="M{x+cw-53} {y+52} l6 6 l11 -12" stroke="{VERDE}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    a.texto(x + 32, y + 140, t, 30, 700, GRAFITE, max_w=cw - 56, espaco=38)
a.rodape()
S(a, "n1-checklist-orcamento")

# ---------- U1 capa: navegador ----------
def navegador(a):
    x, y, w, h = 690, 130, 440, 360
    a.ret(x, y, w, h, r=26, cor=BRANCO)
    a.bruto(f'<rect x="{x}" y="{y}" width="{w}" height="52" rx="26" fill="#F3F0EB"/><rect x="{x}" y="{y+26}" width="{w}" height="26" fill="#F3F0EB"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        a.circulo(x + 32 + i * 24, y + 26, 7, c)
    a.bruto(f'<rect x="{x+110}" y="{y+14}" width="290" height="24" rx="12" fill="#FFFFFF"/>')
    g = a._id("lg")
    a.defs.append(f'<linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{LARANJA}"/><stop offset="1" stop-color="#FF8A4C"/></linearGradient>')
    a.bruto(f'<rect x="{x+28}" y="{y+76}" width="{w-56}" height="130" rx="16" fill="url(#{g})"/>')
    a.bruto(f'<rect x="{x+52}" y="{y+108}" width="200" height="16" rx="8" fill="#FFFFFF" fill-opacity="0.9"/>')
    a.bruto(f'<rect x="{x+52}" y="{y+136}" width="140" height="12" rx="6" fill="#FFFFFF" fill-opacity="0.6"/>')
    a.bruto(f'<rect x="{x+52}" y="{y+164}" width="96" height="24" rx="12" fill="{GRAFITE}"/>')
    for i in range(3):
        a.bruto(f'<rect x="{x+28+i*134}" y="{y+226}" width="118" height="100" rx="14" fill="{"#EEF0F4" if i!=1 else LARANJA_CLARO}"/>')
    chip(a, 620, 470, "a partir de R$ 500", LARANJA, BRANCO, tam=32)
    a.icone("globo", x + w - 6, y + 4, tam=50, fundo=GRAFITE_2, r=44)
capa("Quanto custa um site em 2026", "Preços por tipo, custos e prazos", "TABELA DE PREÇOS 2026", navegador, "u1-capa")

# ---------- U1 tabela por tipo ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Tabela 2026", "Quanto custa um site por tipo")
tipos = [("raio", "Landing page", "R$ 500 a R$ 1.500"), ("paginas", "Site básico", "R$ 500 a R$ 2.500"),
         ("navegador", "Site institucional", "R$ 2.500 a R$ 7.000"), ("carrinho", "Loja virtual", "R$ 5 mil a R$ 20 mil+"),
         ("globo", "Portal ou sob medida", "R$ 15 mil a R$ 50 mil+")]
y0, rh = yt + 40, 78
for i, (ic, n, v) in enumerate(tipos):
    y = y0 + i * (rh + 12)
    a.ret(72, y, 1056, rh, r=22)
    a.icone(ic, 122, y + rh / 2, tam=36, r=28)
    a.texto(172, y + rh / 2 + 11, n, 32, 700, GRAFITE)
    a.texto(1092, y + rh / 2 + 13, v, 36, 800, LARANJA, "end")
a.rodape("Valores de criação, dez/2026")
S(a, "u1-tabela-por-tipo")

# ---------- U1 custos mensais ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Custos recorrentes", "Quanto custa manter o site no ar")
cs = [("globo", "Domínio .com.br", "R$ 40 por ano", True), ("servidor", "Hospedagem", "R$ 30 a R$ 150/mês", True),
      ("chave", "Manutenção", "R$ 300 a R$ 1.000/mês", False), ("megafone", "Conteúdo e marketing", "conforme a estratégia", False)]
cw, ch, y0 = 516, 196, yt + 56
for i, (ic, n, v, ob) in enumerate(cs):
    x = 72 + (i % 2) * (cw + 24); y = y0 + (i // 2) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.icone(ic, x + 66, y + 66, tam=44, r=36)
    t = "Obrigatório" if ob else "Opcional"
    tw = largura(t, 28, 700) + 36
    a.ret(x + cw - tw - 28, y + 40, tw, 48, r=24, cor="#E6F5EE" if ob else "#EEF0F4", sombra=False)
    a.texto(x + cw - tw / 2 - 28, y + 74, t, 28, 700, VERDE if ob else CINZA, "middle")
    a.texto(x + 32, y + 140, n, 30, 600, CINZA)
    a.texto(x + 32, y + 178, v, 34, 800, GRAFITE if v.startswith("conforme") else LARANJA)
a.rodape("Domínio: Registro.br, 03/12/2026")
S(a, "u1-custos-mensais")

# ---------- U1 exemplo primeiro ano ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Simulação", "Primeiro ano de um site institucional")
y0 = yt + 56
a.ret(72, y0, 500, 420, r=28)
a.texto(110, y0 + 66, "Primeiro ano", 30, 700, CINZA)
a.texto(110, y0 + 146, "R$ 5.000", 72, 800, LARANJA)
linhas = [("Criação do site", "R$ 4.000"), ("Hospedagem", "R$ 960"), ("Domínio .com.br", "R$ 40")]
for i, (n, v) in enumerate(linhas):
    y = y0 + 222 + i * 60
    a.bruto(f'<rect x="110" y="{y-40}" width="424" height="1.5" fill="{LINHA}"/>')
    a.texto(110, y, n, 28, 400, GRAFITE)
    a.texto(534, y, v, 28, 700, GRAFITE, "end")
a.icone("seta", 600, y0 + 210, tam=30, r=28, fundo=LARANJA, cor=BRANCO)
a.ret(628, y0, 500, 420, r=28, cor=GRAFITE)
a.texto(666, y0 + 66, "Do 2º ano em diante", 30, 700, "#C9CBD1")
a.texto(666, y0 + 146, "R$ 1.000", 72, 800, BRANCO)
for i, (n, v) in enumerate(linhas[1:]):
    y = y0 + 222 + i * 60
    a.bruto(f'<rect x="666" y="{y-40}" width="424" height="1.5" fill="#4a4f5c"/>')
    a.texto(666, y, n, 28, 400, "#E7E8EC")
    a.texto(1090, y, v, 28, 700, BRANCO, "end")
a.texto(666, y0 + 372, "por ano, sem manutenção", 28, 400, "#C9CBD1")
a.rodape("Exemplo ilustrativo")
S(a, "u1-exemplo-primeiro-ano")

# ---------- U1 fatores ----------
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Fatores", "O que faz o preço de um site subir")
fs = [("paginas", "Páginas", "quantidade e layout"), ("paleta", "Design", "exclusivo ou tema"),
      ("imagem", "Textos e fotos", "quem produz"), ("plug", "Integrações", "CRM, ERP, agenda"),
      ("lupa", "SEO e velocidade", "feito para o Google"), ("relogio", "Prazo", "urgência custa mais")]
cw, ch, y0 = 336, 204, yt + 56
for i, (ic, t, s_) in enumerate(fs):
    x = 72 + (i % 3) * (cw + 24); y = y0 + (i // 3) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.icone(ic, x + 64, y + 62, tam=44, r=36)
    a.texto(x + cw - 34, y + 74, f"0{i+1}", 40, 800, "#EDE6DE", "end")
    a.texto(x + 32, y + 142, t, 30, 700, GRAFITE, max_w=cw - 56)
    a.texto(x + 32, y + 180, s_, 28, 400, CINZA)
a.rodape()
S(a, "u1-fatores-preco")

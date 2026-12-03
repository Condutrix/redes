from base import *

# ================= N4: landing page =================
def lp(a):
    x, y, w, h = 690, 104, 440, 440
    janela(a, x, y, w, h)
    a.bruto(f'<rect x="{x+28}" y="{y+76}" width="{w-56}" height="190" rx="16" fill="{LARANJA_CLARO}"/>')
    a.bruto(f'<rect x="{x+52}" y="{y+110}" width="250" height="18" rx="9" fill="{GRAFITE}"/>')
    a.bruto(f'<rect x="{x+52}" y="{y+140}" width="190" height="12" rx="6" fill="#C9B8AE"/>')
    a.ret(x + 52, y + 180, 170, 56, r=28, cor=LARANJA, sombra=False)
    a.texto(x + 137, y + 217, "Quero", 28, 700, BRANCO, "middle")
    for i in range(3):
        a.bruto(f'<rect x="{x+28+i*134}" y="{y+286}" width="118" height="70" rx="14" fill="#EEF0F4"/>')
        a.bruto(f'<rect x="{x+44+i*134}" y="{y+306}" width="60" height="10" rx="5" fill="{LARANJA if i==1 else "#C9CBD1"}"/>')
    a.bruto(f'<rect x="{x+28}" y="{y+374}" width="{w-56}" height="40" rx="12" fill="#F5F3EF"/>')
    a.icone("raio", x + w - 6, y + 6, tam=50, fundo=GRAFITE_2, r=44)
    chip(a, 610, 486, "R$ 500 a R$ 1.500", LARANJA, BRANCO, tam=32)
capa("Quanto custa uma landing page em 2026", "Preços, prazos e o que entra", "TABELA DE PREÇOS 2026", lp, "n4-capa")

# tabela tipos
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Tabela 2026", "Preço por tipo de landing page")
ts = [("raio", "Simples", "R$ 500 a\nR$ 900", "15 a 20 dias úteis"),
      ("navegador", "Profissional", "R$ 900 a\nR$ 1.500", "15 a 30 dias úteis"),
      ("foguete", "Página de vendas", "Acima de\nR$ 1.500", "30+ dias úteis")]
cw, y0 = 330, yt + 64
for i, (ic, t, v, pz) in enumerate(ts):
    x = 72 + i * (cw + 33)
    escuro = i == 1
    a.ret(x, y0, cw, 420, r=28, cor=GRAFITE if escuro else BRANCO)
    a.icone(ic, x + 66, y0 + 70, tam=44, r=38)
    a.texto(x + 32, y0 + 160, t, 30, 700, "#C9CBD1" if escuro else CINZA, max_w=cw - 50)
    yv = a.texto(x + 32, y0 + 232, v, 48, 800, LARANJA, espaco=56)
    a.bruto(f'<rect x="{x+32}" y="{yv+36}" width="{cw-64}" height="2" fill="{"#4a4f5c" if escuro else LINHA}"/>')
    a.icone("relogio", x + 50, yv + 86, tam=24, r=18, fundo=LARANJA_CLARO, cor=LARANJA_ESCURO)
    a.texto(x + 80, yv + 96, pz, 28, 600, BRANCO if escuro else GRAFITE)
a.rodape("Agência Colors, 12/2026")
S(a, "n4-tabela-precos-landing-page")

# custo primeiro ano
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Exemplo", "Quanto custa no primeiro ano", "Página de R$ 1.200, hospedagem de R$ 50/mês e domínio")
y0 = yt + 56
a.ret(72, y0, 380, 380, r=28, cor=GRAFITE)
a.texto(108, y0 + 70, "1º ano", 30, 600, "#C9CBD1")
a.texto(108, y0 + 156, "R$ 1.840", 64, 800, LARANJA)
a.bruto(f'<rect x="108" y="{y0+196}" width="308" height="2" fill="#4a4f5c"/>')
a.texto(108, y0 + 250, "Do 2º ano em diante", 28, 500, "#C9CBD1")
a.texto(108, y0 + 310, "R$ 640/ano", 44, 800, BRANCO)
bx, bw = 500, 628
rows = [("Criação (uma vez)", 1200, "R$ 1.200", LARANJA), ("Hospedagem (12 meses)", 600, "R$ 600", GRAFITE), ("Domínio .com.br", 40, "R$ 40", GRAFITE)]
for i, (n, v, rot, cor) in enumerate(rows):
    y = y0 + 44 + i * 124
    a.texto(bx, y, n, 30, 600, GRAFITE)
    a.texto(bx + bw, y, rot, 34, 800, cor, "end")
    a.ret(bx, y + 22, bw, 40, r=20, cor=LINHA, sombra=False)
    a.ret(bx, y + 22, max(40, bw * v / 1200), 40, r=20, cor=cor, sombra=False)
a.texto(bx, y0 + 404, "Anúncios ficam à parte.", 28, 500, CINZA)
a.rodape("Domínio: Registro.br")
S(a, "n4-custo-primeiro-ano-landing-page")

# o que encarece
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Orçamento", "O que faz o preço subir")
itens = [("paleta", "Design exclusivo"), ("paginas", "Textos de venda"), ("caixa", "Mais seções"),
         ("plug", "Integrações e pixel"), ("seta", "Teste A/B"), ("relogio", "Prazo urgente")]
cw, ch, y0 = 336, 200, yt + 60
for i, (ic, t) in enumerate(itens):
    x = 72 + (i % 3) * (cw + 24); y = y0 + (i // 3) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.icone(ic, x + 64, y + 64, tam=44, r=36)
    a.texto(x + cw - 40, y + 76, "+", 48, 800, LARANJA, "middle")
    a.texto(x + 32, y + 150, t, 30, 700, GRAFITE, max_w=cw - 56, espaco=38)
a.rodape("Peça o escopo por escrito")
S(a, "n4-o-que-encarece-landing-page")

# anatomia
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Para converter", "O que a landing page precisa ter")
y0 = yt + 46
x, w = 72, 380
a.ret(x, y0, w, 450, r=26, cor=BRANCO)
blocos = [(70, LARANJA_CLARO), (70, "#EEF0F4"), (70, "#EEF0F4"), (70, "#EEF0F4"), (70, LARANJA_CLARO)]
for i, (hh, c) in enumerate(blocos):
    yy = y0 + 24 + i * 82
    a.bruto(f'<rect x="{x+24}" y="{yy}" width="{w-48}" height="{hh}" rx="14" fill="{c}"/>')
    num(a, x + w - 4, yy + 35, i + 1, r=22)
a.ret(x + 48, y0 + 44, 150, 30, r=15, cor=LARANJA, sombra=False)
a.ret(x + 48, y0 + 352, 150, 30, r=15, cor=LARANJA, sombra=False)
lst = [("Título claro", "O que oferece e para quem"), ("Provas reais", "Depoimentos e números"),
       ("Formulário curto", "Só os campos que usa"), ("Pixel configurado", "Para medir os anúncios"),
       ("Um botão de ação", "Repetido ao longo da página")]
for i, (t, d) in enumerate(lst):
    yy = y0 + 24 + i * 90
    num(a, 520, yy + 30, i + 1, r=22)
    a.texto(560, yy + 28, t, 30, 800, GRAFITE)
    a.texto(560, yy + 64, d, 28, 400, CINZA)
a.rodape("Rápida no celular, sempre")
S(a, "n4-o-que-precisa-landing-page")

# ================= U4: freelancer x agência =================
def vs(a):
    x0, y0 = 690, 120
    a.ret(x0, y0, 190, 300, r=28, cor=BRANCO)
    pessoa(a, x0 + 95, y0 + 140, 1.2, LARANJA)
    a.texto(x0 + 95, y0 + 260, "1 pessoa", 28, 700, GRAFITE, "middle")
    a.ret(x0 + 250, y0, 200, 300, r=28, cor=BRANCO)
    for k, (dx, dy, c) in enumerate([(-44, 0, "#C9CBD1"), (44, 0, "#C9CBD1"), (0, 30, LARANJA)]):
        pessoa(a, x0 + 350 + dx, y0 + 110 + dy, 0.85, c)
    a.texto(x0 + 350, y0 + 260, "Equipe", 28, 700, GRAFITE, "middle")
    a.circulo(x0 + 220, y0 + 150, 34, GRAFITE_2)
    a.texto(x0 + 220, y0 + 160, "ou", 28, 800, BRANCO, "middle")
    chip(a, 660, 456, "Custo, prazo e suporte", LARANJA, BRANCO, tam=30)
capa("Freelancer ou agência para o seu site?", "Diferenças e qual contratar", "COMPARATIVO 2026", vs, "u4-capa")

# comparativo
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Lado a lado", "Diferenças entre freelancer e agência")
y0 = yt + 40
a.texto(470, y0 + 40, "Freelancer", 30, 800, GRAFITE)
a.ret(800, y0, 328, 60, r=30, cor=LARANJA, sombra=False)
a.texto(964, y0 + 40, "Agência", 30, 800, BRANCO, "middle")
lin = [("Custo", "Em geral menor", "Maior, com equipe"), ("Prazo", "Agenda de 1 pessoa", "Cronograma e etapas"),
       ("Habilidades", "Uma ou duas áreas", "Várias áreas juntas"), ("Garantia", "Acordo individual", "Prevista em contrato"),
       ("Suporte", "Varia muito", "Canal fixo e planos")]
for i, (c, f, g) in enumerate(lin):
    y = y0 + 80 + i * 78
    a.ret(72, y, 1056, 66, r=20)
    a.texto(104, y + 44, c, 30, 800, GRAFITE)
    a.texto(470, y + 44, f, 28, 500, CINZA)
    a.bruto(f'<rect x="800" y="{y+8}" width="320" height="50" rx="14" fill="{LARANJA_CLARO}"/>')
    a.texto(820, y + 44, g, 28, 600, GRAFITE)
a.rodape("Agência Colors, 12/2026")
S(a, "u4-tabela-freelancer-agencia")

# quando cada um
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Quando escolher", "Cada opção tem seu lugar")
y0 = yt + 56
cols = [("Freelancer", BRANCO, GRAFITE, ["Projeto pequeno e definido", "Orçamento curto", "Textos e fotos prontos", "Pouco suporte depois"]),
        ("Agência", GRAFITE, BRANCO, ["Site que gera clientes", "Várias áreas juntas", "Contrato e nota fiscal", "Suporte contínuo"])]
for i, (t, fundo, cor, its) in enumerate(cols):
    x = 72 + i * 540
    a.ret(x, y0, 516, 420, r=28, cor=fundo)
    pessoa(a, x + 64, y0 + 74, 0.6, LARANJA)
    a.texto(x + 112, y0 + 84, t, 38, 800, cor)
    for j, it in enumerate(its):
        yy = y0 + 160 + j * 66
        ok(a, x + 52, yy - 10)
        a.texto(x + 88, yy, it, 30, 600, cor)
a.rodape("O contrato protege nos dois casos")
S(a, "u4-quando-contratar-freelancer-agencia")

# checklist contrato
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Checklist", "O que exigir no contrato do site")
itens = [("paginas", "Escopo detalhado"), ("calendario", "Cronograma e ajustes"), ("chave", "Domínio e acesso no seu nome"),
         ("check", "Garantia depois da entrega"), ("suporte", "Suporte e manutenção"), ("lupa", "SEO básico configurado")]
cw, ch, y0 = 336, 200, yt + 60
for i, (ic, t) in enumerate(itens):
    x = 72 + (i % 3) * (cw + 24); y = y0 + (i // 3) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.icone(ic, x + 64, y + 64, tam=44, r=36)
    ok(a, x + cw - 44, y + 52)
    a.texto(x + 32, y + 140, t, 30, 700, GRAFITE, max_w=cw - 56, espaco=38)
a.rodape("E nota fiscal por etapa")
S(a, "u4-checklist-contrato-site")

# 3 perguntas
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Na prática", "3 perguntas antes de escolher")
qs = [("Qual o papel do site?", "Cartão de visita ou principal fonte de clientes?"),
      ("Quanto você consegue fazer?", "Escrever textos e acompanhar cada etapa?"),
      ("E depois da entrega?", "Ajustes, anúncios e conteúdo nos próximos anos?")]
y0 = yt + 50
for i, (q, d) in enumerate(qs):
    y = y0 + i * 146
    a.ret(72, y, 1056, 128, r=26)
    num(a, 132, y + 64, i + 1, r=30)
    a.texto(190, y + 56, q, 34, 800, GRAFITE)
    a.texto(190, y + 98, d, 28, 400, CINZA)
a.rodape()
S(a, "u4-perguntas-escolher-freelancer-agencia")

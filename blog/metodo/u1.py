import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
OUT = os.path.join(os.path.dirname(__file__), "out", "u1"); os.makedirs(OUT, exist_ok=True)

# Destacada
W, H = 1200, 675
s = f'<rect x="0" y="0" width="14" height="{H}" fill="{LARANJA}"/>'
s += f'<rect x="{W-300}" y="-120" width="520" height="520" rx="260" fill="{LARANJA_CLARO}"/>'
s += txt(80, 120, "TABELA DE PREÇOS 2026", 22, 700, LARANJA)
s += txt(80, 200, "Quanto custa", 66, 800)
s += txt(80, 278, "um site em 2026", 66, 800)
cards = [("R$ 500+", "landing page", "ou site básico"), ("R$ 2.500+", "site institucional", "profissional"), ("R$ 5 mil+", "loja virtual", "com pagamento e frete")]
x = 80
for v, p, d in cards:
    s += f'<rect x="{x}" y="350" width="330" height="190" rx="18" fill="{BRANCO}" stroke="{LINHA}" stroke-width="2"/>'
    s += f'<rect x="{x}" y="350" width="330" height="8" rx="4" fill="{LARANJA}"/>'
    s += txt(x + 28, 432, v, 40, 800, LARANJA)
    s += txt(x + 28, 470, p, 22, 600, GRAFITE)
    s += txt(x + 28, 508, d, 22, 400, CINZA)
    x += 356
s += rodape(W, H, "Valores de dezembro de 2026")
print(salvar(base(W, H, s), f"{OUT}/quanto-custa-um-site-2026-destacada.webp", W, H))

W, H = 1200, 800
# Tabela por tipo
s = cabecalho("Quanto custa um site por tipo", "Faixas de referência da Agência Colors em dezembro de 2026", etiqueta="Tabela 2026")
linhas = [["Tipo de site", "Investimento", "Prazo médio"],
          ["Landing page (one page)", "R$ 500 a R$ 1.500", "15 a 30 dias úteis"],
          ["Site básico (até 5 páginas)", "R$ 500 a R$ 2.500", "15 a 30 dias úteis"],
          ["Site institucional", "R$ 2.500 a R$ 7.000", "15 a 30 dias úteis"],
          ["Loja virtual", "R$ 5 mil a R$ 20 mil+", "45 a 90 dias"],
          ["Portal ou sob medida", "R$ 15 mil a R$ 50 mil+", "conforme escopo"]]
t, yy = tabela(64, 230, [420, 360, 292], linhas, alt_linha=70, destaque_col=1)
s += t
s += txt(64, yy + 44, "Valores de criação, pagos uma vez. Domínio e hospedagem são à parte.", 20, 400, CINZA)
s += rodape(W, H)
print(salvar(base(W, H, s), f"{OUT}/tabela-quanto-custa-um-site-por-tipo-2026.webp", W, H))

# Exemplo primeiro ano
s = cabecalho("Exemplo: primeiro ano de um site institucional", "Criação, domínio e hospedagem somados em 12 meses", etiqueta="Simulação")
itens = [("Criação do site (paga uma vez)", 4000.0, "R$ 4.000"), ("Hospedagem (R$ 80 por mês)", 960.0, "R$ 960"),
         ("Domínio .com.br (por ano)", 40.0, "R$ 40")]
y = 250; maxv = 4000.0
for nome, v, rot in itens:
    s += txt(64, y + 10, nome, 26, 600)
    larg = max(14, 760 * v / maxv)
    s += f'<rect x="64" y="{y+30}" width="900" height="44" rx="10" fill="{BRANCO}" stroke="{LINHA}" stroke-width="2"/>'
    s += f'<rect x="64" y="{y+30}" width="{larg}" height="44" rx="10" fill="{LARANJA if v == maxv else GRAFITE}"/>'
    s += txt(990, y + 63, rot, 30, 800, LARANJA if v == maxv else GRAFITE)
    y += 120
s += f'<rect x="64" y="{y+6}" width="1072" height="110" rx="14" fill="{GRAFITE}"/>'
s += txt(96, y + 52, "Total do primeiro ano: cerca de R$ 5.000", 32, 800, BRANCO)
s += txt(96, y + 92, "Do segundo ano em diante, ficam só domínio e hospedagem: cerca de R$ 1.000.", 23, 400, "#E7E8EC")
s += rodape(W, H, "Exemplo ilustrativo, sem manutenção mensal")
print(salvar(base(W, H, s), f"{OUT}/exemplo-custo-primeiro-ano-site-institucional.webp", W, H))

# Fatores que mudam o preço
s = cabecalho("O que faz o preço de um site subir", "Seis pontos que mais pesam no orçamento", etiqueta="Fatores")
pontos = [("Número de páginas", "cada página tem layout e texto"), ("Design exclusivo", "tema ajustado custa menos"),
          ("Textos e fotos", "produção de conteúdo à parte"), ("Integrações", "CRM, agendamento, ERP"),
          ("SEO e velocidade", "estrutura para o Google"), ("Prazo apertado", "urgência aumenta a equipe")]
y = 250
for i, (tit, sub) in enumerate(pontos):
    col = i % 2; row = i // 2
    x = 64 + col * 548; yy = y + row * 140
    s += f'<rect x="{x}" y="{yy}" width="524" height="116" rx="16" fill="{BRANCO}" stroke="{LINHA}" stroke-width="2"/>'
    s += numero(x + 50, yy + 58, str(i + 1))
    s += txt(x + 94, yy + 52, tit, 26, 700)
    s += txt(x + 94, yy + 86, sub, 21, 400, CINZA)
s += rodape(W, H)
print(salvar(base(W, H, s), f"{OUT}/fatores-que-mudam-preco-de-um-site.webp", W, H))

# Custos mensais
s = cabecalho("Quanto custa manter um site", "Custos que continuam depois que o site vai ao ar", etiqueta="Custos recorrentes")
linhas = [["Item", "Quanto custa", "Obrigatório?"],
          ["Domínio .com.br", "R$ 40 por ano", "Sim"],
          ["Hospedagem", "R$ 30 a R$ 150 por mês", "Sim"],
          ["Manutenção e suporte", "R$ 300 a R$ 1.000 por mês", "Opcional"],
          ["Conteúdo e marketing", "conforme a estratégia", "Opcional"]]
t, yy = tabela(64, 230, [400, 432, 240], linhas, alt_linha=74, destaque_col=1)
s += t
s += f'<rect x="64" y="{yy+30}" width="1072" height="92" rx="14" fill="{LARANJA_CLARO}"/>'
s += txt(92, yy + 68, "Dica: peça no orçamento quem paga domínio e hospedagem", 23, 700, GRAFITE)
s += txt(92, yy + 102, "e em nome de quem eles ficam registrados.", 23, 400, GRAFITE)
s += rodape(W, H, "Domínio: Registro.br, 03/12/2026")
print(salvar(base(W, H, s), f"{OUT}/custos-mensais-manter-site-2026.webp", W, H))

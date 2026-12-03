import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

OUT = os.path.join(os.path.dirname(__file__), "out", "n1")
os.makedirs(OUT, exist_ok=True)

# 1. Destacada 1200x675
W, H = 1200, 675
s = f'<rect x="0" y="0" width="14" height="{H}" fill="{LARANJA}"/>'
s += f'<rect x="{W-300}" y="-120" width="520" height="520" rx="260" fill="{LARANJA_CLARO}"/>'
s += txt(80, 120, "GUIA DE PREÇOS 2026", 22, 700, LARANJA)
s += txt(80, 200, "Quanto custa uma", 66, 800)
s += txt(80, 278, "loja virtual em 2026", 66, 800)
cards = [("R$ 40", "por ano", "domínio .com.br"), ("R$ 0 a R$ 239", "por mês", "plataforma pronta"),
         ("R$ 5 mil+", "uma vez", "criação profissional")]
x = 80
for v, p, d in cards:
    s += f'<rect x="{x}" y="350" width="330" height="190" rx="18" fill="{BRANCO}" stroke="{LINHA}" stroke-width="2"/>'
    s += f'<rect x="{x}" y="350" width="330" height="8" rx="4" fill="{LARANJA}"/>'
    s += txt(x + 28, 432, v, 40, 800, LARANJA)
    s += txt(x + 28, 470, p, 22, 600, GRAFITE)
    s += txt(x + 28, 508, d, 22, 400, CINZA)
    x += 356
s += rodape(W, H, "Valores de dezembro de 2026")
print("destacada", salvar(base(W, H, s), f"{OUT}/quanto-custa-uma-loja-virtual-2026-destacada.webp", W, H))

# 2. Resumo de custos 1200x800
W, H = 1200, 800
s = cabecalho("Custos de uma loja virtual em 2026", "Do domínio à taxa por venda: o que entra na conta", etiqueta="Em resumo")
linhas = [["Item", "Quanto custa", "Como você paga"],
          ["Domínio .com.br", "R$ 40", "por ano"],
          ["Plataforma (planos iniciais)", "R$ 0 a R$ 239", "por mês"],
          ["Criação profissional", "R$ 5 mil a R$ 20 mil+", "uma vez"],
          ["Taxa por venda", "cerca de 3% a 5%", "em cada pedido"],
          ["Hospedagem (WooCommerce)", "R$ 50 a R$ 150", "por mês"],
          ["Manutenção (opcional)", "R$ 300 a R$ 1.000", "por mês"]]
t, yy = tabela(64, 230, [440, 390, 242], linhas, alt_linha=64, destaque_col=1)
s += t
s += txt(64, yy + 40, "Fontes: Registro.br, Nuvemshop, Tray e Shopify (03/12/2026) e faixas da Agência Colors.", 18, 400, CINZA)
s += rodape(W, H)
print("resumo", salvar(base(W, H, s), f"{OUT}/tabela-custos-loja-virtual-2026.webp", W, H))

# 3. Plataformas 1200x800
s = cabecalho("Planos das plataformas de loja virtual", "Preço por mês no plano anual, consultado em 03/12/2026", etiqueta="Comparação")
linhas = [["Plataforma", "Grátis ou entrada", "Intermediário", "Topo"],
          ["Nuvemshop", "Grátis (Começo)", "R$ 161 (Impulso)", "R$ 424 (Escala)"],
          ["Tray", "R$ 59 (Lançamento)", "R$ 159 (Crescimento)", "R$ 449 (Avançado)"],
          ["Shopify", "R$ 89 (Basic)", "R$ 239 (Grow)", "R$ 1.790 (Advanced)"],
          ["WooCommerce", "Grátis + hospedagem", "Apps à parte", "Sob medida"]]
t, yy = tabela(64, 230, [220, 285, 300, 267], linhas, alt_linha=78, fonte=23)
s += t
s += f'<rect x="64" y="{yy+30}" width="1072" height="92" rx="14" fill="{LARANJA_CLARO}"/>'
s += txt(92, yy + 68, "Atenção: a mensalidade é só uma parte. Some a taxa por venda", 23, 700, GRAFITE)
s += txt(92, yy + 102, "do meio de pagamento, que cresce junto com o faturamento.", 23, 400, GRAFITE)
s += rodape(W, H)
print("plataformas", salvar(base(W, H, s), f"{OUT}/comparacao-planos-plataformas-loja-virtual.webp", W, H))

# 4. Exemplo de custo mensal 1200x800
s = cabecalho("Exemplo: loja que vende R$ 10 mil por mês", "Nuvemshop Essencial, plano anual, com Nuvem Pago", etiqueta="Simulação")
itens = [("Taxa de processamento (4,19%)", 419.0, "R$ 419"), ("Mensalidade do plano", 67.0, "R$ 67"),
         ("Domínio (R$ 40 por ano)", 3.33, "R$ 3")]
y = 250
maxv = 419.0
for nome, v, rot in itens:
    s += txt(64, y + 10, nome, 26, 600)
    larg = max(14, 760 * v / maxv)
    s += f'<rect x="64" y="{y+30}" width="900" height="44" rx="10" fill="{BRANCO}" stroke="{LINHA}" stroke-width="2"/>'
    s += f'<rect x="64" y="{y+30}" width="{larg}" height="44" rx="10" fill="{LARANJA if v == maxv else GRAFITE}"/>'
    s += txt(990, y + 63, rot, 30, 800, LARANJA if v == maxv else GRAFITE)
    y += 120
s += f'<rect x="64" y="{y+6}" width="1072" height="110" rx="14" fill="{GRAFITE}"/>'
s += txt(96, y + 52, "Total aproximado: R$ 489 por mês", 32, 800, BRANCO)
s += txt(96, y + 92, "A taxa por venda pesa cerca de 6 vezes mais que a mensalidade.", 23, 400, "#E7E8EC")
s += rodape(W, H, "Taxa mínima do plano. Parcelamento aumenta o custo.")
print("exemplo", salvar(base(W, H, s), f"{OUT}/exemplo-custo-mensal-loja-virtual.webp", W, H))

# 5. Checklist do orçamento 1200x800
s = cabecalho("O que pedir no orçamento da loja", "Seis pontos que evitam surpresa depois do contrato", etiqueta="Checklist")
pontos = ["Qual plataforma e quem paga a mensalidade",
          "Quantos produtos entram e quem faz o cadastro",
          "Pagamento, Pix e frete já configurados",
          "Tema pronto ou layout personalizado",
          "Prazo, etapas e o que precisa vir de você",
          "Treinamento e suporte depois do lançamento"]
y = 250
for i, p in enumerate(pontos):
    col = i % 2
    row = i // 2
    x = 64 + col * 548
    yy = y + row * 140
    s += f'<rect x="{x}" y="{yy}" width="524" height="116" rx="16" fill="{BRANCO}" stroke="{LINHA}" stroke-width="2"/>'
    s += check(x + 46, yy + 58)
    palavras = p.split()
    l1, l2 = "", ""
    for w_ in palavras:
        if len(l1 + " " + w_) <= 26 and not l2:
            l1 = (l1 + " " + w_).strip()
        else:
            l2 = (l2 + " " + w_).strip()
    if l2:
        s += txt(x + 86, yy + 52, l1, 24, 600)
        s += txt(x + 86, yy + 84, l2, 24, 600)
    else:
        s += txt(x + 86, yy + 66, l1, 24, 600)
s += rodape(W, H)
print("checklist", salvar(base(W, H, s), f"{OUT}/checklist-orcamento-loja-virtual.webp", W, H))

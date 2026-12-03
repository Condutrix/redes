from base import *

# ================= U3: aparecer no Google =================
def busca(a):
    x, y, w, h = 690, 112, 440, 420
    janela(a, x, y, w, h)
    a.ret(x + 28, y + 76, w - 56, 54, r=27, cor="#F5F3EF", sombra=False)
    a.icone("lupa", x + 62, y + 103, tam=26, cor=CINZA, fundo="#F5F3EF", r=20)
    a.texto(x + 92, y + 113, "empresa perto de mim", 28, 500, GRAFITE)
    # mapa
    a.bruto(f'<rect x="{x+28}" y="{y+150}" width="{w-56}" height="120" rx="16" fill="#EAF2EC"/>'
            f'<path d="M{x+28} {y+230} C {x+140} {y+190}, {x+260} {y+260}, {x+w-28} {y+200}" stroke="#FFFFFF" stroke-width="10" fill="none"/>')
    px, py = x + 230, y + 196
    a.bruto(f'<path d="M{px} {py+38} C {px-30} {py+4}, {px-30} {py-30}, {px} {py-30} C {px+30} {py-30}, {px+30} {py+4}, {px} {py+38} z" fill="{LARANJA}"/>')
    a.circulo(px, py - 6, 10, BRANCO)
    for i in range(3):
        yy = y + 296 + i * 40
        a.bruto(f'<rect x="{x+28}" y="{yy}" width="{[300,240,270][i]}" height="12" rx="6" fill="{LARANJA if i==0 else "#E3E0DA"}"/>')
        a.bruto(f'<rect x="{x+28}" y="{yy+18}" width="{[360,330,350][i]}" height="10" rx="5" fill="#EEF0F4"/>')
    chip(a, 640, 470, "1ª página", LARANJA, BRANCO, tam=30)
    a.icone("lupa", x + w - 6, y + 6, tam=50, fundo=GRAFITE_2, r=44)
capa("Como aparecer no Google em 2026", "Site, Perfil da Empresa, IA e anúncios", "GUIA PASSO A PASSO", busca, "u3-capa")

# etapas
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Como funciona", "As 3 etapas da pesquisa do Google")
et = [("lupa", "Rastrear", "Robôs do Google percorrem a internet e acham as páginas."),
      ("servidor", "Indexar", "O que foi lido entra no índice, um grande banco de dados."),
      ("navegador", "Exibir", "A cada pesquisa, o Google escolhe as melhores respostas.")]
cw, y0 = 320, yt + 70
for i, (ic, t, d) in enumerate(et):
    x = 72 + i * (cw + 52)
    a.ret(x, y0, cw, 410, r=28)
    num(a, x + cw - 48, y0 + 48, i + 1, r=24, fundo=GRAFITE)
    a.icone(ic, x + 70, y0 + 78, tam=48, r=40)
    a.texto(x + 32, y0 + 182, t, 40, 800, GRAFITE)
    a.texto(x + 32, y0 + 236, d, 28, 400, CINZA, max_w=cw - 60, espaco=38)
    if i < 2:
        a.icone("seta", x + cw + 26, y0 + 190, tam=30, cor=LARANJA, fundo=OFF, r=22)
a.rodape("Sem as 2 primeiras, não há a 3ª")
S(a, "u3-etapas-pesquisa-google")

# passos search console
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Passo a passo", "Como colocar o site no Google")
ps = ["Verificar o domínio no Search Console", "Enviar o sitemap do site", "Pedir a indexação das páginas principais",
      "Criar uma página para cada serviço", "Acompanhar os cliques todo mês"]
y0 = yt + 46
for i, t in enumerate(ps):
    y = y0 + i * 92
    a.ret(72, y, 716, 76, r=22)
    num(a, 116, y + 38, i + 1)
    a.texto(160, y + 48, t, 30, 600, GRAFITE)
a.ret(820, y0, 308, 444, r=28, cor=GRAFITE)
a.texto(852, y0 + 64, "Teste rápido", 30, 700, LARANJA)
a.texto(852, y0 + 120, "Pesquise no Google", 28, 400, "#C9CBD1")
a.ret(852, y0 + 146, 244, 64, r=16, cor=GRAFITE_2, sombra=False)
a.texto(872, y0 + 188, "site:seudominio", 28, 700, BRANCO)
a.texto(852, y0 + 270, "Apareceram\npáginas? O site\njá está no Google.", 28, 500, BRANCO, espaco=40)
a.rodape("Gratuito, leva poucos minutos")
S(a, "u3-passos-search-console")

# perfil da empresa
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Busca local", "Perfil da Empresa completo no mapa")
y0 = yt + 56
a.ret(72, y0, 440, 420, r=28)
a.bruto(f'<rect x="72" y="{y0}" width="440" height="150" rx="28" fill="#EAF2EC"/><rect x="72" y="{y0+120}" width="440" height="30" fill="#EAF2EC"/>')
px, py = 292, y0 + 70
a.bruto(f'<path d="M{px} {py+40} C {px-32} {py+4}, {px-32} {py-32}, {px} {py-32} C {px+32} {py-32}, {px+32} {py+4}, {px} {py+40} z" fill="{LARANJA}"/>')
a.circulo(px, py - 4, 11, BRANCO)
a.texto(104, y0 + 210, "Sua Empresa", 36, 800, GRAFITE)
a.texto(104, y0 + 256, "★★★★★  4,9", 30, 700, "#F4A30B")
a.texto(104, y0 + 300, "Aberto agora  ·  Fecha 18h", 28, 500, VERDE)
for i, ic in enumerate(["navegador", "suporte", "seta"]):
    a.icone(ic, 128 + i * 120, y0 + 362, tam=30, r=30, fundo=LARANJA_CLARO, cor=LARANJA_ESCURO)
itens = ["Nome igual ao da fachada", "Categoria principal certa", "Horário atualizado",
         "Fotos reais e recentes", "Avaliações respondidas", "Link do site e do WhatsApp"]
for i, t in enumerate(itens):
    y = y0 + 10 + i * 70
    ok(a, 584, y + 30)
    a.texto(618, y + 40, t, 30, 600, GRAFITE)
a.rodape("Gratuito no Google")
S(a, "u3-perfil-da-empresa-google")

# canais
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Comparação", "3 caminhos para aparecer no Google")
cs = [("lupa", "SEO orgânico", "3 a 12 meses", "Trabalho contínuo", "Orgânico e na IA"),
      ("globo", "Perfil da Empresa", "Dias a semanas", "Gratuito", "Mapa e busca local"),
      ("megafone", "Google Ads", "No mesmo dia", "Pago por clique", "Topo da página")]
cw, y0 = 330, yt + 64
for i, (ic, t, pz, cu, onde) in enumerate(cs):
    x = 72 + i * (cw + 33)
    a.ret(x, y0, cw, 420, r=28, cor=GRAFITE if i == 2 else BRANCO)
    claro = i != 2
    a.icone(ic, x + 66, y0 + 70, tam=44, r=38)
    a.texto(x + 32, y0 + 160, t, 34, 800, GRAFITE if claro else BRANCO)
    for j, (lab, val) in enumerate([("PRAZO", pz), ("CUSTO", cu), ("ONDE", onde)]):
        yy = y0 + 214 + j * 70
        a.texto(x + 32, yy, lab, 28, 700, LARANJA_ESCURO if claro else LARANJA)
        a.texto(x + 32, yy + 34, val, 28, 500, GRAFITE if claro else BRANCO, max_w=cw - 50)
a.rodape("Funcionam melhor juntos")
S(a, "u3-seo-perfil-google-ads")

# ================= N3: ChatGPT =================
def chat(a):
    x, y, w, h = 680, 104, 450, 440
    janela(a, x, y, w, h)
    a.ret(x + 96, y + 80, w - 124, 72, r=22, cor=GRAFITE_2, sombra=False)
    a.texto(x + 122, y + 126, "Qual agência indica?", 28, 600, BRANCO)
    a.ret(x + 28, y + 176, w - 100, 210, r=22, cor="#F5F3EF", sombra=False)
    for i, ww in enumerate([280, 240, 300, 200]):
        a.bruto(f'<rect x="{x+52}" y="{y+204+i*30}" width="{ww}" height="12" rx="6" fill="#D9D5CE"/>')
    a.ret(x + 52, y + 326, 230, 42, r=21, cor=LARANJA, sombra=False)
    a.texto(x + 167, y + 355, "seusite.com.br", 28, 700, BRANCO, "middle")
    a.icone("raio", x + w - 6, y + 6, tam=50, fundo=GRAFITE_2, r=44)
    chip(a, 600, 516, "Citada como fonte", LARANJA, BRANCO, tam=30)
capa("Como aparecer no ChatGPT", "Site, conteúdo e reputação da marca", "GUIA GEO 2026", chat, "n3-capa")

# numero
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Por que importa", "Muita gente já pergunta à IA")
y0 = yt + 60
a.ret(72, y0, 520, 400, r=28, cor=GRAFITE)
a.texto(108, y0 + 76, "Usuários do ChatGPT", 30, 600, "#C9CBD1")
a.texto(108, y0 + 186, "900 mi", 104, 800, LARANJA)
a.texto(108, y0 + 240, "por semana", 32, 600, BRANCO)
a.texto(108, y0 + 340, "OpenAI, fevereiro de 2026,\nsegundo o TechCrunch", 28, 400, "#C9CBD1", espaco=36)
qs = ["qual agência faz site para dentista", "melhor contador para MEI em Campinas", "quanto custa uma landing page"]
a.texto(632, y0 + 30, "Perguntas de compra:", 30, 700, GRAFITE)
for i, q in enumerate(qs):
    y = y0 + 62 + i * 114
    a.ret(632, y, 496, 100, r=22)
    a.icone("raio", 680, y + 50, tam=26, r=24)
    a.texto(720, y + 42, q, 28, 600, GRAFITE, max_w=380, espaco=34)
a.rodape("Quem é citado ganha a indicação")
S(a, "n3-usuarios-chatgpt-perguntas")

# fatores
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Como escolhe", "Por que o ChatGPT cita um site")
fs = [("chave", "Acesso", "O robô da OpenAI precisa conseguir ler o site."),
      ("lupa", "Relevância", "A página responde a pergunta logo no começo."),
      ("check", "Confiança", "Dados com fonte, autoria clara e menções em outros sites.")]
cw, y0 = 330, yt + 64
for i, (ic, t, d) in enumerate(fs):
    x = 72 + i * (cw + 33)
    a.ret(x, y0, cw, 390, r=28)
    num(a, x + cw - 48, y0 + 48, i + 1, r=24, fundo=GRAFITE)
    a.icone(ic, x + 70, y0 + 78, tam=48, r=40)
    a.texto(x + 32, y0 + 186, t, 40, 800, GRAFITE)
    a.texto(x + 32, y0 + 240, d, 28, 400, CINZA, max_w=cw - 56, espaco=38)
a.rodape("Sem cadastro pago nem atalho")
S(a, "n3-fatores-citacao-chatgpt")

# robots
a = Arte(); a.fundo_claro()
yt = a.cabecalho("robots.txt", "Liberar a busca, decidir sobre o treino")
y0 = yt + 56
a.ret(72, y0, 520, 410, r=28, cor=GRAFITE)
linhas = [("User-agent: OAI-SearchBot", BRANCO), ("Allow: /", "#7EE0B0"), ("", None),
          ("User-agent: GPTBot", BRANCO), ("Disallow: /", "#FF9B9B")]
for i, (t, c) in enumerate(linhas):
    if t:
        a.texto(108, y0 + 80 + i * 58, t, 30, 600, c)
a.texto(108, y0 + 372, "Exemplo: buscas sim, treino não", 28, 400, "#C9CBD1")
bots = [("OAI-SearchBot", "Mostra o site nas buscas", True), ("GPTBot", "Coleta textos para treino", False),
        ("ChatGPT-User", "Abre a página pedida", True)]
for i, (b, d, lib) in enumerate(bots):
    y = y0 + i * 140
    a.ret(624, y, 504, 124, r=24)
    (ok if lib else nao)(a, 672, y + 62, r=22)
    a.texto(712, y + 52, b, 30, 800, GRAFITE)
    a.texto(712, y + 94, d, 28, 400, CINZA)
a.rodape("Ajuste leva cerca de 24 horas")
S(a, "n3-robots-txt-oai-searchbot")

# medir
a = Arte(); a.fundo_claro()
yt = a.cabecalho("Como medir", "4 jeitos de saber se você já aparece")
ms = [("raio", "Teste as perguntas", "As mesmas, todo mês"), ("navegador", "Visitas da IA", "Origem chatgpt.com no Analytics"),
      ("lupa", "Buscas pela marca", "Crescendo no Search Console"), ("suporte", "Pergunte ao cliente", "\"Como nos encontrou?\"")]
cw, ch, y0 = 516, 196, yt + 52
for i, (ic, t, d) in enumerate(ms):
    x = 72 + (i % 2) * (cw + 24); y = y0 + (i // 2) * (ch + 24)
    a.ret(x, y, cw, ch, r=26)
    a.icone(ic, x + 68, y + 70, tam=44, r=38)
    a.texto(x + 130, y + 80, t, 32, 800, GRAFITE)
    a.texto(x + 32, y + 156, d, 28, 500, CINZA, max_w=cw - 60)
a.rodape("Vale a tendência, não um teste")
S(a, "n3-medir-citacoes-chatgpt")

import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = "/home/user/redes/metodo/colors"
S = 2; W = H = 1080*S
LAR, GRA, BRA, AMB = (255,90,31), (38,42,51), (255,255,255), (255,194,51)
def F(n, s): 
    f = ImageFont.truetype(f"{B}/fontes/{n}", s*S)
    return f
def Fi(s, w):
    f = ImageFont.truetype(f"{B}/fontes/Inter-Variable.ttf", s*S)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def p(v): return int(v*S)

bg = Image.open(f"{B}/fundos/fundo-grafite.jpg").convert("RGB")
bg = bg.crop((0, 420, 1080, 1500)).resize((W, H), Image.LANCZOS)
img = bg.convert("RGBA")

# brilho laranja atrás do notebook
gl = Image.new("RGBA", (W, H), (0,0,0,0)); g = ImageDraw.Draw(gl)
g.ellipse((p(140), p(470), p(940), p(1060)), fill=(255,90,31,120))
gl = gl.filter(ImageFilter.GaussianBlur(p(120)))
img = Image.alpha_composite(img, gl)
d = ImageDraw.Draw(img)

# logo
logo = Image.open(f"{B}/logos/logo-principal-cor.png").convert("RGBA")
lw = p(190); logo = logo.resize((lw, int(logo.height*lw/logo.width)), Image.LANCZOS)
img.alpha_composite(logo, (p(72), p(64)))

# título
ft = F("Kanit-ExtraBold.ttf", 78)
d.text((p(72), p(250)), "Sistema web", font=ft, fill=BRA, anchor="ls")
# "sob medida" em degradê
t2 = "sob medida"
bb = d.textbbox((0,0), t2, font=ft, anchor="ls")
mask = Image.new("L", (bb[2]-bb[0]+p(10), bb[3]-bb[1]+p(10)), 0)
ImageDraw.Draw(mask).text((-bb[0], -bb[1]), t2, font=ft, fill=255, anchor="ls")
grad = Image.new("RGBA", mask.size)
gd = ImageDraw.Draw(grad)
for x in range(mask.size[0]):
    t = x/max(1,mask.size[0]-1)
    c = tuple(int(LAR[i]+(AMB[i]-LAR[i])*t) for i in range(3))
    gd.line([(x,0),(x,mask.size[1])], fill=c+(255,))
grad.putalpha(mask)
img.alpha_composite(grad, (p(72)+bb[0], p(330)+bb[1]))
d = ImageDraw.Draw(img)
d.text((p(74), p(384)), "Portal do cliente, painel e gestão para o seu negócio", font=Fi(27, 500), fill=(201,205,214), anchor="ls")

# notebook: tela
sx0, sy0, sx1, sy1 = 150, 440, 930, 905
sh = Image.new("RGBA", (W, H), (0,0,0,0))
ImageDraw.Draw(sh).rounded_rectangle((p(sx0+10), p(sy0+30), p(sx1+10), p(sy1+60)), p(30), fill=(0,0,0,150))
sh = sh.filter(ImageFilter.GaussianBlur(p(26)))
img = Image.alpha_composite(img, sh); d = ImageDraw.Draw(img)
d.rounded_rectangle((p(sx0), p(sy0), p(sx1), p(sy1)), p(26), fill=(22,24,30))
d.rounded_rectangle((p(sx0), p(sy0), p(sx1), p(sy1)), p(26), outline=(90,96,110), width=p(2))
d.ellipse((p(537), p(450), p(543), p(456)), fill=(60,64,74))
X0, Y0, X1, Y1 = sx0+18, sy0+22, sx1-18, sy1-18
d.rounded_rectangle((p(X0), p(Y0), p(X1), p(Y1)), p(8), fill=(244,245,248))
# barra lateral
d.rounded_rectangle((p(X0), p(Y0), p(X0+150), p(Y1)), p(8), fill=GRA)
d.rectangle((p(X0+140), p(Y0), p(X0+150), p(Y1)), fill=GRA)
ic = Image.open(f"{B}/logos/icone-ac-cor.png").convert("RGBA").resize((p(34), p(34)), Image.LANCZOS)
img.alpha_composite(ic, (p(X0+18), p(Y0+18))); d = ImageDraw.Draw(img)
d.text((p(X0+60), p(Y0+42)), "Colors", font=Fi(16, 700), fill=BRA, anchor="ls")
itens = ["Painel", "Clientes", "Pedidos", "Agenda", "Relatórios", "Ajustes"]
for i, t in enumerate(itens):
    y = Y0+92+i*44
    if i == 0:
        d.rounded_rectangle((p(X0+10), p(y-24), p(X0+140), p(y+12)), p(8), fill=LAR)
    d.rounded_rectangle((p(X0+22), p(y-14), p(X0+34), p(y-2)), p(3), fill=BRA if i==0 else (120,126,140))
    d.text((p(X0+44), p(y)), t, font=Fi(14, 600), fill=BRA if i==0 else (190,195,205), anchor="ls")
# topo do conteúdo
cx0 = X0+168
d.text((p(cx0), p(Y0+40)), "Painel da empresa", font=Fi(20, 700), fill=GRA, anchor="ls")
d.text((p(cx0), p(Y0+62)), "Visão geral de hoje", font=Fi(12, 500), fill=(138,143,156), anchor="ls")
d.rounded_rectangle((p(X1-150), p(Y0+22), p(X1-18), p(Y0+56)), p(17), fill=LAR)
d.text((p(X1-84), p(Y0+45)), "+ Novo pedido", font=Fi(12, 700), fill=BRA, anchor="ms")
# cartões
cards = [("Pedidos no mês", "1.248", "+18%"), ("Clientes ativos", "326", "+9%"), ("Tarefas em dia", "94%", "+6%")]
cw = (X1-18-cx0-2*14)/3
for i,(a,b,c) in enumerate(cards):
    x = cx0 + i*(cw+14); y = Y0+80
    d.rounded_rectangle((p(x), p(y), p(x+cw), p(y+92)), p(12), fill=BRA, outline=(228,230,236), width=p(1))
    d.text((p(x+16), p(y+28)), a, font=Fi(12, 600), fill=(110,116,128), anchor="ls")
    d.text((p(x+16), p(y+66)), b, font=F("Kanit-ExtraBold.ttf", 30), fill=GRA, anchor="ls")
    d.rounded_rectangle((p(x+cw-66), p(y+46), p(x+cw-14), p(y+70)), p(12), fill=(255,236,226))
    d.text((p(x+cw-40), p(y+63)), c, font=Fi(12, 700), fill=(200,60,10), anchor="ms")
# gráfico de linha
gx0, gy0, gx1, gy1 = cx0, Y0+188, cx0+400, Y1-16
d.rounded_rectangle((p(gx0), p(gy0), p(gx1), p(gy1)), p(12), fill=BRA, outline=(228,230,236), width=p(1))
d.text((p(gx0+16), p(gy0+28)), "Atendimentos por semana", font=Fi(13, 700), fill=GRA, anchor="ls")
vals = [32, 41, 38, 52, 49, 63, 70, 66, 81, 88]
px0, py0, px1, py1 = gx0+20, gy0+50, gx1-20, gy1-20
for k in range(4):
    yy = py0 + k*(py1-py0)/3
    d.line((p(px0), p(yy), p(px1), p(yy)), fill=(236,238,242), width=p(1))
pts = [(px0 + i*(px1-px0)/(len(vals)-1), py1 - (v-25)/(95-25)*(py1-py0)) for i,v in enumerate(vals)]
area = [(p(x),p(y)) for x,y in pts] + [(p(px1),p(py1)),(p(px0),p(py1))]
ov = Image.new("RGBA", (W,H), (0,0,0,0)); ImageDraw.Draw(ov).polygon(area, fill=(255,90,31,40))
img = Image.alpha_composite(img, ov); d = ImageDraw.Draw(img)
d.line([(p(x),p(y)) for x,y in pts], fill=LAR, width=p(4), joint="curve")
for x,y in pts[-1:]:
    d.ellipse((p(x-7),p(y-7),p(x+7),p(y+7)), fill=BRA, outline=LAR, width=p(3))
# lista de tarefas / barras
lx0, ly0, lx1, ly1 = gx1+14, gy0, X1-18, gy1
d.rounded_rectangle((p(lx0), p(ly0), p(lx1), p(ly1)), p(12), fill=BRA, outline=(228,230,236), width=p(1))
d.text((p(lx0+16), p(ly0+28)), "Projetos", font=Fi(13, 700), fill=GRA, anchor="ls")
proj = [("Portal do cliente", 0.86), ("App de vendas", 0.64), ("Integração ERP", 0.48), ("Relatórios", 0.92)]
for i,(n,v) in enumerate(proj):
    y = ly0+62+i*46
    d.text((p(lx0+16), p(y)), n, font=Fi(12, 600), fill=(80,86,98), anchor="ls")
    d.rounded_rectangle((p(lx0+16), p(y+10), p(lx1-16), p(y+18)), p(4), fill=(236,238,242))
    d.rounded_rectangle((p(lx0+16), p(y+10), p(lx0+16+(lx1-lx0-32)*v), p(y+18)), p(4), fill=LAR if i%2==0 else AMB)
# base do notebook
d.polygon([(p(90), p(905)), (p(990), p(905)), (p(1030), p(940)), (p(50), p(940))], fill=(176,181,192))
d.rounded_rectangle((p(50), p(936), p(1030), p(956)), p(10), fill=(140,145,156))
d.rounded_rectangle((p(470), p(905), p(610), p(918)), p(6), fill=(150,155,166))
d.line((p(90), p(906), p(990), p(906)), fill=(214,218,226), width=p(2))

# rodapé
d.text((p(540), p(1030)), "agenciacolors.digital", font=Fi(24, 600), fill=(201,205,214), anchor="ms")

out = img.convert("RGB").resize((1080,1080), Image.LANCZOS)
out.save(sys.argv[1], quality=95)

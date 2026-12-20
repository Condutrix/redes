import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = "/home/user/redes/metodo/colors"
S = 2; W = H = 1080*S
LAR, GRA, BRA, AMB = (255,90,31), (38,42,51), (255,255,255), (255,194,51)
CIN = (138,143,156); KRA, KRA2, KRA3 = (205,150,96), (180,126,76), (226,178,124)
VERDE = (34,170,90)
def F(n, s): return ImageFont.truetype(f"{B}/fontes/{n}", int(s*S))
def Fi(s, w):
    f = ImageFont.truetype(f"{B}/fontes/Inter-Variable.ttf", int(s*S))
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def p(v): return int(round(v*S))
def R(d, box, r, **k): d.rounded_rectangle(tuple(p(v) for v in box), p(r), **k)

bg = Image.open(f"{B}/fundos/fundo-grafite.jpg").convert("RGB")
img = bg.crop((0, 420, 1080, 1500)).resize((W, H), Image.LANCZOS).convert("RGBA")
gl = Image.new("RGBA", (W, H), (0,0,0,0))
ImageDraw.Draw(gl).ellipse((p(300), p(520), p(1080), p(1080)), fill=(255,90,31,120))
img = Image.alpha_composite(img, gl.filter(ImageFilter.GaussianBlur(p(120))))

def shadow(box, r, blur=26, dy=30, a=150):
    global img
    sh = Image.new("RGBA", (W, H), (0,0,0,0)); x0,y0,x1,y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((p(x0+10), p(y0+dy), p(x1+10), p(y1+dy)), p(r), fill=(0,0,0,a))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(p(blur))))

logo = Image.open(f"{B}/logos/logo-principal-cor.png").convert("RGBA")
lw = p(190); logo = logo.resize((lw, int(logo.height*lw/logo.width)), Image.LANCZOS)
img.alpha_composite(logo, (p(72), p(64)))
d = ImageDraw.Draw(img)

def grad_text(t, x, y, font):
    global img, d
    bb = d.textbbox((0,0), t, font=font, anchor="ls")
    mask = Image.new("L", (bb[2]-bb[0]+p(10), bb[3]-bb[1]+p(10)), 0)
    ImageDraw.Draw(mask).text((-bb[0], -bb[1]), t, font=font, fill=255, anchor="ls")
    grad = Image.new("RGBA", mask.size); gd = ImageDraw.Draw(grad)
    for xx in range(mask.size[0]):
        k = xx/max(1,mask.size[0]-1)
        gd.line([(xx,0),(xx,mask.size[1])], fill=tuple(int(LAR[i]+(AMB[i]-LAR[i])*k) for i in range(3))+(255,))
    grad.putalpha(mask)
    img.alpha_composite(grad, (p(x)+bb[0], p(y)+bb[1])); d = ImageDraw.Draw(img)

d.text((p(72), p(250)), "Sua loja própria", font=F("Kanit-ExtraBold.ttf", 72), fill=BRA, anchor="ls")
grad_text("sem taxa de marketplace", 72, 322, F("Kanit-ExtraBold.ttf", 56))
d.text((p(74), p(378)), "Pix, frete e painel fácil, com a sua marca", font=Fi(27, 500), fill=(201,205,214), anchor="ls")

# ---- cena: mesa de expedição
CX0, CY0, CX1, CY1 = 72, 430, 1008, 980
shadow((CX0, CY0, CX1, CY1), 28)
sw_, sh_ = CX1-CX0, CY1-CY0
scene = Image.new("RGBA", (p(sw_), p(sh_)), (238,233,226,255))
s = ImageDraw.Draw(scene); q = p
# prateleira com caixas
s.rectangle((q(30), q(150), q(560), q(162)), fill=(150,110,70))
for (x,w,h) in [(50,110,90),(170,90,70),(270,120,100),(400,100,80)]:
    s.rectangle((q(x), q(150-h), q(x+w), q(150)), fill=KRA)
    s.rectangle((q(x), q(150-h), q(x+w), q(150-h+10)), fill=KRA3)
    s.rectangle((q(x+w/2-6), q(150-h), q(x+w/2+6), q(150)), fill=KRA2)
# mesa
s.rectangle((0, q(390), q(sw_), q(sh_)), fill=(196,188,178))
s.rounded_rectangle((q(20), q(360), q(700), q(400)), q(8), fill=(120,86,56))
s.rectangle((q(60), q(400), q(84), q(sh_)), fill=(100,70,44)); s.rectangle((q(640), q(400), q(664), q(sh_)), fill=(100,70,44))
# lojista (atrás da mesa)
px = 300
s.rounded_rectangle((q(px-110), q(220), q(px+110), q(380)), q(60), fill=(70,90,150))      # tronco
s.rounded_rectangle((q(px-80), q(250), q(px+80), q(380)), q(24), fill=LAR)                # avental
s.rounded_rectangle((q(px-26), q(270), q(px+26), q(300)), q(8), fill=(255,255,255,200))
s.rectangle((q(px-14), q(190), q(px+14), q(228)), fill=(196,140,104))                      # pescoço
s.ellipse((q(px-52), q(90), q(px+52), q(204)), fill=(206,150,112))                         # rosto
s.chord((q(px-58), q(80), q(px+58), q(170)), 180, 360, fill=(60,40,32))                     # cabelo
s.rectangle((q(px-58), q(124), q(px-46), q(160)), fill=(60,40,32)); s.rectangle((q(px+46), q(124), q(px+58), q(160)), fill=(60,40,32))
s.ellipse((q(px-24), q(140), q(px-14), q(152)), fill=GRA); s.ellipse((q(px+14), q(140), q(px+24), q(152)), fill=GRA)
s.arc((q(px-18), q(160), q(px+18), q(186)), 20, 160, fill=(150,70,60), width=q(4))
# caixa aberta na mesa
bx0, bx1, by0, by1 = 180, 420, 300, 380
s.polygon([(q(bx0), q(by0)), (q(bx0-40), q(by0-46)), (q(bx0+40), q(by0-46)), (q(bx0+80), q(by0))], fill=KRA3)
s.polygon([(q(bx1), q(by0)), (q(bx1+40), q(by0-46)), (q(bx1-40), q(by0-46)), (q(bx1-80), q(by0))], fill=KRA3)
s.rectangle((q(bx0), q(by0), q(bx1), q(by1)), fill=KRA)
s.rectangle((q(bx0), q(by0), q(bx1), q(by0+10)), fill=KRA2)
# produto saindo da caixa
s.rounded_rectangle((q(262), q(250), q(338), q(312)), q(8), fill=AMB)
s.rounded_rectangle((q(276), q(262), q(324), q(274)), q(4), fill=BRA)
# braços até a caixa
for sx_, ex in ((px-100, bx0+30), (px+100, bx1-30)):
    s.line((q(sx_), q(240), q(ex), q(330)), fill=(70,90,150), width=q(34))
    s.ellipse((q(ex-20), q(318), q(ex+20), q(352)), fill=(206,150,112))
# etiqueta de envio na caixa
s.rounded_rectangle((q(330), q(330), q(408), q(372)), q(4), fill=BRA)
for k in range(3): s.rectangle((q(338), q(338+k*10), q(398-k*14), q(342+k*10)), fill=(170,174,184))
# caixa fechada ao lado com fita
s.rectangle((q(470), q(280), q(640), q(380)), fill=KRA)
s.rectangle((q(470), q(280), q(640), q(292)), fill=KRA3)
s.rectangle((q(546), q(280), q(564), q(380)), fill=(240,220,180))
# rolo de fita
s.ellipse((q(40), q(320), q(110), q(372)), fill=(240,220,180)); s.ellipse((q(60), q(334), q(90), q(358)), fill=(196,188,178))
mask = Image.new("L", scene.size, 0)
ImageDraw.Draw(mask).rounded_rectangle((0,0,scene.size[0]-1, scene.size[1]-1), p(28), fill=255)
img.paste(scene, (p(CX0), p(CY0)), mask)
d = ImageDraw.Draw(img)
R(d, (CX0, CY0, CX1, CY1), 28, outline=(90,96,110), width=p(2))

# ---- celular: painel da loja
X0, Y0, X1, Y1 = 690, 470, 960, 1030
shadow((X0, Y0, X1, Y1), 44)
d = ImageDraw.Draw(img)
R(d, (X0, Y0, X1, Y1), 44, fill=(22,24,30)); R(d, (X0, Y0, X1, Y1), 44, outline=(90,96,110), width=p(2))
sx0, sy0, sx1, sy1 = X0+11, Y0+11, X1-11, Y1-11
R(d, (sx0, sy0, sx1, sy1), 34, fill=(248,249,251))
R(d, ((sx0+sx1)/2-34, sy0+9, (sx0+sx1)/2+34, sy0+29), 10, fill=(22,24,30))
d.text((p(sx0+24), p(sy0+25)), "9:41", font=Fi(11, 700), fill=GRA, anchor="ls")
d.text((p(sx0+18), p(sy0+66)), "Minha Loja", font=Fi(15, 700), fill=GRA, anchor="ls")
d.text((p(sx0+18), p(sy0+86)), "Painel de vendas", font=Fi(11, 500), fill=CIN, anchor="ls")
# alerta de pedido
ay = sy0+104
R(d, (sx0+14, ay, sx1-14, ay+78), 14, fill=(230,247,237))
d.ellipse((p(sx0+26), p(ay+18), p(sx0+66), p(ay+58)), fill=VERDE)
cx, cy = sx0+46, ay+38
d.line([(p(cx-9), p(cy)), (p(cx-2), p(cy+7)), (p(cx+10), p(cy-7))], fill=BRA, width=p(4), joint="curve")
d.text((p(sx0+78), p(ay+34)), "Pedido pago", font=Fi(14, 700), fill=GRA, anchor="ls")
d.text((p(sx0+78), p(ay+56)), "Pix aprovado na hora", font=Fi(10.5, 500), fill=(80,110,90), anchor="ls")
# pedidos do dia
ly = ay + 108
d.text((p(sx0+18), p(ly)), "Pedidos de hoje", font=Fi(13, 700), fill=GRA, anchor="ls")
peds = [("#1042", "Separando", AMB), ("#1041", "Etiqueta pronta", LAR), ("#1040", "Enviado", VERDE)]
for i,(n,st,c) in enumerate(peds):
    y = ly + 14 + i*62
    R(d, (sx0+14, y, sx1-14, y+52), 12, fill=BRA, outline=(228,230,236), width=p(1))
    R(d, (sx0+26, y+12, sx0+54, y+40), 8, fill=KRA)
    d.rectangle((p(sx0+38), p(y+12), p(sx0+42), p(y+40)), fill=KRA2)
    d.text((p(sx0+66), p(y+32)), n, font=Fi(13, 700), fill=GRA, anchor="ls")
    tw = d.textlength(st, font=Fi(10, 700))/S
    R(d, (sx1-26-tw-16, y+15, sx1-26, y+37), 11, fill=c+(0,) if False else tuple(min(255,int(v*0.25+255*0.75)) for v in c))
    d.text((p(sx1-26-8-tw/2), p(y+31)), st, font=Fi(10, 700), fill=tuple(int(v*0.75) for v in c), anchor="ms")
# frete
fy = ly + 14 + 3*62 + 14
R(d, (sx0+14, fy, sx1-14, fy+50), 25, fill=LAR)
d.text((p((sx0+sx1)/2), p(fy+32)), "Gerar etiquetas de frete", font=Fi(12, 700), fill=BRA, anchor="ms")
R(d, ((sx0+sx1)/2-44, sy1-14, (sx0+sx1)/2+44, sy1-9), 3, fill=(190,194,204))

d.text((p(72), p(1040)), "agenciacolors.digital", font=Fi(22, 600), fill=(201,205,214), anchor="ls")
out = img.convert("RGB").resize((1080,1080), Image.LANCZOS)
out.save(sys.argv[1], optimize=True)

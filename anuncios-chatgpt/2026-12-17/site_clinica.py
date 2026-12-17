import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = "/home/user/redes/metodo/colors"
S = 2; W = H = 1080*S
LAR, GRA, BRA, AMB = (255,90,31), (38,42,51), (255,255,255), (255,194,51)
TEAL, TEAL2 = (24,150,150), (16,118,122)
CIN = (138,143,156)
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
    sh = Image.new("RGBA", (W, H), (0,0,0,0))
    x0,y0,x1,y1 = box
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

ft = F("Kanit-ExtraBold.ttf", 70)
d.text((p(72), p(250)), "Site para clínica", font=ft, fill=BRA, anchor="ls")
grad_text("e consultório", 72, 326, ft)
d.text((p(74), p(378)), "Pronto para receber pacientes pelo Google", font=Fi(27, 500), fill=(201,205,214), anchor="ls")

# ---- cena: recepção de clínica
CX0, CY0, CX1, CY1 = 72, 430, 1008, 980
shadow((CX0, CY0, CX1, CY1), 28)
d = ImageDraw.Draw(img)
scene = Image.new("RGBA", (p(CX1-CX0), p(CY1-CY0)), (236,232,226,255))
s = ImageDraw.Draw(scene)
def q(v): return p(v)
sw_, sh_ = CX1-CX0, CY1-CY0
# parede com faixa de madeira clara
s.rectangle((0, q(300), q(sw_), q(sh_)), fill=(226,220,212))
for i in range(0, sw_, 46):
    s.line((q(i), q(300), q(i), q(430)), fill=(214,206,196), width=q(2))
# piso
s.rectangle((0, q(430), q(sw_), q(sh_)), fill=(196,188,178))
s.line((0, q(430), q(sw_), q(430)), fill=(176,168,158), width=q(3))
# janela com luz
s.rounded_rectangle((q(40), q(40), q(200), q(250)), q(10), fill=(206,226,232), outline=(250,250,250), width=q(8))
s.line((q(120), q(44), q(120), q(246)), fill=(250,250,250), width=q(6))
s.line((q(44), q(145), q(196), q(145)), fill=(250,250,250), width=q(6))
# placa da clínica
s.rounded_rectangle((q(250), q(70), q(560), q(170)), q(16), fill=BRA)
s.ellipse((q(272), q(90), q(332), q(150)), fill=TEAL)
s.rectangle((q(296), q(100), q(308), q(140)), fill=BRA); s.rectangle((q(282), q(114), q(322), q(126)), fill=BRA)
s.text((q(350), q(118)), "Clínica", font=F("Kanit-ExtraBold.ttf", 30), fill=GRA, anchor="ls")
s.text((q(351), q(148)), "Recepção", font=Fi(17, 600), fill=CIN, anchor="ls")
# luminárias pendentes
for lx in (330, 480):
    s.line((q(lx), 0, q(lx), q(36)), fill=(120,116,110), width=q(2))
    s.pieslice((q(lx-34), q(20), q(lx+34), q(80)), 180, 360, fill=GRA)
    s.ellipse((q(lx-10), q(44), q(lx+10), q(60)), fill=AMB)
# planta
leaves=[(86,250,30,0),(60,280,34,0),(112,282,34,1),(40,320,32,1),(132,322,32,0),(70,330,38,1),(104,350,36,0),(52,365,28,0),(124,368,28,1),(88,300,30,1)]
for (cx,cy,r,v) in leaves:
    s.ellipse((q(cx-r*0.7), q(cy-r), q(cx+r*0.7), q(cy+r)), fill=(46,140,86) if v else (62,160,100))
s.rounded_rectangle((q(52), q(380), q(120), q(470)), q(10), fill=GRA)
# balcão
s.rounded_rectangle((q(180), q(300), q(640), q(320)), q(6), fill=(250,248,244))
s.rectangle((q(196), q(318), q(624), q(470)), fill=LAR)
s.rectangle((q(196), q(318), q(624), q(330)), fill=(214,70,20))
s.rectangle((q(196), q(458), q(624), q(470)), fill=(200,62,16))
# monitor no balcão
s.rounded_rectangle((q(440), q(200), q(600), q(296)), q(8), fill=GRA)
s.rounded_rectangle((q(448), q(208), q(592), q(286)), q(4), fill=(228,240,240))
s.rectangle((q(510), q(296), q(530), q(302)), fill=GRA)
s.rounded_rectangle((q(458), q(220), q(560), q(232)), q(3), fill=TEAL)
for i in range(3): s.rounded_rectangle((q(458), q(244+i*14), q(580-i*30), q(252+i*14)), q(3), fill=(170,200,200))
mask = Image.new("L", scene.size, 0)
ImageDraw.Draw(mask).rounded_rectangle((0,0,scene.size[0]-1, scene.size[1]-1), q(28), fill=255)
img.paste(scene, (p(CX0), p(CY0)), mask)
d = ImageDraw.Draw(img)
R(d, (CX0, CY0, CX1, CY1), 28, outline=(90,96,110), width=p(2))

# ---- celular com o site
X0, Y0, X1, Y1 = 690, 470, 960, 1030
shadow((X0, Y0, X1, Y1), 44)
d = ImageDraw.Draw(img)
R(d, (X0, Y0, X1, Y1), 44, fill=(22,24,30)); R(d, (X0, Y0, X1, Y1), 44, outline=(90,96,110), width=p(2))
sx0, sy0, sx1, sy1 = X0+11, Y0+11, X1-11, Y1-11
R(d, (sx0, sy0, sx1, sy1), 34, fill=(248,249,251))
R(d, ((sx0+sx1)/2-34, sy0+9, (sx0+sx1)/2+34, sy0+29), 10, fill=(22,24,30))
d.text((p(sx0+24), p(sy0+25)), "9:41", font=Fi(11, 700), fill=GRA, anchor="ls")
# topo do site
d.ellipse((p(sx0+16), p(sy0+42), p(sx0+44), p(sy0+70)), fill=TEAL)
d.rectangle((p(sx0+27), p(sy0+48), p(sx0+33), p(sy0+64)), fill=BRA); d.rectangle((p(sx0+22), p(sy0+53), p(sx0+38), p(sy0+59)), fill=BRA)
d.text((p(sx0+52), p(sy0+62)), "Sua Clínica", font=Fi(14, 700), fill=GRA, anchor="ls")
for i in range(3): d.rounded_rectangle((p(sx1-38), p(sy0+48+i*7), p(sx1-18), p(sy0+51+i*7)), p(1), fill=GRA)
# hero
hy0, hy1 = sy0+82, sy0+250
d.rectangle((p(sx0), p(hy0), p(sx1), p(hy1)), fill=TEAL)
cl = Image.new("RGBA", (W, H), (0,0,0,0)); ImageDraw.Draw(cl).ellipse((p(sx1-110), p(hy0-30), p(sx1+40), p(hy0+120)), fill=TEAL2+(255,))
cm = Image.new("L", (W, H), 0); ImageDraw.Draw(cm).rectangle((p(sx0), p(hy0), p(sx1)-1, p(hy1)), fill=255)
img.paste(cl, (0,0), Image.composite(cl.split()[3], Image.new("L",(W,H),0), cm)); d = ImageDraw.Draw(img)
d.text((p(sx0+18), p(hy0+44)), "Cuidado perto", font=F("Kanit-ExtraBold.ttf", 24), fill=BRA, anchor="ls")
d.text((p(sx0+18), p(hy0+74)), "de você", font=F("Kanit-ExtraBold.ttf", 24), fill=BRA, anchor="ls")
d.text((p(sx0+18), p(hy0+100)), "Consultas e exames com hora marcada", font=Fi(10, 500), fill=(214,240,240), anchor="ls")
R(d, (sx0+18, hy0+118, sx0+170, hy0+150), 16, fill=LAR)
d.text((p(sx0+94), p(hy0+139)), "Agendar consulta", font=Fi(11, 700), fill=BRA, anchor="ms")
# especialidades
ey = hy1 + 30
d.text((p(sx0+18), p(ey)), "Especialidades", font=Fi(13, 700), fill=GRA, anchor="ls")
esp = ["Clínica geral", "Pediatria", "Exames"]
tw = (sx1-sx0-36-16)/3
for i,t in enumerate(esp):
    x = sx0+18+i*(tw+8)
    R(d, (x, ey+12, x+tw, ey+92), 12, fill=BRA, outline=(228,230,236), width=p(1))
    d.ellipse((p(x+tw/2-16), p(ey+24), p(x+tw/2+16), p(ey+56)), fill=(222,242,242))
    d.ellipse((p(x+tw/2-6), p(ey+34), p(x+tw/2+6), p(ey+46)), fill=TEAL)
    d.text((p(x+tw/2), p(ey+78)), t, font=Fi(9, 600), fill=(90,96,108), anchor="ms")
# contato
cy = ey + 120
d.text((p(sx0+18), p(cy)), "Como chegar", font=Fi(13, 700), fill=GRA, anchor="ls")
R(d, (sx0+18, cy+12, sx1-18, cy+92), 12, fill=(232,238,240))
for k in range(4): d.line((p(sx0+18), p(cy+28+k*18), p(sx1-18), p(cy+20+k*18)), fill=(210,220,224), width=p(2))
d.ellipse((p(sx0+110), p(cy+34), p(sx0+130), p(cy+54)), fill=LAR)
d.polygon([(p(sx0+112), p(cy+48)), (p(sx0+128), p(cy+48)), (p(sx0+120), p(cy+64))], fill=LAR)
d.ellipse((p(sx0+116), p(cy+40), p(sx0+124), p(cy+48)), fill=BRA)
R(d, ((sx0+sx1)/2-44, sy1-14, (sx0+sx1)/2+44, sy1-9), 3, fill=(190,194,204))

# ---- cartão de busca no Google
gx0, gy0, gx1, gy1 = 300, 820, 680, 950
shadow((gx0, gy0, gx1, gy1), 22, blur=18, dy=16)
d = ImageDraw.Draw(img)
R(d, (gx0, gy0, gx1, gy1), 22, fill=BRA)
R(d, (gx0+18, gy0+16, gx1-18, gy0+52), 18, fill=(241,243,246))
d.ellipse((p(gx0+32), p(gy0+25), p(gx0+46), p(gy0+39)), outline=CIN, width=p(2.5))
d.line((p(gx0+44), p(gy0+37), p(gx0+51), p(gy0+44)), fill=CIN, width=p(3))
d.text((p(gx0+60), p(gy0+40)), "clínica perto de mim", font=Fi(15, 500), fill=(80,86,98), anchor="ls")
d.ellipse((p(gx0+18), p(gy0+68), p(gx0+46), p(gy0+96)), fill=TEAL)
d.rectangle((p(gx0+29), p(gy0+74), p(gx0+35), p(gy0+90)), fill=BRA); d.rectangle((p(gx0+24), p(gy0+79), p(gx0+40), p(gy0+85)), fill=BRA)
d.text((p(gx0+58), p(gy0+86)), "Sua Clínica", font=Fi(17, 700), fill=(26,13,171), anchor="ls")
d.text((p(gx0+58), p(gy0+110)), "Consultas e exames. Agende pelo site.", font=Fi(13, 500), fill=(110,116,128), anchor="ls")
d.text((p(72), p(1040)), "agenciacolors.digital", font=Fi(22, 600), fill=(201,205,214), anchor="ls")

out = img.convert("RGB").resize((1080,1080), Image.LANCZOS)
out.save(sys.argv[1], optimize=True)

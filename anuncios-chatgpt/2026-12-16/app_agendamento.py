import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = "/home/user/redes/metodo/colors"
S = 2; W = H = 1080*S
LAR, GRA, BRA, AMB = (255,90,31), (38,42,51), (255,255,255), (255,194,51)
CIN = (138,143,156)
def F(n, s): return ImageFont.truetype(f"{B}/fontes/{n}", int(s*S))
def Fi(s, w):
    f = ImageFont.truetype(f"{B}/fontes/Inter-Variable.ttf", int(s*S))
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def p(v): return int(round(v*S))

bg = Image.open(f"{B}/fundos/fundo-grafite.jpg").convert("RGB")
bg = bg.crop((0, 420, 1080, 1500)).resize((W, H), Image.LANCZOS)
img = bg.convert("RGBA")

# brilho laranja atrás do celular
gl = Image.new("RGBA", (W, H), (0,0,0,0)); g = ImageDraw.Draw(gl)
g.ellipse((p(560), p(300), p(1080), p(1000)), fill=(255,90,31,125))
gl = gl.filter(ImageFilter.GaussianBlur(p(120)))
img = Image.alpha_composite(img, gl)
d = ImageDraw.Draw(img)

# logo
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
        c = tuple(int(LAR[i]+(AMB[i]-LAR[i])*k) for i in range(3))
        gd.line([(xx,0),(xx,mask.size[1])], fill=c+(255,))
    grad.putalpha(mask)
    img.alpha_composite(grad, (p(x)+bb[0], p(y)+bb[1]))
    d = ImageDraw.Draw(img)

# título
ft = F("Kanit-ExtraBold.ttf", 74)
d.text((p(72), p(310)), "App de", font=ft, fill=BRA, anchor="ls")
grad_text("agendamento", 72, 392, ft)
sub = Fi(27, 500)
d.text((p(74), p(456)), "Seus clientes marcam", font=sub, fill=(201,205,214), anchor="ls")
d.text((p(74), p(494)), "horário pelo celular", font=sub, fill=(201,205,214), anchor="ls")

# itens com check
itens = ["Agenda aberta 24 horas", "Horários livres na hora", "Feito com a sua marca"]
for i, t in enumerate(itens):
    y = 600 + i*62
    d.ellipse((p(72), p(y-28), p(108), p(y+8)), fill=LAR)
    d.line([(p(81), p(y-10)), (p(88), p(y-2)), (p(100), p(y-18))], fill=BRA, width=p(4), joint="curve")
    d.text((p(124), p(y)), t, font=Fi(24, 600), fill=BRA, anchor="ls")

# celular
X0, Y0, X1, Y1 = 640, 150, 1000, 900
sh = Image.new("RGBA", (W, H), (0,0,0,0))
ImageDraw.Draw(sh).rounded_rectangle((p(X0+14), p(Y0+34), p(X1+14), p(Y1+50)), p(60), fill=(0,0,0,160))
sh = sh.filter(ImageFilter.GaussianBlur(p(26)))
img = Image.alpha_composite(img, sh); d = ImageDraw.Draw(img)
d.rounded_rectangle((p(X0), p(Y0), p(X1), p(Y1)), p(56), fill=(22,24,30))
d.rounded_rectangle((p(X0), p(Y0), p(X1), p(Y1)), p(56), outline=(90,96,110), width=p(2))
sx0, sy0, sx1, sy1 = X0+14, Y0+14, X1-14, Y1-14
d.rounded_rectangle((p(sx0), p(sy0), p(sx1), p(sy1)), p(44), fill=(244,245,248))
# ilha da câmera
d.rounded_rectangle((p(780), p(sy0+12), p(860), p(sy0+36)), p(12), fill=(22,24,30))
# barra de status
d.text((p(sx0+34), p(sy0+32)), "9:41", font=Fi(13, 700), fill=GRA, anchor="ls")
for k in range(3):
    d.rounded_rectangle((p(sx1-74+k*8), p(sy0+30-6-k*3), p(sx1-69+k*8), p(sy0+30)), p(1), fill=GRA)
d.rounded_rectangle((p(sx1-44), p(sy0+20), p(sx1-20), p(sy0+31)), p(3), outline=GRA, width=p(1.5))
d.rectangle((p(sx1-42), p(sy0+22), p(sx1-27), p(sy0+29)), fill=GRA)

# cabeçalho laranja
hy0, hy1 = sy0+50, sy0+190
d.rectangle((p(sx0), p(hy0), p(sx1), p(hy1)), fill=LAR)
ic = Image.open(f"{B}/logos/icone-ac-branco.png").convert("RGBA").resize((p(34), p(34)), Image.LANCZOS)
img.alpha_composite(ic, (p(sx0+22), p(hy0+18))); d = ImageDraw.Draw(img)
d.text((p(sx0+66), p(hy0+42)), "Sua Empresa", font=Fi(15, 700), fill=BRA, anchor="ls")
d.text((p(sx0+22), p(hy0+96)), "Agendar horário", font=F("Kanit-ExtraBold.ttf", 30), fill=BRA, anchor="ls")
d.text((p(sx0+22), p(hy0+124)), "Escolha o dia e o horário", font=Fi(14, 500), fill=(255,226,212), anchor="ls")

# dias
dias = [("SEG","18"),("TER","19"),("QUA","20"),("QUI","21"),("SEX","22")]
dw, gap = 54, 7
dx = sx0 + ((sx1-sx0) - (5*dw + 4*gap))/2
dy = hy1 + 22
d.text((p(sx0+22), p(dy+4)), "Janeiro", font=Fi(14, 700), fill=GRA, anchor="ls")
dy += 18
for i,(a,b) in enumerate(dias):
    x = dx + i*(dw+gap)
    sel = (i == 3)
    d.rounded_rectangle((p(x), p(dy), p(x+dw), p(dy+70)), p(14), fill=LAR if sel else BRA,
                        outline=None if sel else (228,230,236), width=p(1))
    d.text((p(x+dw/2), p(dy+26)), a, font=Fi(11, 700), fill=BRA if sel else CIN, anchor="ms")
    d.text((p(x+dw/2), p(dy+56)), b, font=F("Kanit-ExtraBold.ttf", 22), fill=BRA if sel else GRA, anchor="ms")

# horários
ty = dy + 106
d.text((p(sx0+22), p(ty)), "Horários livres", font=Fi(14, 700), fill=GRA, anchor="ls")
slots = ["08:00","09:00","10:30","11:30","13:00","14:30","15:30","16:00","17:30"]
ocup = {"09:00","13:00","16:00"}
sw, sh_, gx, gy = 94, 44, 10, 12
sx = sx0 + ((sx1-sx0) - (3*sw + 2*gx))/2
for i, t in enumerate(slots):
    r, c = divmod(i, 3)
    x = sx + c*(sw+gx); y = ty + 18 + r*(sh_+gy)
    if t == "14:30":
        d.rounded_rectangle((p(x), p(y), p(x+sw), p(y+sh_)), p(12), fill=LAR)
        col = BRA
    elif t in ocup:
        d.rounded_rectangle((p(x), p(y), p(x+sw), p(y+sh_)), p(12), fill=(232,234,239))
        col = (176,180,190)
    else:
        d.rounded_rectangle((p(x), p(y), p(x+sw), p(y+sh_)), p(12), fill=BRA, outline=(255,170,135), width=p(1.5))
        col = GRA
    d.text((p(x+sw/2), p(y+29)), t, font=Fi(15, 700), fill=col, anchor="ms")

# botão
by = ty + 18 + 3*(sh_+gy) + 18
d.rounded_rectangle((p(sx0+22), p(by), p(sx1-22), p(by+54)), p(27), fill=GRA)
d.text((p((sx0+sx1)/2), p(by+35)), "Confirmar horário", font=Fi(17, 700), fill=BRA, anchor="ms")
# barra home
d.rounded_rectangle((p(770), p(sy1-20), p(870), p(sy1-14)), p(3), fill=(190,194,204))

# notificação flutuante
nx0, ny0, nx1, ny1 = 470, 806, 830, 904
sh2 = Image.new("RGBA", (W, H), (0,0,0,0))
ImageDraw.Draw(sh2).rounded_rectangle((p(nx0+6), p(ny0+16), p(nx1+6), p(ny1+20)), p(22), fill=(0,0,0,150))
sh2 = sh2.filter(ImageFilter.GaussianBlur(p(18)))
img = Image.alpha_composite(img, sh2); d = ImageDraw.Draw(img)
d.rounded_rectangle((p(nx0), p(ny0), p(nx1), p(ny1)), p(22), fill=BRA)
d.ellipse((p(nx0+20), p(ny0+24), p(nx0+70), p(ny0+74)), fill=(34,170,90))
cx, cy = nx0+45, ny0+49
d.line([(p(cx-11), p(cy)), (p(cx-3), p(cy+8)), (p(cx+12), p(cy-8))], fill=BRA, width=p(4.5), joint="curve")
d.text((p(nx0+86), p(ny0+44)), "Horário confirmado", font=Fi(18, 700), fill=GRA, anchor="ls")
d.text((p(nx0+86), p(ny0+72)), "Quinta, 21 de janeiro, 14:30", font=Fi(14, 500), fill=(110,116,128), anchor="ls")

# rodapé
d.text((p(540), p(1030)), "agenciacolors.digital", font=Fi(24, 600), fill=(201,205,214), anchor="ms")

out = img.convert("RGB").resize((1080,1080), Image.LANCZOS)
out.save(sys.argv[1], quality=95) if sys.argv[1].endswith(".jpg") else out.save(sys.argv[1], optimize=True)

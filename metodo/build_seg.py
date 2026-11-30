"""Artes de segunda 30/11/2026.
Uso: python3 metodo/build_seg.py saida [funcao ...]
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fds import *  # noqa: F401,F403  (cores, utilidades e ícones do padrão)

ICONS.update({
    "megaphone": '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/>',
    "brain": '<path d="M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44 2.5 2.5 0 0 1-2.96-3.08 3 3 0 0 1-.34-5.58 2.5 2.5 0 0 1 1.32-4.24 2.5 2.5 0 0 1 1.98-3A2.5 2.5 0 0 1 9.5 2z"/><path d="M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44 2.5 2.5 0 0 0 2.96-3.08 3 3 0 0 0 .34-5.58 2.5 2.5 0 0 0-1.32-4.24 2.5 2.5 0 0 0-1.98-3A2.5 2.5 0 0 0 14.5 2z"/>',
    "inbox": '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>',
    "hourglass": '<path d="M5 22h14M5 2h14"/><path d="M17 22v-4.17a2 2 0 0 0-.59-1.42L12 12l-4.41 4.41A2 2 0 0 0 7 17.83V22"/><path d="M7 2v4.17a2 2 0 0 0 .59 1.42L12 12l4.41-4.41A2 2 0 0 0 17 6.17V2"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
})


def footer_cdx_dark(img, y=1270):
    f1, f2 = font("open", 26, 700), font("open", 26, 400)
    draw_text(img, (M, y), "Condutrix", f1, hexc("#FFFFFF"))
    draw_text(img, (M + text_w("Condutrix ", f1), y), "Negócio Inteligente", f2, hexc("#D9CCF7"))
    draw_text(img, (W - M, y), "condutrix.com.br", font("open", 26, 600), hexc(LI), anchor="rs")


# =================== CONDUTRIX ===================

# Segunda 10h: cada um no que faz melhor
def c30_10():
    img = canvas("#FFFFFF")
    add_svg(img, glow(990, 130, 420, LI, 0.30, "g1") + glow(60, 1240, 360, V, 0.08, "g2"))
    logo(img, "cdx-h-cor.png", M, M, width=290)
    chip(img, M, 236, "SEGUNDA-FEIRA", "open", LC, RD, dot=V)
    ft = font("open", 80, 800)
    lines_block(img, M, 410, [[("Divida bem", RP)], [("a sua ", RP), ("semana.", ("grad", V, RD))]], ft, 92)
    rows = [("bot", "A IA", "cuida do repetitivo", True),
            ("users", "A equipe", "cuida das pessoas", False),
            ("target", "Você", "cuida das decisões", False)]
    y0, hh, gap = 540, 158, 24
    for i, (ic, who, what, hi) in enumerate(rows):
        y = y0 + i * (hh + gap)
        box = (M, y, W - M, y + hh)
        if hi:
            shadow(img, box, 34, color=(95, 34, 216, 70), blur=26, offset=(0, 14))
            grad_box(img, box, 34, V, RD, f"rw{i}")
            add_svg(img, f'<circle cx="{M+92}" cy="{y+hh/2}" r="50" fill="#FFFFFF" fill-opacity="0.16"/>')
            icon(img, ICONS[ic], M + 66, y + hh / 2 - 26, 52, "#FFFFFF", 2.2)
            c1, c2 = "#FFFFFF", "#EDE4FF"
        else:
            rrect(img, box, 34, hexc(LC))
            icon_tile(img, ic, M + 42, y + hh / 2 - 50, 100, V, RD, f"rt{i}")
            c1, c2 = RP, TXC
        draw_text(img, (M + 184, y + 70), who, font("open", 40, 800), hexc(c1))
        draw_text(img, (M + 184, y + 118), what, font("open", 32, 400), hexc(c2))
    draw_text(img, (M, 1150), "Cada um no que faz melhor,", font("open", 34, 700), hexc(RP))
    draw_text(img, (M, 1196), "e o negócio anda.", font("open", 34, 700), hexc(V))
    footer_cdx(img, 1282)
    return img


# Segunda 16h: 4 sinais
def c30_16():
    img = canvas(LC)
    add_svg(img, glow(1000, 120, 400, LI, 0.30, "g1"))
    logo(img, "cdx-h-cor.png", M, M, width=290)
    grad_text(img, (M - 6, 470), "4", font("open", 300, 800), V, RD)
    fx = M + 200
    ft = font("open", 62, 800)
    draw_text(img, (fx, 318), "sinais de que é", ft, hexc(RP))
    draw_text(img, (fx, 392), "hora de ", ft, hexc(RP))
    grad_text(img, (fx + text_w("hora de ", ft), 392), "automatizar", ft, V, RD)
    items = [("repeat", "Você faz a mesma tarefa toda semana", True),
             ("sheet", "Informações se perdem entre conversas e planilhas", True),
             ("hourglass", "Clientes esperam para ter resposta", False),
             ("file", "Os relatórios sempre ficam para depois", False)]
    y0, hh, gap = 516, 134, 16
    for i, (ic, t, done) in enumerate(items):
        y = y0 + i * (hh + gap)
        box = (M, y, W - M, y + hh)
        shadow(img, box, 30, color=(41, 13, 61, 24), blur=20, offset=(0, 8))
        rrect(img, box, 30, hexc("#FFFFFF"))
        if done:
            grad_box(img, (M + 34, y + hh / 2 - 28, M + 90, y + hh / 2 + 28), 16, V, RD, f"cb{i}")
            icon(img, ICONS["check"], M + 44, y + hh / 2 - 18, 36, "#FFFFFF", 3.2)
        else:
            rrect(img, (M + 34, y + hh / 2 - 28, M + 90, y + hh / 2 + 28), 16, hexc("#FFFFFF"),
                  outline=hexc("#D6C8F6"), width=3)
        fi = font("open", 32, 600)
        ls = wrap(t, fi, 640)
        ty = y + hh / 2 + 11 - (len(ls) - 1) * 21
        for k, ln in enumerate(ls):
            draw_text(img, (M + 122, ty + k * 42), ln, fi, hexc(RP))
        add_svg(img, f'<circle cx="{W-M-62}" cy="{y+hh/2}" r="36" fill="{LC}"/>')
        icon(img, ICONS[ic], W - M - 81, y + hh / 2 - 19, 38, V, 2.2)
    draw_text(img, (M, 1180), "Quantos você marcou?", font("open", 38, 800), hexc(V))
    footer_cdx(img, 1282)
    return img


# Segunda 20h: devolver tempo
def c30_20():
    img = canvas(RP)
    add_svg(img, f'''<defs><pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="2" fill="#FFFFFF" fill-opacity="0.05"/></pattern></defs>
      <rect width="1080" height="1350" fill="url(#dots)"/>''' + glow(980, 180, 520, V, 0.55, "g1") + glow(80, 1300, 420, V, 0.30, "g2"))
    logo(img, "cdx-h-branca.png", M, M, width=290)
    ft = font("open", 84, 800)
    lines_block(img, M, 370, [[("Automatizar não é", "#FFFFFF")], [("substituir", "#FFFFFF")],
                               [("pessoas.", ("grad", LI, "#C9B2FF"))]], ft, 98)
    add_svg(img, f'<rect x="{M}" y="618" width="110" height="8" rx="4" fill="{V}"/>')
    paragraph(img, M, 720, "É devolver tempo para o trabalho que precisa de gente:",
              font("open", 42, 600), "#EDE4FF", 880, 58)
    items = [("chat", "Ouvir o cliente"), ("heart", "Cuidar da equipe"), ("trend", "Pensar no futuro do negócio")]
    y0, hh, gap = 862, 104, 18
    for i, (ic, t) in enumerate(items):
        y = y0 + i * (hh + gap)
        box = (M, y, W - M, y + hh)
        add_svg(img, f'<rect x="{M}" y="{y}" width="{W-2*M}" height="{hh}" rx="28" fill="#FFFFFF" fill-opacity="0.07" '
                     f'stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="2"/>')
        icon_tile(img, ic, M + 18, y + 18, 68, V, RD, f"i{i}")
        draw_text(img, (M + 114, y + hh / 2 + 12), t, font("open", 34, 600), hexc("#FFFFFF"))
    footer_cdx_dark(img, 1282)
    return img


# =================== NEGÓCIO PRONTO ===================

# Segunda 10h: mito ou verdade
def n30_10():
    img = canvas("#FFFFFF")
    add_svg(img, glow(1000, 140, 400, LA, 0.85, "g1"))
    logo(img, "np-h-cor.png", M, M, width=320)
    chip(img, M, 206, "MITO OU VERDADE?", "noto", AZ, "#FFFFFF", size=24, h=50)
    ft = font("noto", 84, 800)
    lines_block(img, M, 390, [[("Só empreende", MA)], [("quem já", MA)], [("sabe tudo?", ("grad", AZ, AZ2))]], ft, 96)
    y = 630
    bw = (W - 2 * M - 28) / 2
    b1 = (M, y, M + bw, y + 150)
    rrect(img, b1, 34, hexc(CL))
    add_svg(img, f'<circle cx="{M+70}" cy="{y+75}" r="30" fill="#FFFFFF"/>')
    icon(img, ICONS["x"], M + 54, y + 59, 32, "#9AA6CF", 3)
    draw_text(img, (M + 122, y + 92), "Verdade", font("noto", 42, 700), hexc("#9AA6CF"))
    b2 = (M + bw + 28, y, W - M, y + 150)
    shadow(img, b2, 34, color=(39, 69, 244, 80), blur=26, offset=(0, 16))
    grad_box(img, b2, 34, AZ, AZ2, "bg2")
    add_svg(img, f'<circle cx="{b2[0]+70}" cy="{y+75}" r="30" fill="#FFFFFF"/>')
    icon(img, ICONS["check"], b2[0] + 54, y + 59, 32, AZ, 3.4)
    draw_text(img, (b2[0] + 122, y + 92), "Mito", font("noto", 42, 800), hexc("#FFFFFF"))
    paragraph(img, M, 880, "Ninguém começa sabendo tudo. Quem empreende aprende fazendo.",
              font("noto", 36, 400), TXN, 880, 52)
    box = (M, 1010, W - M, 1170)
    rrect(img, box, 30, hexc(CL))
    add_svg(img, f'<rect x="{M}" y="1010" width="10" height="160" rx="5" fill="{AZ}"/>')
    icon(img, ICONS["box"], M + 44, 1062, 56, AZ, 2.2)
    fb = font("noto", 32, 700)
    draw_text(img, (M + 130, 1080), "Com uma estrutura pronta, você", fb, hexc(MA))
    draw_text(img, (M + 130, 1126), "aprende o negócio já operando.", fb, hexc(AZ))
    footer_np(img, 1266)
    return img


# Segunda 16h: primeiro mês
def n30_16():
    img = canvas(CL)
    add_svg(img, glow(1020, 120, 380, LA, 0.9, "g1"))
    logo(img, "np-h-cor.png", M, M, width=320)
    chip(img, M, 206, "PRIMEIRO MÊS", "noto", "#FFFFFF", AZ, size=24, h=50)
    ft = font("noto", 76, 800)
    lines_block(img, M, 380, [[("Seu primeiro mês", MA)], [("com o ", MA), ("negócio próprio", ("grad", AZ, AZ2))]], ft, 88)
    cards = [("users", "Conheça", "seu cliente"), ("megaphone", "Divulgue", "todo dia"),
             ("heart", "Atenda", "muito bem"), ("chart", "Olhe", "os números")]
    cw, ch, gap = (W - 2 * M - 24) / 2, 250, 24
    y0 = 536
    for i, (ic, b, t) in enumerate(cards):
        cx = M + (i % 2) * (cw + gap)
        cy = y0 + (i // 2) * (ch + gap)
        box = (cx, cy, cx + cw, cy + ch)
        shadow(img, box, 34, color=(19, 27, 58, 30), blur=22, offset=(0, 10))
        rrect(img, box, 34, hexc("#FFFFFF"))
        icon_tile(img, ic, cx + 36, cy + 36, 92, AZ, AZ2, f"nc{i}")
        draw_text(img, (cx + cw - 36, cy + 84), f"0{i+1}", font("noto", 30, 800), hexc(LA), anchor="rs")
        draw_text(img, (cx + 36, cy + 180), b, font("noto", 40, 800), hexc(MA))
        draw_text(img, (cx + 36, cy + 222), t, font("noto", 32, 400), hexc(TXN))
    draw_text(img, (M, 1150), "Qual vai ser o seu primeiro foco?", font("noto", 36, 800), hexc(AZ))
    footer_np(img, 1266)
    return img


# Segunda 20h: comece pequeno
def n30_20():
    img = canvas(MA)
    add_svg(img, f'''<defs><pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="2" fill="#FFFFFF" fill-opacity="0.06"/></pattern></defs>
      <rect width="1080" height="1350" fill="url(#dots)"/>''' + glow(860, 420, 560, AZ, 0.45, "g1"))
    logo(img, "np-h-escuro.png", M, M, width=340)
    # escada
    steps = ""
    n, sw, base = 5, 120, 640
    x0 = W - M - n * sw
    for i in range(n):
        h = 70 + i * 80
        op = 0.35 + i * 0.16
        steps += f'<rect x="{x0+i*sw}" y="{base-h}" width="{sw-14}" height="{h}" rx="18" fill="url(#st)" fill-opacity="{min(op,1):.2f}"/>'
    add_svg(img, f'''<defs><linearGradient id="st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AZ2}"/><stop offset="1" stop-color="{AZ}"/></linearGradient></defs>
      {steps}
      <rect x="{x0}" y="{base}" width="{n*sw-14}" height="3" rx="1.5" fill="#26315E"/>''')
    fx, fy = x0 + (n - 1) * sw + (sw - 14) / 2, base - (70 + (n - 1) * 80) - 70
    add_svg(img, f'<circle cx="{fx}" cy="{fy+20}" r="44" fill="#FFFFFF"/>')
    icon(img, ICONS["flag"], fx - 22, fy - 2, 44, AZ, 2.4)
    add_svg(img, f'<circle cx="{x0+(sw-14)/2}" cy="{base-70-40}" r="18" fill="#FFFFFF"/>')
    ft = font("noto", 100, 800)
    lines_block(img, M, 820, [[("Comece pequeno.", "#FFFFFF")], [("Cresça com", "#FFFFFF")],
                               [("constância.", ("grad", "#8EA0FF", AZ2))]], ft, 116)
    draw_text(img, (M, 1128), "Todo negócio grande começou com um passo.", font("noto", 34, 600), hexc(LA))
    footer_np(img, 1236 + 30, dark=True)
    return img


JOBS = {
    "2026-11-30": [("condutrix-10h", c30_10), ("condutrix-16h", c30_16), ("condutrix-20h", c30_20),
                   ("negocio-pronto-10h", n30_10), ("negocio-pronto-16h", n30_16), ("negocio-pronto-20h", n30_20)],
}

if __name__ == "__main__":
    only = set(sys.argv[2:])
    for day, jobs in JOBS.items():
        os.makedirs(f"{OUT}/{day}", exist_ok=True)
        for name, fn in jobs:
            if only and fn.__name__ not in only:
                continue
            img = fn()
            out = img.convert("RGB").resize((W, H), Image.LANCZOS)
            path = f"{OUT}/{day}/{name}.jpg"
            out.save(path, "JPEG", quality=95, subsampling=0, optimize=True)
            print(path)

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

def janela(a, x, y, w, h, barra=52):
    a.ret(x, y, w, h, r=26, cor=BRANCO)
    a.bruto(f'<rect x="{x}" y="{y}" width="{w}" height="{barra}" rx="26" fill="#F3F0EB"/><rect x="{x}" y="{y+barra/2}" width="{w}" height="{barra/2}" fill="#F3F0EB"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        a.circulo(x + 32 + i * 24, y + barra / 2, 7, c)

def ok(a, cx, cy, r=18):
    a.circulo(cx, cy, r, "#E6F5EE")
    a.bruto(f'<path d="M{cx-9} {cy} l6 6 l11 -12" stroke="{VERDE}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

def nao(a, cx, cy, r=18):
    a.circulo(cx, cy, r, "#FDE7E7")
    a.bruto(f'<path d="M{cx-7} {cy-7} l14 14 M{cx+7} {cy-7} l-14 14" stroke="#D64545" stroke-width="4" fill="none" stroke-linecap="round"/>')

def pessoa(a, cx, cy, s=1.0, cor=LARANJA):
    a.circulo(cx, cy - 34 * s, 22 * s, cor)
    a.bruto(f'<path d="M{cx-40*s} {cy+42*s} q0 -52 {40*s} -52 q{40*s} 0 {40*s} 52 z" fill="{cor}"/>')

def num(a, cx, cy, n, r=26, fundo=LARANJA, cor=BRANCO):
    a.circulo(cx, cy, r, fundo)
    a.texto(cx, cy + 10, str(n), 28, 800, cor, "middle")

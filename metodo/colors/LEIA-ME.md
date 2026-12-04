# Agência Colors: artes dos posts (Instagram e Facebook)

Cada post leva para um artigo do blog agenciacolors.digital (novo ou atualizado).

## Gerar

Requisitos: Python 3, Pillow e cairosvg (`python3 -m pip install pillow cairosvg`).

```
python3 metodo/colors.py posts.json saida
```

`posts.json` é uma lista. Exemplo:

```json
[
  {"arquivo": "colors-10h.jpg", "tema": "claro", "selo": "SEO e GEO",
   "titulo": "Como aparecer no *ChatGPT* com a sua empresa",
   "texto": "O que liberar no site, que conteúdo a IA cita e como medir.",
   "rodape": "Artigo novo no blog"},
  {"arquivo": "colors-16h.jpg", "tema": "grafite", "selo": "Google",
   "titulo": "Como fazer sua empresa *aparecer no Google* em 2026",
   "texto": "Perfil da Empresa, resumo de IA e o que muda na busca.",
   "rodape": "Artigo atualizado"}
]
```

- `tema`: `claro`, `grafite` ou `laranja`. Nos 3 posts do dia use os três, um de cada.
- `titulo`: o título do artigo (pode encurtar). Palavras entre `*asteriscos*` ganham destaque laranja (no tema laranja, grafite). Destaque 1 a 3 palavras.
- `selo`: categoria curta (Sites, Loja virtual, SEO e GEO, Google, Google Ads, Apps, Marketing, WhatsApp, Branding).
- `texto`: uma frase de apoio, até uns 70 caracteres.
- `rodape`: `Artigo novo no blog` ou `Artigo atualizado`.
- `chamada` (opcional): padrão `Leia o artigo no blog`.

Saída: JPEG 1080x1350 (4:5), qualidade 95, sem faixas brancas. Abra e confira cada arte.

## Arquivos da marca

- `logos/`: logo principal colorida e branca, horizontal branca, ícones AC (cor, laranja, grafite, branco). Use sempre o arquivo pronto, sem sombra nem efeito. Sobre laranja, logo branca.
- `camaleao-dourado.png`: mascote. Sempre inteiro; pode olhar para os dois lados.
- `fundos/`: fundos tech claro, grafite e laranja; escritório virtual.
- `fontes/`: Space Grotesk (títulos), Inter (textos), Kanit (só na logo).
- `cores.json` e `cores.css`: paleta oficial (laranja #FF5A1F, grafite #262A33, branco).

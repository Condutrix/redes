# Agência Colors: artes dos posts (Instagram e Facebook), versão 2

Cada post leva para um artigo do blog agenciacolors.digital (novo ou atualizado). A arte conversa com o artigo: mostra os pontos, o número ou a pergunta do próprio texto e traz o endereço do artigo na barra do rodapé.

## Gerar

Requisitos: Python 3, Pillow e cairosvg (`python3 -m pip install pillow cairosvg`).

```
python3 metodo/colors.py posts.json saida
```

Saída: JPEG 1080x1350 (4:5), qualidade 95, sem faixas brancas. Abra e confira cada arte antes de usar.

## Escolher o layout pelo tipo de artigo

| Layout | Quando usar | Tema padrão | Camaleão |
|---|---|---|---|
| `pergunta` | dúvida direta, IA, "como faço" | grafite | em pé na janela do chat |
| `lista` | passo a passo, checklist, "X formas" | claro | 3 ou 4 itens: em cima dos cartões; 5 ou 6: sem |
| `numero` | preço, prazo, dado forte do artigo | laranja | sobre anéis dentro do cartão do número |
| `capa` | guia, "o que é", artigo de base | claro | em pé no navegador |
| `comparacao` | A ou B, canais, plataformas | claro | sem |
| `cena` | institucional, bastidores, marca | grafite | sem (a cena é o destaque) |
| `citacao` | frase forte, regra de ouro | grafite | grande sobre anéis |

Regras do dia:
- Os 3 posts do dia (10h, 16h, 20h) usam 3 layouts diferentes e, quando der, 3 temas diferentes. O gerador avisa se o mesmo layout repetir no mesmo `dia`.
- Só fatos do artigo: preços, prazos, números e nomes exatamente como estão no texto. Nada inventado.
- Sem travessão.

## Campos

Comuns: `arquivo`, `dia` (AAAA-MM-DD), `layout`, `tema` (opcional), `selo` (categoria curta), `titulo` (palavras entre `*asteriscos*` ganham destaque), `link` (endereço do artigo), `rodape` (`Artigo novo` ou `Artigo atualizado`), `chamada` (padrão `Leia no blog`), `camaleao` (`sim`, `nao`, `esquerda`, `direita`), `imagem` (caminho local de uma imagem do artigo, opcional).

Por layout:
- `pergunta`: `pergunta`, `resposta` (curta), `pontos` (2 a 4 frases curtas), `dado` (opcional).
- `lista`: `itens` = lista de `{"icone", "titulo", "texto"}` (3 a 6; textos de até ~45 caracteres).
- `numero`: `numero` (a barra `|` quebra a linha, ex. `R$ 500|a R$ 1.500`), `rotulo`, `nota` (opcional), `cartoes` = 2 ou 3 `{"icone", "titulo", "valor"}` (valor também aceita `|`).
- `capa`: `resumo` (1 a 2 frases), `cena` (arquivo em `cenas/`), `foco` e `foco_y` (0 a 1, recorte).
- `comparacao`: `colunas` = 2 ou 3 `{"nome", "icone", "destaque": true/false, "linhas": [["Custo", "Gratuito"], ["Prazo", "De dias a semanas"]]}`.
- `cena`: `cena` (padrão `escritorio-colors.jpg`), `texto`, `tags` (ex. `Sites · Loja virtual · SEO · Google Ads`).
- `citacao`: `frase`, `autor` (ex. `Do artigo Como aparecer no Google em 2026`).

Ícones (os mesmos das imagens do site): carrinho, loja, globo, cartao, porcento, servidor, chave, megafone, relogio, check, paginas, paleta, imagem, plug, lupa, raio, etiqueta, navegador, foguete, suporte, calendario, dinheiro, caixa, seta, robo, mapa, grafico, chat, escudo, estrela, link, texto.

Exemplo completo dos 3 posts de um dia: `colors/exemplo-posts.json`.

## Arquivos da marca

- `logos/`: logo principal colorida e branca, horizontal branca, ícones AC. Sempre o arquivo pronto, sem sombra nem efeito. Sobre laranja, logo branca.
- `camaleao-dourado.png`: mascote. Sempre inteiro; pode olhar para os dois lados.
- `cenas/`: `escritorio-colors.jpg` (escritório com a logo, para `cena`) e `escritorio-virtual-claro.jpg` (sala isométrica SITE/SEO/APP/LOJA, melhor na `capa`).
- `fundos/`: fundos tech claro, grafite e laranja.
- `fontes/`: Space Grotesk (títulos), Inter (textos), Kanit (só na logo).
- `icones.json`: ícones de traço do site.
- `cores.json` e `cores.css`: paleta oficial (laranja #FF5A1F, grafite #262A33, âmbar #FFC233, laranja claro #FF8A12, amarelo #FFD60A; degradê da logo #FF4700, #FFAB42, #FFD60A).

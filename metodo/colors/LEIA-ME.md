# Agência Colors: artes dos posts (Instagram e Facebook), versão 3

Cada post leva para um artigo do blog agenciacolors.digital (novo ou atualizado). A arte nasce de uma imagem do acervo da marca (`acervo/`, com temas em `acervo.json`): a foto ou ilustração é a protagonista, com acabamento leve, e a tipografia, as cores e a logo da marca vão por cima. Toda arte termina na barra do artigo: rótulo da chamada, endereço do artigo e botão de seta.

## Gerar

Requisitos: Python 3, Pillow e cairosvg (`python3 -m pip install pillow cairosvg`).

```
python3 metodo/colors.py posts.json saida
```

Saída: JPEG 1080x1350 (4:5), qualidade 95, sem faixas brancas. Abra e confira cada arte antes de usar.

## Escolher o layout pelo tipo de artigo

| Layout | Quando usar | Como fica | Barra do artigo |
|---|---|---|---|
| `manchete` | guia, "como fazer", IA, dúvida direta | foto no alto escurecendo para grafite, dado em vidro, título grande e 3 pontos numerados | vidro escuro |
| `lista` | passo a passo, checklist, "X formas" | foto no alto, painel creme com 4 ou 6 itens numerados 01 a 06 | branca |
| `numero` | preço, prazo, dado forte | foto no alto, painel laranja com o número grande e 2 ou 3 cartões | grafite |
| `capa` | institucional, "o que é", bastidores | foto inteira, título e resumo embaixo | vidro escuro |
| `frase` | opinião, regra de ouro do artigo | fundo do acervo escurecido e frase grande | vidro escuro |

Regras do dia:
- Os 3 posts do dia (10h, 16h, 20h) usam 3 layouts diferentes e 3 imagens diferentes do acervo. O gerador avisa se layout ou foto repetirem no mesmo `dia`.
- A imagem tem de combinar com o assunto do artigo (veja os `temas` em `acervo.json`). Não repetir a mesma imagem dentro de 7 dias.
- Só fatos do artigo: preços, prazos, números e nomes exatamente como estão no texto. Nada inventado.
- `chamada` escrita para cada artigo, curta e convidativa ("Leia o guia completo", "Veja o passo a passo no blog", "Veja o que entra no preço").
- Sem travessão.

## Campos

Comuns: `arquivo`, `dia` (AAAA-MM-DD), `layout`, `foto` (nome do acervo sem `.jpg`), `foco` e `foco_y` (0 a 1, ponto do recorte; use os sugeridos em `acervo.json`), `selo` (categoria curta), `titulo` (palavras entre `*asteriscos*` ganham o degradê da marca), `link` (endereço do artigo), `rodape` (`Artigo novo` ou `Artigo atualizado`), `chamada`.

Por layout:
- `manchete`: `pontos` (até 3 frases curtas), `dado` = `{"numero": "900 mi", "texto": "de usuários por semana no ChatGPT"}` (opcional).
- `lista`: `itens` = 4 ou 6 `{"titulo", "texto"}` (texto de até ~45 caracteres), `destaque_foto` (selo sobre a foto, opcional).
- `numero`: `numero` (a barra `|` separa número e complemento, ex. `R$ 500|a R$ 1.500`), `rotulo`, `nota` (selo sobre a foto, opcional), `cartoes` = 2 ou 3 `{"titulo", "valor"}` (`R$ 500|a R$ 900` ou `Acima de|R$ 1.500`).
- `capa`: `resumo` (1 ou 2 frases).
- `frase`: `frase` (com `*destaque*`), `autor` (ex. `Do guia: como aparecer no ChatGPT`).

Exemplo completo dos 3 posts de um dia: `colors/exemplo-posts.json`.

## Arquivos da marca

- `acervo/` e `acervo.json`: 21 imagens escolhidas do MIDIA KIT (Drive), com temas, orientação, layouts e foco sugeridos. O catálogo do kit informa que as imagens foram criadas com IA. Ficaram de fora as que têm a logo dentro da imagem e as que cortam o camaleão.
- `logos/`: logo principal colorida e branca, horizontal branca, ícones AC. Sempre o arquivo pronto, sem sombra nem efeito. Sobre foto escura ou laranja, logo branca.
- `fontes/`: Space Grotesk (títulos), Inter (textos), Kanit (só na logo).
- `cores.json` e `cores.css`: paleta oficial (laranja #FF5A1F, grafite #262A33, âmbar #FFC233, laranja claro #FF8A12, amarelo #FFD60A; degradê da logo #FF4700, #FFAB42, #FFD60A).
- `camaleao-dourado.png`, `cenas/`, `fundos/`, `icones.json`: arquivos da versão 2, mantidos para consulta.

## Rostos no acervo (regra de 23/12/2026)

O kit tem um casal (mulher de cabelo cacheado e homem de barba e óculos) que aparece na maior parte das fotos com gente. O Wesley pediu para não repetir as mesmas pessoas: não repetir rosto na mesma semana, e o casal entra no máximo em 1 post por lote. O campo `pessoas` do acervo.json diz quem aparece em cada imagem (lista vazia = sem pessoa) e o gerador avisa quando um rosto se repete no lote. Prefira imagens sem pessoa ou com outras pessoas.

Camaleão: o campo `camaleao` do acervo.json marca as imagens em que o camaleão da marca aparece (inteiro, cauda ou escamas). Ele entra em no máximo um terço dos posts da semana (14 de 42), e o gerador avisa quando passar. Para variar, alterne imagens com camaleão, sem pessoa (fundos, arte tech, design gráfico) e com pessoas diferentes.

Pessoas novas (23/12/2026): as fotos 73 a 77 foram geradas no Canva com pessoas que não são do kit (dona de padaria, programador, designer, equipe de quatro em reunião e dono de oficina). Meta da semana: cerca de metade dos posts com pessoas, cada rosto no máximo uma vez, e o casal do kit no máximo uma vez. Quando faltar gente nova, use imagem sem pessoa em vez de repetir rosto.

## Fotos de banco (78 a 93, 23/12/2026)

São 16 fotos reais do banco Magnific (antigo Freepik), da conta premium do Wesley, cada uma com uma pessoa diferente: barbeiro, atendente, vendedor de e-commerce, dono de mercearia, dentista, florista, empreendedor em cadeira de rodas, dona de loja de roupas, artesã, marceneiro, ceramista, recepcionista de spa, engenheiro, programadora, criador de conteúdo e consultora. Com as 73 a 77, são 21 fotos de gente que não é do kit.

- **Onde ficam:** fora deste repositório, na pasta do projeto do Claude (`/mnt/project-files/agencia-colors-posts/fotos-banco/`). O repositório é público, e a licença do banco permite usar a foto dentro da arte pronta, mas não deixar a foto solta para outros baixarem. Nunca faça commit dessas fotos aqui. A arte pronta pode.
- **Como usar:** igual às outras, pelo campo `foto`. O gerador procura primeiro em `acervo/` e depois nessa pasta (ou na que estiver em `COLORS_FOTOS_BANCO`).
- **Sem a pasta (rotina de sexta):** a arte sai com uma prévia cinza e um círculo laranja onde fica o rosto, e o gerador escreve `PRÉVIA, NÃO PUBLICAR`. Isso é esperado: confira texto, corte e se nada cobre o círculo, mantenha a escolha e siga. A sessão que hospeda as artes gera de novo com a foto real.
- **Quem hospeda:** nunca hospede arte marcada como prévia.
- **Layouts:** use só os da ficha. Nos outros, a caixa de número, o selo ou o texto cobre o rosto.

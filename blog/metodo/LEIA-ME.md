# Imagens do blog Agência Colors (padrão desde 03/12/2026)

Use `gerador.py` em toda imagem de artigo. Exemplo completo: `exemplo_2026-12-03.py` (10 imagens).

## Padrão
- Tamanho lógico 1200x800 no corpo e 1200x675 na capa; renderiza em 2x (2400x1600 / 2400x1350), WebP qualidade 92.
- Fonte Inter instalada (a largura do texto é medida com a fonte real, então a quebra de linha é exata). Texto mínimo 28 px no tamanho lógico; o gerador avisa se passar disso ou da borda.
- Cara de infográfico, não de planilha: fundo com gradiente (off-white no corpo, grafite #262a33 na capa), cartões brancos com cantos de 22 a 28 px e sombra suave de verdade, ícones de traço em círculo laranja (#FF5A1F), números em destaque em laranja, poucos elementos por imagem, margens de 72 px.
- Capa: título curto grande à esquerda e um elemento visual central à direita (mockup de navegador ou loja com etiquetas de preço). Nada de tabela na capa.
- Rodapé discreto: ponto laranja + "Agência Colors" e a fonte dos dados à direita.

## Conferência antes de enviar
Abrir cada imagem em tamanho real: texto nítido, nada cortado, nada sobreposto (o gerador não detecta sobreposição entre elementos), contraste bom. Refazer o que não estiver no nível de uma peça de agência.

## No WordPress
- enviar_imagem com alt, título, legenda, descrição e nome_arquivo.
- No corpo use o arquivo original, não o tamanho reduzido: no bloco troque `"sizeSlug":"large"` por `"sizeSlug":"full"`, `size-large` por `size-full` e tire o sufixo `-1024x683` do src.

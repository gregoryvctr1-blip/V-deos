# Estudo das Artérias

Página para estudar a aorta e seus ramos (tórax, abdome, pelve, membros superior
e inferior). Feita só com HTML, CSS e JavaScript: não precisa instalar nada.

## Como abrir
Dê dois cliques em **`index.html`** e ele abre no navegador.
No VS Code, dá também para usar a extensão **Live Server**:
clique com o botão direito em `index.html` e escolha "Open with Live Server".

## Arquivos
| Arquivo      | O que tem                                              |
|--------------|--------------------------------------------------------|
| `index.html` | A estrutura da página (cabeçalho, mapa, abas)          |
| `style.css`  | O visual: cores (no topo, em `:root`), fontes, botões  |
| `app.js`     | O funcionamento: árvore, quiz, flashcards, trajeto...  |
| `dados.js`   | A lista de artérias. **Edite aqui** para corrigir/adicionar |

## Modos de estudo
- **Mapa:** toque num vaso do desenho para ver os ramos dele
- **Árvore:** todos os ramos em ordem, com dicas e busca
- **Quiz:** de onde sai, qual é ramo, de qual parte da aorta
- **Flashcards:** lembre os ramos e vire o cartão
- **Trajeto:** monte o caminho do sangue da aorta até a artéria
- **Escrever ramos:** de memória (aceita sem acento e abreviado)

O progresso fica salvo no navegador, e o que você erra volta mais vezes.

## Editando as artérias
Em `dados.js`, cada artéria é `A("Nome", "dica", [ ramos ])`.
Salve e recarregue a página (F5). Se aparecer "Erro no dados.js",
provavelmente falta uma vírgula, aspas ou colchete.

# Estudo das Artérias 🩸

Programa em Python para estudar a aorta e seus ramos (tórax, abdome, pelve,
membro superior e inferior), baseado no esquema do quadro branco.

## Como rodar
Só precisa do Python 3 (não precisa instalar nada):

```bash
python3 arterias.py
```

## Modos
1. **Ver a árvore** – mostra a árvore completa ou de uma parte (tronco celíaco, ilíaca interna...)
2. **De onde sai essa artéria?** – múltipla escolha
3. **Qual é ramo de...?** – múltipla escolha
4. **Escrever os ramos de memória** – aceita sem acento e abreviado (`gastrica esq`, `pancreaticoduodenal sup`)
5. **Montar o trajeto** – ordenar o caminho Aorta → ... → artéria
6. **Ascendente, arco, torácica ou abdominal?**
7. **Ordenar os ramos da aorta abdominal**
8. **Simulado** – mistura tudo
9. **Pontos fracos** – mostra o que você mais erra

O progresso fica salvo em `progresso.json`, e as perguntas que você erra aparecem mais vezes.

Para adicionar ou corrigir artérias, edite a árvore no começo de `arterias.py`
(cada artéria é `A("nome", "dica", [ramos])`).

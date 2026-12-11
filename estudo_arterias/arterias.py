#!/usr/bin/env python3
"""
Estudo das Artérias: aorta e seus ramos (tórax, abdome, pelve e membros)
=======================================================================

Baseado no esquema do quadro branco (aorta torácica, abdome, pelve,
membro superior e membro inferior).

Como usar:
    python3 arterias.py

Não precisa instalar nada: só Python 3.
O progresso (acertos/erros) fica salvo em "progresso.json", na mesma pasta.
"""

import json
import os
import random
import sys
import unicodedata

# ---------------------------------------------------------------------------
# 1. A ÁRVORE ARTERIAL
# Cada artéria é: (nome, observação, [ramos])
# A ordem dos ramos segue a ordem de origem (de proximal para distal).
# ---------------------------------------------------------------------------

def A(nome, nota="", ramos=None):
    return {"nome": nome, "nota": nota, "ramos": ramos or []}


MEMBRO_SUPERIOR = A(
    "Artéria subclávia", "Vai até a borda lateral da 1ª costela", [
        A("Artéria vertebral", "Sobe pelos forames transversos de C6-C1"),
        A("Artéria torácica interna", "Desce atrás das cartilagens costais", [
            A("Artérias intercostais anteriores"),
            A("Artéria musculofrênica"),
            A("Artéria epigástrica superior", "Anastomosa com a epigástrica inferior"),
        ]),
        A("Tronco tireocervical", "", [
            A("Artéria tireóidea inferior"),
            A("Artéria supraescapular"),
            A("Artéria cervical transversa"),
        ]),
        A("Tronco costocervical", "", [
            A("Artéria intercostal suprema"),
            A("Artéria cervical profunda"),
        ]),
        A("Artéria axilar", "Da 1ª costela até a borda inferior do redondo maior", [
            A("Artéria torácica superior"),
            A("Artéria toracoacromial"),
            A("Artéria torácica lateral"),
            A("Artéria subescapular", "", [
                A("Artéria circunflexa da escápula"),
                A("Artéria toracodorsal"),
            ]),
            A("Artéria circunflexa umeral anterior"),
            A("Artéria circunflexa umeral posterior"),
            A("Artéria braquial", "Começa na borda inferior do redondo maior", [
                A("Artéria braquial profunda"),
                A("Artéria colateral ulnar superior"),
                A("Artéria colateral ulnar inferior"),
                A("Artéria radial", "Forma principalmente o arco palmar profundo", [
                    A("Artéria recorrente radial"),
                    A("Arco palmar profundo"),
                ]),
                A("Artéria ulnar", "Forma principalmente o arco palmar superficial", [
                    A("Artéria recorrente ulnar"),
                    A("Artéria interóssea comum", "", [
                        A("Artéria interóssea anterior"),
                        A("Artéria interóssea posterior"),
                    ]),
                    A("Arco palmar superficial"),
                ]),
            ]),
        ]),
    ])

ILIACA_INTERNA = A(
    "Artéria ilíaca interna", "Irriga a pelve, períneo e região glútea", [
        A("Divisão posterior da ilíaca interna", "", [
            A("Artéria iliolombar"),
            A("Artéria sacral lateral"),
            A("Artéria glútea superior", "Sai pelo forame isquiático maior ACIMA do piriforme"),
        ]),
        A("Divisão anterior da ilíaca interna", "", [
            A("Artéria umbilical", "Parte distal vira o ligamento umbilical medial", [
                A("Artéria vesical superior"),
            ]),
            A("Artéria obturatória", "Sai pelo canal obturatório"),
            A("Artéria vesical inferior", "No homem (na mulher: artéria vaginal)"),
            A("Artéria uterina", "Na mulher; passa ACIMA do ureter ('água sob a ponte')"),
            A("Artéria retal média"),
            A("Artéria pudenda interna", "Sai pelo forame isquiático maior e entra no menor"),
            A("Artéria glútea inferior", "Sai pelo forame isquiático maior ABAIXO do piriforme"),
        ]),
    ])

MEMBRO_INFERIOR = A(
    "Artéria ilíaca externa", "Vira femoral ao passar sob o ligamento inguinal", [
        A("Artéria epigástrica inferior", "Limite do trígono inguinal (Hesselbach)"),
        A("Artéria circunflexa ilíaca profunda"),
        A("Artéria femoral", "Começa no ligamento inguinal; no trígono femoral", [
            A("Artéria epigástrica superficial"),
            A("Artéria circunflexa ilíaca superficial"),
            A("Artéria pudenda externa"),
            A("Artéria femoral profunda", "Principal irrigação da coxa", [
                A("Artéria circunflexa femoral medial", "Principal irrigação da cabeça do fêmur"),
                A("Artéria circunflexa femoral lateral"),
                A("Artérias perfurantes"),
            ]),
            A("Artéria descendente do joelho"),
            A("Artéria poplítea", "Começa no hiato dos adutores", [
                A("Artérias geniculares", "Superiores, média e inferiores"),
                A("Artéria tibial anterior", "Passa pela membrana interóssea", [
                    A("Artéria dorsal do pé", "Pulso palpável lateral ao tendão do extensor longo do hálux"),
                ]),
                A("Tronco tibiofibular", "", [
                    A("Artéria tibial posterior", "Pulso atrás do maléolo medial", [
                        A("Artéria plantar medial"),
                        A("Artéria plantar lateral"),
                    ]),
                    A("Artéria fibular"),
                ]),
            ]),
        ]),
    ])

AORTA = A(
    "Aorta", "Sai do ventrículo esquerdo", [
        # --- Aorta ascendente
        A("Artéria coronária direita", "Ramo da aorta ascendente"),
        A("Artéria coronária esquerda", "Ramo da aorta ascendente", [
            A("Artéria interventricular anterior (descendente anterior)"),
            A("Artéria circunflexa"),
        ]),
        # --- Arco da aorta
        A("Tronco braquiocefálico", "1º ramo do arco da aorta (só existe à direita)", [
            A("Artéria carótida comum direita"),
            A("Artéria subclávia direita"),
        ]),
        A("Artéria carótida comum esquerda", "2º ramo do arco; bifurca em C4", [
            A("Artéria carótida interna", "Sem ramos no pescoço"),
            A("Artéria carótida externa", "", [
                A("Artéria tireóidea superior"),
                A("Artéria lingual"),
                A("Artéria facial"),
                A("Artéria occipital"),
                A("Artéria auricular posterior"),
                A("Artéria faríngea ascendente"),
                A("Artéria maxilar", "Ramo terminal"),
                A("Artéria temporal superficial", "Ramo terminal"),
            ]),
        ]),
        dict(MEMBRO_SUPERIOR, nome="Artéria subclávia esquerda",
             nota="3º ramo do arco; " + MEMBRO_SUPERIOR["nota"]),
        # --- Aorta torácica (descendente)
        A("Artérias brônquicas", "Ramos da aorta torácica"),
        A("Artérias esofágicas", "Ramos da aorta torácica"),
        A("Artérias intercostais posteriores", "Ramos da aorta torácica (3º ao 11º espaço)"),
        A("Artérias frênicas superiores", "Ramos da aorta torácica"),
        # --- Aorta abdominal (passa pelo hiato aórtico em T12)
        A("Artérias frênicas inferiores", "1º ramo da aorta abdominal", [
            A("Artéria suprarrenal superior"),
        ]),
        A("Tronco celíaco", "Ímpar, em T12; irriga o intestino anterior", [
            A("Artéria gástrica esquerda", "", [
                A("Ramos esofágicos"),
            ]),
            A("Artéria hepática comum", "", [
                A("Artéria hepática própria", "", [
                    A("Artéria gástrica direita"),
                    A("Artéria hepática direita", "", [
                        A("Artéria cística", "Irriga a vesícula biliar"),
                    ]),
                    A("Artéria hepática esquerda"),
                ]),
                A("Artéria gastroduodenal", "Passa atrás do duodeno", [
                    A("Artéria supraduodenal"),
                    A("Artéria pancreaticoduodenal superior", "Ramos anterior e posterior"),
                    A("Artéria gastromental direita (gastroepiploica direita)"),
                ]),
            ]),
            A("Artéria esplênica", "Trajeto tortuoso pela borda superior do pâncreas", [
                A("Ramos pancreáticos", "Inclui a pancreática magna e a dorsal"),
                A("Artérias gástricas curtas"),
                A("Artéria gastromental esquerda (gastroepiploica esquerda)"),
                A("Ramos esplênicos"),
            ]),
        ]),
        A("Artéria mesentérica superior", "Ímpar, em L1; irriga o intestino médio", [
            A("Artéria pancreaticoduodenal inferior", "Ramos anterior e posterior"),
            A("Artérias jejunais e ileais"),
            A("Artéria cólica média"),
            A("Artéria cólica direita"),
            A("Artéria ileocólica", "", [
                A("Artéria apendicular"),
            ]),
        ]),
        A("Artérias suprarrenais médias", "Par"),
        A("Artérias renais", "Par, em L1-L2; a direita passa atrás da veia cava inferior", [
            A("Artéria suprarrenal inferior"),
        ]),
        A("Artérias gonadais (testiculares / ováricas)", "Par, em L2"),
        A("Artéria mesentérica inferior", "Ímpar, em L3; irriga o intestino posterior", [
            A("Artéria cólica esquerda"),
            A("Artérias sigmóideas"),
            A("Artéria retal superior", "Ramo terminal"),
        ]),
        A("Artérias lombares", "4 pares"),
        A("Artéria sacral mediana", "Ímpar, continuação da aorta"),
        A("Artérias ilíacas comuns", "Bifurcação da aorta em L4", [
            ILIACA_INTERNA,
            MEMBRO_INFERIOR,
        ]),
    ])

# Agrupamento do tronco principal da aorta por segmento (para o quiz).
SEGMENTOS_AORTA = {
    "Aorta ascendente": ["Artéria coronária direita", "Artéria coronária esquerda"],
    "Arco da aorta": ["Tronco braquiocefálico", "Artéria carótida comum esquerda",
                      "Artéria subclávia esquerda"],
    "Aorta torácica": ["Artérias brônquicas", "Artérias esofágicas",
                       "Artérias intercostais posteriores", "Artérias frênicas superiores"],
    "Aorta abdominal": ["Artérias frênicas inferiores", "Tronco celíaco",
                        "Artéria mesentérica superior", "Artérias suprarrenais médias",
                        "Artérias renais", "Artérias gonadais (testiculares / ováricas)",
                        "Artéria mesentérica inferior", "Artérias lombares",
                        "Artéria sacral mediana", "Artérias ilíacas comuns"],
}

# ---------------------------------------------------------------------------
# 2. FUNÇÕES AUXILIARES
# ---------------------------------------------------------------------------

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_PROGRESSO = os.path.join(PASTA, "progresso.json")

USA_COR = sys.stdout.isatty() and os.name != "nt" or os.environ.get("WT_SESSION")
def cor(txt, c):
    if not USA_COR:
        return txt
    codigos = {"verde": "32", "vermelho": "31", "amarelo": "33", "azul": "36", "negrito": "1"}
    return f"\033[{codigos[c]}m{txt}\033[0m"


def todos_nos(no=AORTA, pai=None, caminho=()):
    """Percorre a árvore devolvendo (nó, pai, caminho_até_o_nó)."""
    caminho = caminho + (no["nome"],)
    yield no, pai, caminho
    for r in no["ramos"]:
        yield from todos_nos(r, no, caminho)


def normalizar(txt):
    """Tira acentos, maiúsculas e palavras comuns, para comparar respostas digitadas."""
    txt = unicodedata.normalize("NFD", txt.lower())
    txt = "".join(c for c in txt if unicodedata.category(c) != "Mn")
    for lixo in ("arterias", "arteria", "art.", "art ", "a. ", "ramos", "ramo"):
        txt = txt.replace(lixo, " ")
    txt = txt.replace("(", " ").replace(")", " ").replace("/", " ")
    return " ".join(txt.split())


def resposta_bate(digitado, correto):
    """Aceita sem acento, sem 'artéria' e com palavras abreviadas (mín. 3 letras: esq, dir, sup, inf...).
    Ex.: 'gastrica esq' == 'Artéria gástrica esquerda'."""
    palavras_d = normalizar(digitado).split()
    if not palavras_d:
        return False
    # Nomes alternativos: "gastromental direita (gastroepiploica direita)"
    alternativas = [correto] + correto.replace(")", "").split("(")[1:]
    for alt in alternativas:
        palavras_c = [p for p in normalizar(alt.split("(")[0]).split()
                      if p not in ("da", "de", "do", "dos", "das", "e")]
        if len(palavras_d) == len(palavras_c) and all(
                c.startswith(d) and (len(d) >= 3 or d == c)
                for d, c in zip(palavras_d, palavras_c)):
            return True
    return False


def carregar_progresso():
    try:
        with open(ARQ_PROGRESSO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def salvar_progresso(p):
    with open(ARQ_PROGRESSO, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)


def registrar(prog, chave, acertou):
    item = prog.setdefault(chave, {"acertos": 0, "erros": 0})
    item["acertos" if acertou else "erros"] += 1


def peso(prog, chave):
    """Quanto mais erros (e menos acertos), mais a pergunta aparece."""
    item = prog.get(chave, {"acertos": 0, "erros": 0})
    return 1 + 3 * item["erros"] - min(item["acertos"], 3) * 0.25


def escolher(perguntas, prog, n):
    """Sorteia n perguntas, priorizando as que a pessoa mais erra."""
    perguntas = list(perguntas)
    escolhidas = []
    while perguntas and len(escolhidas) < n:
        p = random.choices(perguntas, weights=[max(peso(prog, q["chave"]), 0.2) for q in perguntas])[0]
        perguntas.remove(p)
        escolhidas.append(p)
    return escolhidas


def perguntar_int(msg, minimo, maximo):
    while True:
        r = input(msg).strip()
        if r.isdigit() and minimo <= int(r) <= maximo:
            return int(r)
        print(f"Digite um número de {minimo} a {maximo}.")


def multipla_escolha(enunciado, correta, distratores):
    opcoes = [correta] + random.sample(distratores, min(3, len(distratores)))
    random.shuffle(opcoes)
    print("\n" + cor(enunciado, "negrito"))
    for i, o in enumerate(opcoes, 1):
        print(f"  {i}) {o}")
    r = perguntar_int("Sua resposta: ", 1, len(opcoes))
    return opcoes[r - 1] == correta


# ---------------------------------------------------------------------------
# 3. MODOS DE ESTUDO
# ---------------------------------------------------------------------------

def mostrar_arvore(no=AORTA, prefixo="", ultimo=True, raiz=True):
    if raiz:
        print(cor(no["nome"], "negrito") + (f"  — {no['nota']}" if no["nota"] else ""))
    else:
        galho = "└── " if ultimo else "├── "
        nota = cor(f"  ({no['nota']})", "amarelo") if no["nota"] else ""
        print(prefixo + galho + no["nome"] + nota)
        prefixo += "    " if ultimo else "│   "
    for i, r in enumerate(no["ramos"]):
        mostrar_arvore(r, prefixo, i == len(no["ramos"]) - 1, False)


def modo_arvore():
    print("\nDe qual parte você quer ver a árvore?")
    opcoes = [("Tudo (é grande!)", AORTA)]
    nomes = ["Tronco celíaco", "Artéria mesentérica superior", "Artéria mesentérica inferior",
             "Artéria subclávia esquerda", "Artéria carótida externa",
             "Artéria ilíaca interna", "Artéria ilíaca externa"]
    for no, _, _ in todos_nos():
        if no["nome"] in nomes:
            opcoes.append((no["nome"], no))
    for i, (nome, _) in enumerate(opcoes, 1):
        print(f"  {i}) {nome}")
    escolha = perguntar_int("Escolha: ", 1, len(opcoes))
    print()
    mostrar_arvore(opcoes[escolha - 1][1])
    input("\n[Enter para voltar]")


def gerar_perguntas_origem():
    """'De onde sai a artéria X?'"""
    perguntas = []
    for no, pai, _ in todos_nos():
        if pai is None:
            continue
        nome_pai = pai["nome"]
        if pai is AORTA:
            nome_pai = next(seg for seg, lista in SEGMENTOS_AORTA.items() if no["nome"] in lista)
        perguntas.append({"chave": "origem:" + no["nome"], "art": no, "resposta": nome_pai})
    return perguntas


def modo_origem(prog, n=10):
    perguntas = gerar_perguntas_origem()
    possiveis_pais = sorted({p["resposta"] for p in perguntas})
    acertos = 0
    for q in escolher(perguntas, prog, n):
        distratores = [x for x in possiveis_pais if x != q["resposta"]]
        ok = multipla_escolha(f"De onde se origina: {q['art']['nome']}?", q["resposta"], distratores)
        acertos += ok
        registrar(prog, q["chave"], ok)
        feedback(ok, q["resposta"], q["art"]["nota"])
    return acertos, n


def feedback(ok, resposta, nota=""):
    if ok:
        print(cor("✔ Certo!", "verde"))
    else:
        print(cor(f"✘ Errado. Resposta: {resposta}", "vermelho"))
    if nota:
        print(cor(f"  Dica: {nota}", "amarelo"))


def modo_e_ramo(prog, n=10):
    """'Qual destas é ramo de X?'"""
    pais = [(no, pai) for no, pai, _ in todos_nos() if len(no["ramos"]) >= 2 and no is not AORTA]
    todos_nomes = [no["nome"] for no, _, _ in todos_nos()]
    perguntas = [{"chave": "ramo:" + p["nome"], "pai": p} for p, _ in pais]
    acertos = 0
    for q in escolher(perguntas, prog, n):
        pai = q["pai"]
        filhos = [r["nome"] for r in pai["ramos"]]
        correta = random.choice(filhos)
        proibidos = set(filhos) | {pai["nome"]}
        distratores = [x for x in todos_nomes if x not in proibidos]
        ok = multipla_escolha(f"Qual destas é ramo DIRETO de: {pai['nome']}?", correta, distratores)
        acertos += ok
        registrar(prog, q["chave"], ok)
        feedback(ok, correta)
        print("  Ramos de " + pai["nome"] + ": " + "; ".join(filhos))
    return acertos, n


def modo_listar_ramos(prog, n=5):
    """A pessoa digita todos os ramos de uma artéria, de memória."""
    pais = [no for no, _, _ in todos_nos() if len(no["ramos"]) >= 2 and no is not AORTA]
    perguntas = [{"chave": "listar:" + p["nome"], "pai": p} for p in pais]
    total_ok = 0
    for q in escolher(perguntas, prog, n):
        pai = q["pai"]
        filhos = [r["nome"] for r in pai["ramos"]]
        print("\n" + cor(f"Escreva os {len(filhos)} ramos de: {pai['nome']}", "negrito"))
        print("(um por linha; linha vazia para terminar; pode escrever sem 'artéria' e sem acento)")
        digitados = []
        while True:
            r = input("> ").strip()
            if not r:
                break
            digitados.append(r)
        achados = [f for f in filhos if any(resposta_bate(d, f) for d in digitados)]
        faltaram = [f for f in filhos if f not in achados]
        ok = not faltaram
        total_ok += ok
        registrar(prog, q["chave"], ok)
        print(cor(f"Você lembrou {len(achados)} de {len(filhos)}.", "verde" if ok else "amarelo"))
        for f in filhos:
            marca = cor("✔", "verde") if f in achados else cor("✘", "vermelho")
            print(f"  {marca} {f}")
    return total_ok, n


def modo_trajeto(prog, n=5):
    """Monta o caminho do sangue: da aorta até a artéria pedida."""
    candidatos = [(no, cam) for no, _, cam in todos_nos() if len(cam) >= 4]
    perguntas = [{"chave": "trajeto:" + no["nome"], "no": no, "cam": cam} for no, cam in candidatos]
    acertos = 0
    for q in escolher(perguntas, prog, n):
        cam = list(q["cam"])
        print("\n" + cor(f"Coloque na ordem o trajeto desde a Aorta até: {cam[-1]}", "negrito"))
        meio = cam[1:-1]
        embaralhado = meio[:]
        while len(meio) > 1 and embaralhado == meio:
            random.shuffle(embaralhado)
        for i, x in enumerate(embaralhado, 1):
            print(f"  {i}) {x}")
        r = input("Digite a ordem dos números separados por espaço (ex.: 2 1 3): ").split()
        try:
            ordem = [embaralhado[int(x) - 1] for x in r]
        except (ValueError, IndexError):
            ordem = []
        ok = ordem == meio
        acertos += ok
        registrar(prog, q["chave"], ok)
        feedback(ok, " → ".join(cam))
        if ok:
            print("  " + " → ".join(cam))
    return acertos, n


def modo_segmento(prog, n=10):
    """'De qual segmento da aorta sai X?' (ascendente, arco, torácica, abdominal)"""
    perguntas = [{"chave": "segmento:" + art, "art": art, "seg": seg}
                 for seg, lista in SEGMENTOS_AORTA.items() for art in lista]
    segmentos = list(SEGMENTOS_AORTA)
    acertos = 0
    for q in escolher(perguntas, prog, n):
        print("\n" + cor(f"De qual parte da aorta sai: {q['art']}?", "negrito"))
        for i, s in enumerate(segmentos, 1):
            print(f"  {i}) {s}")
        r = perguntar_int("Sua resposta: ", 1, len(segmentos))
        ok = segmentos[r - 1] == q["seg"]
        acertos += ok
        registrar(prog, q["chave"], ok)
        nota = next(no["nota"] for no, _, _ in todos_nos() if no["nome"] == q["art"])
        feedback(ok, q["seg"], nota)
    return acertos, n


def modo_ordem_aorta(prog):
    """Ordenar os ramos da aorta abdominal de cima para baixo."""
    certa = SEGMENTOS_AORTA["Aorta abdominal"]
    embaralhado = certa[:]
    random.shuffle(embaralhado)
    print("\n" + cor("Coloque os ramos da AORTA ABDOMINAL na ordem (de cima para baixo):", "negrito"))
    for i, x in enumerate(embaralhado, 1):
        print(f"  {i}) {x}")
    r = input("Ordem (números separados por espaço): ").split()
    try:
        ordem = [embaralhado[int(x) - 1] for x in r]
    except (ValueError, IndexError):
        ordem = []
    certos = sum(a == b for a, b in zip(ordem, certa))
    ok = ordem == certa
    registrar(prog, "ordem:aorta abdominal", ok)
    print(cor(f"Posições certas: {certos} de {len(certa)}", "verde" if ok else "amarelo"))
    for i, x in enumerate(certa, 1):
        print(f"  {i}. {x}")
    return int(ok), 1


def modo_pontos_fracos(prog):
    ruins = sorted(((v["erros"], v["acertos"], k) for k, v in prog.items() if v["erros"]),
                   reverse=True)[:15]
    if not ruins:
        print("\nNenhum erro registrado ainda. Faça alguns quizzes!")
    else:
        print("\n" + cor("Itens que você mais erra:", "negrito"))
        for erros, acertos, chave in ruins:
            tipo, nome = chave.split(":", 1)
            print(f"  {erros} erro(s) / {acertos} acerto(s)  [{tipo}] {nome}")
    if prog and input("\nZerar o progresso? (s/N) ").strip().lower() == "s":
        prog.clear()
        print("Progresso zerado.")
    input("[Enter para voltar]")


def modo_simulado(prog):
    """Mistura de tudo."""
    total_a = total_n = 0
    for modo in (lambda: modo_segmento(prog, 3), lambda: modo_origem(prog, 5),
                 lambda: modo_e_ramo(prog, 4), lambda: modo_trajeto(prog, 2),
                 lambda: modo_listar_ramos(prog, 2)):
        a, n = modo()
        total_a += a
        total_n += n
    return total_a, total_n


# ---------------------------------------------------------------------------
# 4. MENU
# ---------------------------------------------------------------------------

def main():
    prog = carregar_progresso()
    menu = [
        ("Ver a árvore das artérias (estudar)", None),
        ("Quiz: de onde sai essa artéria?", modo_origem),
        ("Quiz: qual é ramo de...?", modo_e_ramo),
        ("Escrever todos os ramos de memória", modo_listar_ramos),
        ("Montar o trajeto (Aorta → ... → artéria)", modo_trajeto),
        ("Quiz: ascendente, arco, torácica ou abdominal?", modo_segmento),
        ("Ordenar os ramos da aorta abdominal", modo_ordem_aorta),
        ("Simulado (mistura tudo)", modo_simulado),
        ("Meus pontos fracos", None),
        ("Sair", None),
    ]
    while True:
        print("\n" + cor("=" * 50, "azul"))
        print(cor("   ESTUDO DAS ARTÉRIAS — Aorta e seus ramos", "negrito"))
        print(cor("=" * 50, "azul"))
        for i, (nome, _) in enumerate(menu, 1):
            print(f"  {i}) {nome}")
        escolha = perguntar_int("\nEscolha uma opção: ", 1, len(menu))
        nome, func = menu[escolha - 1]
        if nome == "Sair":
            print("Bons estudos! 🩸")
            break
        if nome.startswith("Ver a árvore"):
            modo_arvore()
            continue
        if nome == "Meus pontos fracos":
            modo_pontos_fracos(prog)
            salvar_progresso(prog)
            continue
        acertos, total = func(prog)
        salvar_progresso(prog)
        pct = 100 * acertos / total if total else 0
        print("\n" + cor(f"Resultado: {acertos}/{total} ({pct:.0f}%)", "negrito"))
        if pct == 100:
            print("Perfeito! 🎉")
        elif pct >= 70:
            print("Muito bem! Continue revisando os erros.")
        else:
            print("Revise a árvore (opção 1) e tente de novo. As que você errou vão aparecer mais.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAté mais!")

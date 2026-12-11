// ============================================================
// DADOS: a árvore das artérias
// ------------------------------------------------------------
// Cada artéria é:  A("Nome", "dica (opcional)", [ ramos ])
// Os ramos ficam na ordem em que saem (de proximal para distal).
//
// Para adicionar uma artéria: copie uma linha A(...) parecida,
// cole dentro dos [ ] da artéria de onde ela sai e salve.
// Depois é só recarregar a página no navegador.
// Cuidado com as vírgulas entre os itens!
// ============================================================

function A(nome, nota = "", ramos = []) {
  return { nome, nota, ramos };
}

const ARVORE =
A("Aorta", "Sai do ventrículo esquerdo", [
  A("Artéria coronária direita", "Ramo da aorta ascendente"),
  A("Artéria coronária esquerda", "Ramo da aorta ascendente", [
    A("Artéria interventricular anterior (descendente anterior)"),
    A("Artéria circunflexa"),
  ]),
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
  A("Artéria subclávia esquerda", "3º ramo do arco; Vai até a borda lateral da 1ª costela", [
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
  ]),
  A("Artérias brônquicas", "Ramos da aorta torácica"),
  A("Artérias esofágicas", "Ramos da aorta torácica"),
  A("Artérias intercostais posteriores", "Ramos da aorta torácica (3º ao 11º espaço)"),
  A("Artérias frênicas superiores", "Ramos da aorta torácica"),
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
    A("Artéria ilíaca interna", "Irriga a pelve, períneo e região glútea", [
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
    ]),
    A("Artéria ilíaca externa", "Vira femoral ao passar sob o ligamento inguinal", [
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
    ]),
  ]),
]);

// De qual parte da aorta sai cada ramo direto dela (usado no quiz).
// Se adicionar um ramo direto da aorta, coloque o nome aqui também.
const SEGMENTOS_AORTA = {
  "Aorta ascendente": [
    "Artéria coronária direita",
    "Artéria coronária esquerda",
  ],
  "Arco da aorta": [
    "Tronco braquiocefálico",
    "Artéria carótida comum esquerda",
    "Artéria subclávia esquerda",
  ],
  "Aorta torácica": [
    "Artérias brônquicas",
    "Artérias esofágicas",
    "Artérias intercostais posteriores",
    "Artérias frênicas superiores",
  ],
  "Aorta abdominal": [
    "Artérias frênicas inferiores",
    "Tronco celíaco",
    "Artéria mesentérica superior",
    "Artérias suprarrenais médias",
    "Artérias renais",
    "Artérias gonadais (testiculares / ováricas)",
    "Artéria mesentérica inferior",
    "Artérias lombares",
    "Artéria sacral mediana",
    "Artérias ilíacas comuns",
  ],
};

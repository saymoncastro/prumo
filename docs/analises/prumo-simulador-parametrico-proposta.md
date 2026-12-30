# PRUMO — Simulador paramétrico de ofertas: proposta conceitual

> **Situação:** proposta de 30/12/2026. Não é a visão vigente, não é especificação e não altera motor nem interface. Se divergir da [visão de produto](../produto/visao-prumo.md), vale a visão.
> **Base de conhecimento:** [parâmetros de oferta](../dominio/parametros-de-oferta.md) e [trajetória e coortes](../dominio/trajetoria-e-coortes.md).
> **Números reproduzíveis:** [script de exemplos](../dominio/evidencias/2026-12-30/simular_coortes_exemplos.py) e [resultado](../dominio/evidencias/2026-12-30/resultado-coortes-exemplos.txt). O script é demonstração, não o motor do produto.

## 1. Em uma página

A proposta é tratar toda decisão de oferta como uma mesma operação sobre uma mesma entidade: uma **oferta descrita por parâmetros**, projetada por **coortes de ingresso**, com cada parâmetro acompanhado da sua **origem**.

- **Uma entidade, três portas de entrada.** Oferta genérica (só parâmetros), oferta de catálogo (parâmetros preenchidos pelo CNCT ou pelo CNCST) e oferta existente (parâmetros preenchidos pelo histórico do campus). Depois de preenchida, o cálculo é um só.
- **Três origens, sempre visíveis.** Homologado, estimado ou informado. O simulador funciona com qualquer combinação e diz qual usou.
- **Três dimensões de decisão, um modelo.** Expansão (abrir, ampliar), eficiência (ocupar, reter, concluir) e capacidade (docentes, espaços) são parâmetros diferentes do mesmo modelo de coortes. Por isso podem ser comparadas na mesma tela.
- **A medida de comparação é a matrícula total por aluno-ano, não o peso.**
- **Matriz e PNP em colunas separadas.** Matrícula total e valor de referência de um lado; matrícula equivalente, relação aluno-professor, percentuais legais e eficiência do outro.

Isso não cria uma capacidade nova na visão. A visão já prevê decisão "no nível da oferta": pausar, ampliar, reduzir, reorganizar, agir sobre permanência ou sobre ocupação. A proposta dá a essa capacidade um modelo de dados e três acréscimos: a oferta sem curso, o preenchimento por catálogo e a origem por parâmetro.

## 2. A oferta e a origem de cada parâmetro

### 2.1. Três origens

| Origem | O que é | Como aparece |
|---|---|---|
| **Homologado** | Valor de fonte oficial do exercício ou da edição correspondente: portaria, catálogo nacional, cadastro da Comissão | Como fato, com a fonte e a vigência |
| **Estimado** | Valor derivado: do catálogo por regra, do cadastro público não homologado ou do histórico da PNP | Como estimativa, com o método e a aderência medida |
| **Informado** | Premissa do gestor para aquele cenário | Como premissa, com autor e data |

Regra de exibição: um resultado herda a origem mais fraca dos parâmetros que o compõem. Matrícula total calculada com peso estimado é estimada.

### 2.2. O que cada origem consegue fornecer hoje

| Parâmetro | Homologado | Estimado | Informado |
|---|---|---|---|
| Tipo de curso, forma, modalidade | — | — | Sempre: é a decisão |
| Peso do curso | Regra fixa por tipo (licenciatura, Proeja, FIC, stricto sensu): **disponível**. Peso por curso no cadastro da Comissão: **indisponível** | Cadastro público C6; ou critério de referência sobre o catálogo (95% de aderência nos técnicos, 82% a 87% nos tecnólogos) | Bacharelado, especialização, curso fora do catálogo |
| Bônus agropecuária | Cadastro da Comissão: **indisponível** | Marcação do cadastro público C6 | Sim |
| Carga horária reconhecida | Carga mínima do CNCT e do CNCST: **disponível**. Demais tipos: norma de origem, conforme os [parâmetros de oferta](../dominio/parametros-de-oferta.md) | Cadastro público C6 | Sim |
| Fator de modalidade | Portaria nº 243/2026: **disponível** | — | Variante de cenário (prática de 2026) |
| Regra de retidos e limite | Portaria nº 243/2026: **disponível** | Exceção de FIC, observada | — |
| Duração | — | — | Projeto do curso |
| Vagas, periodicidade, início | — | — | Sempre: é a decisão |
| Ocupação | — | PNP, por curso e campus, 2017–2025 | Sim |
| Evasão | — | PNP, evasão anual por curso e campus, convertida pelo modelo | Sim |
| Conclusão no prazo, retenção, tempo adicional | — | Só com microdados da PNP ou sistema acadêmico: **ainda não** | Sim |
| Valor da matrícula total | Do exercício já fechado (R$ 1.220,40 em 2026, pela planilha do Ifes) | — | Exercícios futuros: cenário da Rede |
| Fator de esforço de curso (PNP) | Portaria Setec nº 146/2021, Anexo II | Coluna do cadastro público C6 | Sim |

O cadastro público C6 fica como **estimado**, não homologado. Os pesos do Ifes 2026 coincidem com ele nas 72 combinações de curso e tipo que puderam ser comparadas. Isso não autoriza estender a coincidência às 49 especializações do Ifes sem par, nem a cursos de outras instituições, nem a outro exercício.

### 2.3. Três portas de entrada

| Porta | O gestor informa | O sistema preenche | Origem do que foi preenchido |
|---|---|---|---|
| **Genérica** | Tipo, ambientes especializados ou peso, carga, duração, vagas | Peso pela regra do tipo ou pelo critério de referência | Homologado nos tipos de peso fixo; estimado ou informado nos demais |
| **Catálogo** | Curso do CNCT ou do CNCST, forma, duração, vagas | Eixo, área, carga mínima, ambientes, peso, agro | Carga: homologado. Peso e agro: estimado, até haver cadastro da Comissão |
| **Existente** | Curso e campus | Tudo acima, mais ocupação e evasão do histórico | Histórico: estimado |

Trajetória em oferta nova: emprestada de oferta equivalente (mesmo tipo e forma, no campus ou na Rede), com a faixa entre campi à vista.

## 3. O que o simulador mostra

| Saída | Como se calcula | Critério | Natureza |
|---|---|---|---|
| Peso do curso | Regra, cadastro ou premissa | Matriz | Conforme a origem |
| Intensidade anual | Carga reconhecida ÷ (duração × 800 h) | Matriz | Derivada |
| **Matrícula total por aluno-ano** | Intensidade × peso × bônus agro | Matriz | Derivada |
| Evolução por período | Coortes: ingressantes, em fluxo, retidos, concluintes, evadidos | Comum | Projeção |
| Tempo até o regime pleno | Primeiro ano-base com todas as coortes em andamento, e o exercício que o lê | Matriz | Derivada |
| Matrícula total por ano-base | Regra por ciclo, com retido a 25% por três anos | Matriz | Projeção |
| Valor de referência de Funcionamento | Matrícula total × valor do exercício × fator de modalidade | Matriz | Estimativa condicional: Rede e preço mantidos; nunca receita do campus |
| Matrícula equivalente | Matrículas atendidas × FECH × FEC | PNP | Projeção |
| Efeito na relação aluno-professor | Variação da matrícula equivalente presencial; docentes que ela comporta à razão de 20 | PNP | Projeção; a relação da matriz não é reconstruível por campus |
| Efeito nos percentuais legais | Matrícula equivalente da oferta somada ao numerador e ao denominador do campus e da instituição | PNP | Projeção |
| Desfecho do ciclo e eficiência | Conclusão ÷ (conclusão + evasão) da oferta | PNP | Projeção; efeito institucional em reais não estimado |
| Capacidade exigida | Turmas em andamento, horas de aula por semana, docentes pela carga média informada | Capacidade | Projeção sobre premissa |

Efeitos de ocupação, evasão e retenção não são saídas separadas: são o mesmo quadro recalculado com outro parâmetro, lado a lado com a partida.

## 4. Exemplos comparativos

Todos ao preço de 2026, presencial, salvo indicação. Refazem-se com o script.

### 4.1. Comparar ofertas pela medida certa (E1)

Regime pleno, sem evasão, ocupação integral.

| Oferta | Peso | Intensidade anual | Matrícula total por aluno-ano | Referência por aluno-ano |
|---|---|---|---|---|
| Técnico integrado, 3.200 h, 3 anos | 2,50 | 1,33 | **3,33** | R$ 4.064 |
| Licenciatura, 3.200 h, 4 anos | 2,50 | 1,00 | **2,50** | R$ 3.049 |
| Bacharelado, 3.600 h, 5 anos | 2,50 | 0,90 | **2,25** | R$ 2.744 |
| Técnico subsequente, 1.200 h, 1,5 ano | 1,50 | 1,00 | **1,50** | R$ 1.828 |
| Tecnólogo, 2.400 h, 3 anos | 1,50 | 1,00 | **1,50** | R$ 1.829 |
| Mestrado, 360 h, 2 anos | 3,75 | 0,225 | **0,84** | R$ 1.028 |
| Especialização, 360 h, 1 ano | 1,50 | 0,45 | **0,67** | R$ 822 |

Ordenar por peso põe o mestrado em primeiro. Ordenar por matrícula total por aluno-ano o põe em penúltimo. Na PNP a ordem é outra ainda: cada um desses alunos vale cerca de uma matrícula equivalente, com pequena variação pelo fator de esforço.

Cuidado de leitura: "por aluno-ano" é por presença média. Por matrícula atendida da PNP, o subsequente de três semestres com ingresso semestral dá 1,12, porque quatro coortes tocam o mesmo ano.

### 4.2. Rampa de uma oferta nova (E2)

Técnico subsequente, dois ambientes especializados (peso 1,5), 1.200 horas, três semestres, 40 ingressantes por semestre, início em 2027/1, sem evasão.

| Ano-base | Exercício que o lê | Matrículas atendidas | Matrícula total | Referência | Turmas | Docentes |
|---|---|---|---|---|---|---|
| 2027 | 2029 | 80 | 90,2 | R$ 110 mil | 2 | 3,3 |
| 2028 | 2030 | 160 | 179,7 | R$ 219 mil | 3 | 5,0 |
| 2029 | 2031 | 160 | 179,9 | R$ 220 mil | 3 | 5,0 |

O regime pleno chega no segundo ano letivo e no quarto ano orçamentário. Os docentes são necessários desde 2027; a referência plena só aparece em 2030. A carga de 12 horas de aula por docente por semana é premissa.

### 4.3. Ampliar ou melhorar (E3)

Oferta existente, mesma do exemplo anterior, com partida da ordem dos valores da Rede: ocupação 0,83, evasão de 16% por semestre, 60% de conclusão no prazo.

| Cenário | Matrícula total | Referência | Concluintes por ano | Eficiência do ciclo | Docentes |
|---|---|---|---|---|---|
| Partida | 138,8 | R$ 169 mil | 37 | 54,2% | 5,0 |
| A. Mais 20 vagas por semestre, segunda turma | +50,0% | +R$ 85 mil | 55 | 54,2% | 10,0 |
| B. Ocupação de 0,83 para 0,95 | +14,5% | +R$ 24 mil | 42 | 54,2% | 5,0 |
| C. Evasão semestral de 16% para 10% | +4,8% | +R$ 8 mil | 45 | 67,3% | 5,0 |
| D. Conclusão no prazo de 60% para 80% | −1,8% | −R$ 3 mil | 38 | 56,8% | 5,0 |
| B, C e D juntas | +17,5% | +R$ 30 mil | 54 | 70,2% | 5,0 |

Com a partida calibrada ao técnico concomitante e subsequente do Ifes ([trajetória e coortes](../dominio/trajetoria-e-coortes.md), § 9.2), a ordem se mantém e a ocupação rende menos, porque já é de 0,93: as três melhorias juntas dão +8,7% de matrícula total, 49 concluintes contra 51 da expansão e 16 pontos de eficiência.

A resposta à pergunta "ampliar ou melhorar" depende do que se quer mover. Para matrícula total, ampliar rende mais e custa cinco docentes. Para concluintes e eficiência, melhorar rende quase o mesmo sem docente novo. Reduzir a retenção não rende receita de referência; libera capacidade.

### 4.4. O retido em cada medida (E4)

Uma coorte de 100 ingressantes em 2027/1, técnico subsequente de três semestres, peso 1,5.

| Ano | Matrículas atendidas | Em fluxo | Retidos | Matrícula total | Matrícula equivalente |
|---|---|---|---|---|---|
| 2027 | 100,0 | 100,0 | — | 150,1 | 100,0 |
| 2028 (o ciclo termina em junho) | 81,0 | 81,0 | — | 60,5 | 81,0 |
| 2029 | 16,0 | — | 16,0 | 6,0 | 16,0 |
| 2030 | 4,9 | — | 4,9 | 1,8 | 4,9 |
| 2031 | 1,5 | — | 1,5 | 0,6 | 1,5 |
| 2032 (fora do limite) | 0,4 | — | 0,4 | 0 | 0,4 |

Em 2029, dezesseis retidos rendem 6,0 de matrícula total (um quarto de 16 × 1,5) e contam 16 na matrícula equivalente que alimenta a relação aluno-professor e os percentuais.

### 4.5. Modalidade (E5)

A oferta do exemplo 4.2 em regime pleno: 179,7 de matrícula total nas três modalidades. Referência de R$ 219 mil presencial, R$ 175 mil em EaD com recursos próprios e R$ 55 mil em EaD com financiamento externo. A oferta a distância não entra na relação aluno-professor presencial.

## 5. Interface conceitual

Quatro telas, descritas como esboço. Rótulos e disposição são ilustrativos.

### 5.1. Descrever a oferta

```text
┌─ Nova oferta ───────────────────────────────────────────────────────────────┐
│  Partir de:  (•) Parâmetros   ( ) Curso do catálogo   ( ) Oferta existente  │
│                                                                             │
│  Tipo de curso        [ Técnico subsequente        ▾ ]                      │
│  Modalidade           [ Presencial ▾ ]   Financiamento [ Próprio ▾ ]        │
│  Ambientes exigidos   [ 2 ▾ ]            Agropecuária [ ]   Proeja [ ]      │
│                                                                             │
│  Peso do curso        1,50   ◆ estimado   critério de referência, 2 ambientes│
│  Carga reconhecida    1.200 h ● homologado CNCT, 4ª ed., lido em 30/12/2026 │
│  Carga do curso       [ 1.200 ] h   ○ informado                             │
│  Duração              [ 3 ] semestres   ○ informado                         │
│                                                                             │
│  Vagas por ingresso   [ 40 ]   Ingresso [ semestral ▾ ]   Início [ 2027/1 ] │
│                                                                             │
│  ● homologado   ◆ estimado   ○ informado                                    │
└─────────────────────────────────────────────────────────────────────────────┘
```

Ao escolher "Curso do catálogo", os campos de eixo, carga, ambientes, peso e agro chegam preenchidos e continuam editáveis. Editar um valor homologado ou estimado troca a origem para informado e guarda o valor anterior.

### 5.2. Trajetória

```text
┌─ Trajetória ────────────────────────────────────────────────────────────────┐
│                     valor      origem                 faixa entre campi      │
│  Ocupação           0,93   ◆   Ifes, 2023–2025        0,70 ── 0,84 ── 0,96  │
│  Evasão anual       25%    ◆   Ifes, 2023–2025        19% ── 27% ── 35%     │
│  Conclusão no prazo 60%    ○   informado              sem referência         │
│  Retido: conclui    35%/sem ○  informado              sem referência         │
│                                                                             │
│  Emprestado de: técnico concomitante e subsequente, presencial, Ifes        │
└─────────────────────────────────────────────────────────────────────────────┘
```

A evasão é informada no conceito que o gestor conhece, a anual da PNP. O modelo a converte em taxa por período e mostra a conversão.

### 5.3. Resultado de uma oferta

```text
┌─ O que esta oferta rende ───────────────────────────────────────────────────┐
│  Peso 1,50 ◆    Intensidade 1,00    MATRÍCULA TOTAL POR ALUNO-ANO  1,50 ◆  │
│                                                                             │
│  Ano-base   2027    2028    2029    2030     regime pleno: ano-base 2028    │
│  Exercício  2029    2030    2031    2032     primeiro exercício pleno: 2030 │
│                                                                             │
│  MATRIZ CONIF                              PNP                              │
│  Matrícula total     90   180   180   180  Matrículas atendidas  80 160 160 │
│  Referência (R$ mil) 110  219   220   220  Matrícula equivalente 80 160 160 │
│   condicional: preço e Rede de 2026        Técnicos no campus  44% → 47%    │
│                                            Eficiência do ciclo      —       │
│  CAPACIDADE                                                                 │
│  Turmas em andamento  2     3     3     3                                   │
│  Docentes (12 h/sem)  3,3   5,0   5,0   5,0   ○ premissa                    │
│                                                                             │
│  Este resultado é ESTIMADO: usa peso estimado e trajetória informada.       │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.4. Comparar alternativas

```text
┌─ Ampliar ou melhorar? ──────────────────────────────────────────────────────┐
│                      Partida   + vagas   + ocupação   − evasão   − retenção │
│  MATRIZ                                                                     │
│  Matrícula total       139      +50%      +14,5%       +4,8%      −1,8%     │
│  Referência (R$ mil)   169      +85        +24          +8         −3       │
│  PNP                                                                        │
│  Concluintes por ano    37       55         42           45         38      │
│  Eficiência do ciclo   54%      54%        54%          67%        57%      │
│  CAPACIDADE                                                                 │
│  Docentes              5,0     10,0        5,0          5,0        5,0      │
│                                                                             │
│  Sem ordenação e sem recomendação. Cada coluna abre o detalhe da tela 5.3.  │
└─────────────────────────────────────────────────────────────────────────────┘
```

Princípios de interface, todos já na visão: nada de ranking nem recomendação automática; referência financeira sempre rotulada como condicional; o que não se estima aparece como "não estimado"; cada número abre a sua fórmula e a sua fonte.

## 6. O que bloqueia e o que não bloqueia

### 6.1. Tratável por parâmetro explícito

| Lacuna | Tratamento no simulador |
|---|---|
| Cadastro da Comissão ausente | Peso e agro como estimado ou informado; rótulo "homologado" só nos tipos de peso fixo |
| Peso de bacharelado, especialização e curso fora do catálogo | Informado, com a distribuição do cadastro público por eixo como apoio |
| Duração dos cursos | Campo obrigatório, sem padrão silencioso |
| Conclusão no prazo, retenção e tempo adicional sem referência | Informado, até haver microdados |
| Reprovação | Fora do modelo de fluxo; entra pela conclusão no prazo |
| Valor da matrícula total em exercícios futuros | Cenário da Rede declarado, como já prevê a visão |
| Texto da Portaria nº 243/2026 × prática de 2026 | Variante de regra escolhida e exibida |
| MOOC dentro ou fora do montante de Funcionamento | Variante |
| Carga docente por semana | Premissa do campus |

### 6.2. Bloqueia uma saída, não o simulador

| Lacuna | Saída afetada | O que se mostra no lugar |
|---|---|---|
| Relação aluno-professor da matriz não reconstruível por campus (L-25 da fonte canônica) | "Nova relação aluno-professor" | Variação da matrícula equivalente presencial e docentes comportados à razão de 20 |
| Índice de eficiência da matriz, sem FIC, não reconstruível | Efeito da eficiência em reais | Eficiência do ciclo da oferta; valor do degrau só para a instituição, em 2026 |
| Distribuição interna do Ifes sem fórmula publicada | "Quanto o campus recebe" | Referência nacional de Funcionamento, nunca receita do campus |
| Docentes por área e espaços | Viabilidade real | Ficha mínima de capacidade do campus, como prevê a visão |

### 6.3. Bloqueia de fato

Nenhuma lacuna impede implementar o cálculo de matrícula total de uma oferta paramétrica: a regra reproduz os 2.322 ciclos do Ifes de 2026.

O que impede é de outra natureza: **afirmar como oficial** o que é estimado. Enquanto o cadastro da Comissão do exercício não for obtido, nenhum peso por curso de técnico, tecnólogo, bacharelado ou especialização pode sair com rótulo de homologado. Isso limita o rótulo, não o cálculo.

## 7. Relação com a visão e próximo passo

- A proposta **cabe na jornada de simulação** já prevista e não pede nova visão. Se for aceita, três pontos entram na visão por edição: a oferta genérica, a origem por parâmetro e a matrícula total por aluno-ano como medida de comparação.
- **Não é a quarta prova de conceito.** O [próximo passo](../produto/proximo-passo.md) decidido é especificar pelo Spec Kit. O script de exemplos existe só para que os números deste documento se refaçam.
- **Primeira fatia sugerida para a especificação:** oferta paramétrica de curso técnico, pelas três portas, com saída em matrícula total por aluno-ano, rampa e regime pleno. Trajetória e comparação de alternativas vêm em seguida, sobre a mesma entidade.
- **Em paralelo, sem depender de desenvolvimento:** pedir o cadastro da Comissão e baixar os microdados da PNP por ciclo.

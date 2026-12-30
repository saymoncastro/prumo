# Trajetória acadêmica e coortes: regras, dados e modelo conceitual

> **Situação:** consolidação de conhecimento de domínio, 30/12/2026. Não é especificação e não altera motor nem interface.
> **Complementa** a [fonte canônica da Matriz](matriz-orcamentaria.md) e os [parâmetros de oferta](parametros-de-oferta.md). A proposta de simulador que usa este conhecimento está em [análise própria](../analises/prumo-simulador-parametrico-proposta.md).
> **Evidências:** [pasta de 30/12/2026](evidencias/2026-12-30/): [análise de ciclos e da PNP](evidencias/2026-12-30/resultado-trajetoria.txt), [exemplos de coortes](evidencias/2026-12-30/resultado-coortes-exemplos.txt), [manifesto](evidencias/2026-12-30/manifesto.json).

## 1. Em uma página

Simular a trajetória é acompanhar cada turma de ingresso, semestre a semestre, até que todos os seus estudantes tenham concluído ou saído. O que se estabeleceu:

1. **O estudante retido vale um quarto, não a metade.** Depois do fim previsto do ciclo, a norma aplica duas reduções de 50%: nos dias e nas matrículas. Em B, 413 ciclos encerrados confirmam a razão 0,25. A contagem de "alunos contabilizados" da planilha é que usa 50%; a matrícula total, que gera o valor, usa 25%.
2. **O prazo é de três anos; em FIC, zero.** Em B, os 1.267 ciclos não FIC têm jubilamento 1.095 dias depois do fim previsto. Os 1.055 ciclos FIC têm jubilamento no próprio fim: FIC retido não conta.
3. **Quem evade ou conclui durante o ano conta naquele ano.** A matriz multiplica a matrícula pela fração do *ciclo* no ano, não pelos dias de cada estudante. Reduzir a evasão só aumenta a matrícula total do ano seguinte em diante.
4. **Retido pesa diferente em cada medida.** Um quarto na matrícula total da Matriz; inteiro na matrícula equivalente da PNP, que alimenta a relação aluno-professor e os percentuais legais; fora do índice de eficiência enquanto não se resolve.
5. **O índice de eficiência depende só de concluídos e evadidos.** A fórmula da PNP, conclusão + conclusão/(conclusão + evasão) × retenção, é algebricamente igual a conclusão/(conclusão + evasão).
6. **Reprovação não é dado da PNP.** A PNP registra a situação final da matrícula no curso. Reprovação em componente aparece só como efeito: retenção, quando o estudante fica; evasão, quando sai.
7. **Há parâmetros de referência por curso e campus para ocupação e evasão anual.** Desfecho por ciclo (conclusão, evasão, retenção) só existe por campus na exportação local e inclui FIC. Os microdados públicos da PNP trazem o ciclo de cada matrícula e resolveriam isso.
8. **Melhorar não é o mesmo que ampliar, e cada alavanca rende em lugar diferente.** No exemplo do § 9, ocupar melhor as vagas rende 14,5% a mais de matrícula total sem docente novo; reduzir a evasão rende 4,8% de matrícula total e 13 pontos de eficiência; concluir mais no prazo reduz a matrícula total em 1,8% e libera capacidade.

## 2. Fontes

| ID | Fonte | Uso aqui |
|---|---|---|
| N3 | Portaria MEC nº 243/2026 ([cópia](evidencias/2026-11-09/portaria-243-2026-dou-impressao-web.pdf)), Anexo, passos 5 a 8 | Regra de dias ativos, de retidos e do limite de três anos |
| B | Planilha da matriz do Ifes 2026, aba CICLOS, 2.322 ciclos, ano-base 2024 (não pública) | Contabilização observada |
| C5 | [Demonstrativo do IFMT 2026](evidencias/2026-11-08/ifmt-matriz-2026.xlsx), abas Alunos e Ciclos | Quem conta como matrícula |
| G26 | Guia da PNP, versão que cita a Portaria Setec nº 11/2026, [espelho público](https://pnp-ccv.github.io/guiapnp/assets/files/Guia_PNP.pdf), 809 páginas, lido em 30/12/2026 | Definições vigentes de matrícula, evasão, retenção, eficiência, matrícula equivalente e RAP |
| PNP | Exportação "Indicadores de Gestão", 2017–2025 (pública, não versionada, 93 MB) | Parâmetros de referência |
| P146 | Portaria Setec/MEC nº 146/2021 e Portaria MEC nº 1.162/2018, lidas no DOU; [tabela de fator de esforço](evidencias/2026-12-30/pnp-fec-portaria-146-2021.csv) | Fórmulas vigentes de matrícula equivalente e de relação aluno-professor |
| RMO | [Fonte canônica](matriz-orcamentaria.md), v1.3.0: RMO-015, 034 a 036, 066, 068, 070, 073 | Regras de ciclo |

Classificação das afirmações: a mesma dos [parâmetros de oferta](parametros-de-oferta.md#2-fontes-e-classificação).

## 3. Vocabulário: o que não se confunde

| Termo | Definição | Fonte |
|---|---|---|
| **Vaga** | Capacidade de receber novos alunos na fase inicial do curso, no ano | G26, indicador de vagas |
| **Ingressante** | Quem ocupou vaga e iniciou o ciclo | G26 |
| **Ocupação** | Ingressantes ÷ vagas. É conta própria: a "Taxa de Ocupação" da PNP "foi removida da PNP para reanálise de seu modelo matemático" | G26 |
| **Ciclo de matrícula** | Oferta de um curso com mesma data de início e mesma previsão de término. É a turma de ingresso | G26 |
| **Matrícula atendida** | Matrícula ativa em ao menos um dia do ano-base. Inclui quem concluiu ou evadiu durante o ano | G26 |
| **Em fluxo** | Em curso dentro do prazo previsto do ciclo | PNP, campo de situação |
| **Retido** | Em curso depois do tempo previsto para integralização | G26 |
| **Concluinte** | Situação "concluída" ou "integralizada" (falta só estágio, TCC ou Enade). Conta uma vez | G26 |
| **Evadido** | Perdeu o vínculo antes de concluir: abandono, desligamento, transferência externa ou interna | G26 |
| **Reprovação, repetência** | Insucesso em componente curricular. **Não é situação de matrícula na PNP.** | Ausência em G26 e na exportação |
| **Jubilamento** | Na matriz, data a partir da qual o retido deixa de contar | B, coluna DJ; RMO-073 |

Em 2025, a exportação registra sete situações: concluída (1.329.382 matrículas), em curso (699.333), abandono (161.600), desligada (139.502), integralizada (12.095), transferência externa (11.513) e interna (86). O demonstrativo C5 lista ainda "cancelada", "excluído", "reprovada" e "substituído" entre os evadidos, rótulos do Sistec para o fim do vínculo. "Reprovada" ali é a matrícula encerrada sem êxito, típica de curso curto, não a reprovação em disciplina.

Três razões têm o mesmo nome e denominadores diferentes:

| Indicador | Numerador ÷ denominador | Quando se apura |
|---|---|---|
| Evasão anual (PNP) | Evadidos no ano ÷ matrículas atendidas no ano | Todo ano; meta de 10% |
| Evasão por ciclo (PNP) | Evadidos do ciclo ÷ matrículas no início do ciclo | Ciclos com término previsto no ano anterior ao ano-base |
| Taxa por período, do modelo de coortes | Evadidos no semestre ÷ em fluxo no início do semestre | A cada passo da simulação |

No exemplo do § 9, uma taxa de 16% por semestre corresponde a 22,7% de evasão anual no conceito da PNP. Converter uma na outra exige o modelo; igualá-las é erro.

## 4. Contabilização na Matriz ao longo do ciclo

### 4.1. As três fases

| Fase do ciclo no ano-base | Como conta | Classificação |
|---|---|---|
| **Regular:** o fim previsto é igual ou posterior ao início do ano-base | Matrículas atendidas × intensidade anual × fração do ciclo dentro do ano × peso × bônus agro | NORMATIVA (N3, passos 5 a 8); prática em RMO-066 |
| **Encerrado, dentro do limite:** fim previsto anterior ao ano-base e jubilamento ainda não vencido | Matrículas ainda ativas × intensidade anual × **0,5** (metade dos dias do período) × **0,5** (metade das matrículas) = **25%** | NORMATIVA: "DACP5 = ((DFP − DIP) + 1) ÷ 2" e "MECHDA = FECHDA × QTM × 50%"; OBSERVADO em 413 de 413 ciclos longos de B |
| **Encerrado, fora do limite:** jubilamento anterior ao início do ano-base | Zero | NORMATIVA: ativos "a mais de três anos do término dos seus ciclos não serão mais considerados" |

Prazo do limite: 1.095 dias depois do fim previsto em todos os 1.267 ciclos não FIC de B. **OBSERVADO**; a norma diz "três anos".

FIC: jubilamento igual ao fim previsto em todos os 1.055 ciclos FIC de B. FIC retido vale zero. **OBSERVADO**, sem dispositivo em N2 ou N3 (RMO-073; parte de L-24).

### 4.2. Não há redução progressiva

A contabilização tem dois degraus, não uma rampa: de 100% cai a 25% quando o ciclo se encerra e a zero três anos depois. O retido do primeiro ano vale o mesmo que o do terceiro.

Uma consequência no ano em que o ciclo termina: se o fim previsto cai em 30 de junho, o ciclo conta como regular pela metade do ano, com todas as matrículas atendidas. Os retidos do segundo semestre daquele ano não acrescentam nada. Só no ano seguinte passam a contar, a 25%.

### 4.3. Quem conta como matrícula no ano

A norma chama de QTM as "Matrículas Ativas no Período Analisado". Dois indícios mostram que isso é a matrícula atendida da PNP, com concluintes e evadidos do próprio ano. **OBSERVADO**, confiança média:

- em C5, a coluna "Matriz" de cada campus do IFMT é igual ou pouco inferior à soma de em curso, concluintes e evadidos. Em Tangará da Serra, Sinop e Pontes e Lacerda é exatamente igual;
- em B, os 54.826 alunos do Ifes equivalem a 99,6% das 55.050 matrículas atendidas que a PNP registra para o Ifes em 2024.

Efeito: o estudante que evade em março conta, naquele ano, como os colegas. A matriz usa os dias do ciclo, não os de cada estudante (RMO-035). A evasão aparece na matrícula total só a partir do ano-base seguinte.

### 4.4. O que B mostra em 2024

| Grupo | Fase | Ciclos | Alunos | Matrícula total | MT por aluno |
|---|---|---|---|---|---|
| Não FIC | Regular | 701 | 29.730 | 53.655,6 | 1,805 |
| Não FIC | Encerrado, dentro do limite | 418 | 3.634 | 1.859,1 | 0,512 |
| Não FIC | Fora do limite | 148 | 168 | 0 | 0 |
| FIC | Regular | 967 | 19.044 | 1.547,1 | 0,081 |
| FIC | Encerrado | 88 | 2.250 | 0 | 0 |

No Ifes, 6.052 alunos (11,0%) estavam em ciclos já encerrados e geraram 3,3% da matrícula total. Os retidos dentro do limite renderam cerca de R$ 2,2 milhões de referência.

Parcela dos alunos em ciclos encerrados, por tipo: mestrado acadêmico 46,6%, mestrado profissional 24,0%, bacharelado 19,7%, Proeja integrado 18,5%, licenciatura 17,5%, técnico concomitante 17,0%, subsequente 11,9%, tecnologia 9,4%, técnico integrado 6,9%, especialização 4,5%.

## 5. Indicadores da PNP ligados à trajetória

Definições de G26, vigentes. Substituem o que o guia de 2018 dizia.

| Indicador | Fórmula | Observação |
|---|---|---|
| Matrículas | Matrículas atendidas no ano-base | Um estudante com dois cursos conta duas vezes |
| Matrícula equivalente | Matrícula × fech × fec (Portaria Setec nº 146/2021, art. 2º) | fech = 1 em todo curso, exceto qualificação profissional, em que é carga mínima ÷ 800. fec de 1,000 a 1,500, por curso, no Anexo II. Conferido nos dados de 2025: a razão entre equivalente e matrícula é 1,00 em especialização e mestrado, 1,04 a 1,10 em técnicos e graduação e 0,07 a 0,24 em FIC |
| Evasão anual | Evadidos ÷ matrículas atendidas | Meta de 10% |
| Conclusão, evasão e retenção por ciclo | Cada grupo ÷ matrículas no início do ciclo | Só ciclos com término previsto no ano anterior ao ano-base; situação lida em 31/12 do ano seguinte ao término. Retido é quem ultrapassou o prazo "acrescido de um ano" |
| Índice de eficiência acadêmica | Conclusão + [conclusão ÷ (conclusão + evasão)] × retenção | Usa matrícula, não matrícula equivalente. Igual a conclusão ÷ (conclusão + evasão), a forma da matriz (RMO-068) |
| Relação aluno-professor presencial | (equivalentes presenciais de graduação × 20/18 + equivalentes presenciais dos demais cursos) ÷ professores equivalentes | Professor equivalente: efetivo de 20 h vale 0,5; de 40 h e dedicação exclusiva, 1. Meta 20. EaD fica fora |
| Percentuais legais | Equivalentes de técnicos, de formação de professores e de EJA ÷ equivalentes totais | Metas de 50%, 20% e 10%. Formação de professores só conta matrícula sem financiamento externo |
| Taxa de ocupação | — | Retirada da PNP |

Duas diferenças em relação ao que os [parâmetros de oferta](parametros-de-oferta.md) registravam com base no guia de 2018: o fator de nível de curso saiu da matrícula equivalente, e a carga horária deixou de pesar nos cursos regulares. Um aluno de especialização de 360 horas vale uma matrícula equivalente na PNP e cerca de 0,3 a 0,7 de matrícula total na Matriz.

A mudança ocorreu entre os anos-base 2020 e 2021 e quebra a série ([estudo da PNP](../analises/prumo-pnp-inteligencia-comparativa-exploratoria.md), § 2.4).

Três regras da PNP sobre retenção, todas de G26:

- **Não há jubilamento na PNP.** A matrícula conta como atendida enquanto estiver em curso, por mais antigo que seja o ciclo. O limite de três anos é só da Matriz.
- **Retenção crítica.** "O período de retenção do aluno não é desejado que seja superior a 365 dias da data do fim previsto do ciclo." Passado esse prazo, a instituição corrige a situação ou a confirma com justificativa na coleta.
- **FIC.** "Nos cursos FIC – Formação Inicial e Formação Continuada não é prevista a retenção de alunos." É coerente com o zero que a matriz atribui ao FIC retido.

A norma manda calcular os indicadores "separadamente para os cursos financiados exclusivamente pelo orçamento anual de cada instituição e para os financiados com recursos de programas diversos" (Portaria 146, art. 7º). Se a relação aluno-professor e os percentuais publicados excluem as matrículas com financiamento externo não foi verificado (LT-09).

## 6. Um evento, seis efeitos

Direção do efeito de cada alavanca, com as demais constantes. Os números entre parênteses são do exemplo E3 (§ 9).

| Alavanca | Matrículas e matrícula total | Orçamento de referência | Relação aluno-professor | Eficiência acadêmica | Percentuais legais | Docentes e espaços |
|---|---|---|---|---|---|---|
| **Mais vagas** (nova turma) | Sobem na proporção (+50%) | Sobe na proporção, dois exercícios depois | Sobe se o corpo docente não acompanhar | Não muda | Sobe a fatia do tipo ofertado | **Sobem** (+5 docentes no exemplo) |
| **Mais ocupação** | Sobem na proporção (+14,5%) | Sobe na proporção | Sobe, com os mesmos docentes | Não muda | Sobe a fatia do tipo | Não mudam até a turma encher |
| **Menos evasão** | Sobem a partir do ano seguinte; pouco em curso curto (+4,8%), mais em curso longo | Sobe pouco em curso curto | Sobe | **Sobe muito** (54% → 67%) | Sobe a fatia do tipo | Não mudam; turmas finais ficam mais cheias |
| **Mais conclusão no prazo** (menos retenção) | Matrículas caem; matrícula total cai pouco (−1,8%), pois o retido rendia um quarto | Cai pouco | Cai um pouco: o retido contava inteiro | Sobe pouco (54% → 57%), só porque menos retidos evadem depois | Quase não muda | **Libera** vagas em reoferta e orientação |
| **Retido permanece mais tempo** | Matrículas sobem; matrícula total sobe a um quarto, até três anos | Sobe pouco, depois zero | Sobe | Não muda enquanto não se resolve | Sobe a fatia do tipo | Ocupa capacidade |
| **Menos reprovação** | Sem efeito direto: age pela retenção e pela evasão | Idem | Idem | Idem | Idem | **Reduz** reoferta de componentes |

Três leituras que a tabela impõe:

- **Retenção infla a relação aluno-professor e os percentuais, e quase não rende no Funcionamento.** O retido conta inteiro na matrícula equivalente e um quarto na matrícula total.
- **O ganho de reduzir a evasão está na eficiência, não no Funcionamento.** A eficiência entra no bloco de Qualidade por faixas (RMO-069): o valor depende de cruzar um degrau, e é institucional.
- **Concluir no prazo não aumenta receita de referência.** O argumento é acadêmico e de capacidade.

## 7. O que a PNP permite estabelecer

### 7.1. Disponibilidade na exportação local (2017–2025)

| Variável | Instituição | Campus | Tipo de curso e forma | Modalidade | Curso | Confiabilidade |
|---|---|---|---|---|---|---|
| Vagas, ingressantes, matrículas, concluintes | Sim | Sim | Sim | Sim | Sim | Alta |
| Ocupação (ingressantes ÷ vagas) | Sim | Sim | Sim | Sim | Sim | Alta; vazia em cursos sem ciclo iniciado no ano |
| Evasão anual | Sim | Sim | Sim | Sim, e por programa de financiamento | Sim | Alta fora de 2020–2022 |
| Matrículas por ingressante (tempo de vínculo) | Sim | Sim | Sim | Sim | Sim | Não separa progressão regular de retenção |
| Retidos entre os que seguem em curso | Sim | Sim | **Não** | **Não** | **Não** | Inclui FIC e EaD |
| Conclusão, evasão e retenção por ciclo | Sim | Sim | **Não** | **Não** | **Não** | Inclui FIC; não serve de proxy do índice da matriz |
| Tempo adicional de permanência do retido | Não | Não | Não | Não | Não | Ausente |
| Reprovação, repetência | Não | Não | Não | Não | Não | Ausente |
| Duração do curso | Não | Não | Não | Não | Não | Ausente; vem do projeto do curso |
| Inscritos por vaga | Sim | Sim | Sim | Sim | Sim | Baixa |

O que falta por tipo e por curso está nos **microdados** da PNP, publicados a cada edição: um arquivo de matrículas, com uma linha por matrícula atendida e o ciclo a que pertence, e um de eficiência acadêmica, com as matrículas dos ciclos previstos para terminar no ano anterior (G26). Com eles se obtêm conclusão no prazo, retenção e tempo adicional por curso, campus e coorte. Não foram baixados nesta data (LT-01): o portal de dados abertos do MEC recusou acesso automatizado, e o catálogo dados.gov.br só lista a edição de ano-base 2023, marcada como desatualizada.

Reprovação e repetência só existem no sistema acadêmico da instituição.

### 7.2. Valores de referência, 2023–2025 somados

Oferta presencial com financiamento próprio. Rede: institutos, Cefets e Colégio Pedro II, sem escolas vinculadas. Entre parênteses, primeiro quartil, mediana e terceiro quartil entre campi da Rede.

| Tipo e forma | Ocupação, Rede | Ocupação, Ifes | Evasão anual, Rede | Evasão anual, Ifes |
|---|---|---|---|---|
| Técnico integrado | 0,98 (0,96; 0,99; 1,00) | 1,01 | 7,8% (5,0; 7,2; 9,9) | 6,7% |
| Técnico concomitante e subsequente | 0,83 (0,70; 0,84; 0,96) | 0,93 | 24,8% (19,0; 27,3; 34,6) | 25,1% |
| Técnico Proeja | 0,72 (0,43; 0,70; 0,93) | 0,89 | 24,3% (12,1; 22,5; 33,8) | 32,8% |
| Tecnologia | 0,88 (0,79; 0,94; 1,00) | 0,78 | 19,2% (13,5; 19,1; 25,2) | 18,4% |
| Licenciatura | 0,79 (0,63; 0,82; 0,97) | 0,86 | 18,0% (13,0; 19,6; 25,6) | 17,6% |
| Bacharelado | 0,93 (0,87; 0,96; 1,00) | 0,95 | 13,0% (9,3; 13,3; 18,1) | 14,1% |
| Especialização | 0,87 (0,73; 0,91; 1,00) | 0,96 | 18,4% (8,9; 17,4; 26,2) | 11,4% |
| Mestrado e doutorado | 0,83 (0,84; 0,96; 1,00) | 1,00 | 6,8% (3,2; 4,9; 7,8) | 6,9% |
| FIC | 0,86 (0,78; 0,91; 0,99) | 0,89 | 25,7% (13,6; 26,6; 38,3) | 17,0% |

Na EaD com recursos próprios, a evasão anual do Ifes é bem maior: 29,7% no técnico, 27,0% em tecnologia, 39,8% em especialização. Com financiamento externo, a evasão registrada é menor, na Rede e no Ifes.

Desfecho por ciclo, todos os tipos com FIC: na Rede, em 2025, conclusão de 76,2%, evasão de 21,6% e retenção de 2,1%; no Ifes, 75,7%, 22,8% e 1,5%. Em 2019 a Rede tinha 48,3%, 42,7% e 9,0%. A melhora vem do crescimento de FIC e MOOC, não de permanência.

Retidos entre os que seguem em curso: 24,9% na Rede e 24,5% no Ifes em 2025, depois de um pico de 46,6% na Rede em 2021.

Concluintes por ingressante, presencial, 2023–2025 somados. Aproxima a conclusão final, no prazo ou depois, e só vale com ingresso estável:

| Tipo e forma | Rede | Ifes |
|---|---|---|
| Técnico integrado | 0,70 | 0,87 |
| Técnico concomitante e subsequente | 0,39 | 0,41 |
| Técnico Proeja | 0,32 | 0,25 |
| Tecnologia | 0,31 | 0,26 |
| Licenciatura | 0,29 | 0,41 |
| Bacharelado | 0,29 | 0,36 |
| Especialização | 0,46 | 0,47 |
| Mestrado e doutorado | 0,57 | 0,41 |

Esses valores são **estimativas de partida**, não regras. Séries de 2020 a 2022 não devem ser lidas como desempenho.

### 7.3. Agregados não identificam a trajetória

Ocupação, evasão anual, concluintes por ingressante e matrículas por ingressante saem da exportação. Juntos, ainda não dizem quanto da conclusão ocorre no prazo. Para o técnico concomitante e subsequente do Ifes, duas trajetórias diferentes reproduzem os três últimos números igualmente bem: um curso de três semestres com 45% de conclusão no prazo e muita retenção, ou um de quatro semestres com 70% no prazo e pouca. Só a parcela de retidos as distingue: 15,4% das matrículas na primeira, 6,7% na segunda. A planilha da matriz registra 15,5% dos alunos desse tipo em ciclos já encerrados, e por isso a primeira foi adotada no § 9.2.

É a razão prática de precisar de dado por ciclo: sem ele, conclusão no prazo e retenção são premissas, ainda que amarradas a agregados.

## 8. Modelo conceitual de coortes

### 8.1. Estados

```text
                     conclui no prazo
   INGRESSANTE ─► EM FLUXO ─────────────────────────► CONCLUÍDO
                     │   │
                     │   └─ fim do prazo sem concluir ─► RETIDO ─► conclui fora do prazo ─► CONCLUÍDO
                     │                                     │
                     └────────── evade ◄───────────────────┘ ──────────────────────────► EVADIDO
```

Cada estudante está em **um** estado por período. Concluído e evadido são finais. O retido só se resolve concluindo ou evadindo; na matriz, deixa de contar depois do limite, mas continua retido na PNP enquanto estiver em curso.

### 8.2. Parâmetros e origem

| Parâmetro | Significado | Origem possível |
|---|---|---|
| Vagas por ingresso e periodicidade | Decisão | Informado |
| Ocupação | Ingressantes ÷ vagas | Estimado pela PNP, por curso e campus (§ 7.2); ou informado |
| Evasão por período | Fração dos que estão em fluxo que sai a cada semestre | Estimado: calibrado para reproduzir a evasão anual da PNP; ou informado |
| Conclusão no prazo | Fração dos que chegam ao fim do prazo e concluem nele | Estimado por microdados ou sistema acadêmico; hoje, informado |
| Conclusão e evasão do retido, por período | Como o retido se resolve | Idem |
| Duração e carga | Do projeto do curso e do catálogo | [Parâmetros de oferta](parametros-de-oferta.md) |
| Limite de contagem do retido | Três anos; zero em FIC | Norma e observação (§ 4.1) |

Em oferta nova, ocupação, evasão e conclusão são emprestadas de oferta equivalente e exibidas como empréstimo, conforme a [visão](../produto/visao-prumo.md).

### 8.3. Medidas calculadas por ano-base

| Medida | Como sai do modelo | Critério |
|---|---|---|
| Matrículas atendidas | Soma, por coorte, dos ativos no início do primeiro semestre do ano em que a coorte existe | PNP |
| Matrícula total | Regra do § 4.1 aplicada a cada coorte como um ciclo | Matriz |
| Valor de referência | Matrícula total × valor do exercício × fator de modalidade | Matriz; condicional |
| Matrícula equivalente | Matrículas atendidas × fech × fec; nos exemplos, fec = 1 | PNP |
| Concluintes e evadidos do ano | Fluxos do período | PNP |
| Desfecho do ciclo e eficiência | Situação da coorte dois semestres depois do fim previsto | PNP; lida pela Matriz no bloco de Qualidade |
| Turmas em andamento e horas de aula | Coortes dentro do prazo × carga semestral | Capacidade; fora da PNP e da Matriz |

A função de matrícula total do [script de exemplos](evidencias/2026-12-30/simular_coortes_exemplos.py) reproduz 2.322 de 2.322 ciclos de B a quatro casas.

### 8.4. Sete regras contra a dupla contagem

1. **Um estado por estudante por período.** Evasão e retenção não incidem sobre a mesma pessoa no mesmo período.
2. **Reprovação não é parâmetro de fluxo.** Entra pela conclusão no prazo e, se for o caso, pela demanda de reoferta. Informar reprovação *e* retenção para descrever o mesmo fenômeno conta duas vezes.
3. **Evasão anual da PNP não é taxa por período.** Calibra-se o modelo para reproduzi-la; não se copia o número (§ 3).
4. **Quem evade no ano já contou naquele ano na matriz.** Não se desconta de novo (§ 4.3).
5. **Retido não é novo ingresso.** Permanece na coorte de origem; a coorte seguinte não o herda.
6. **Matrículas atendidas não são alunos simultâneos.** Num curso de três semestres com ingresso semestral, quatro coortes tocam o mesmo ano: 160 matrículas para 120 alunos simultâneos.
7. **Indicadores são razões.** Somam-se numeradores e denominadores das coortes, nunca percentuais.

### 8.5. Tempo

Três marcos por coorte, como na visão: semestre de ingresso, ano-base em que cada efeito aparece e exercício que lê esse ano-base. Na prática de 2026, exercício = ano-base + 2 (RMO-070). O desfecho por ciclo aparece na PNP no ano-base seguinte ao do fim previsto.

### 8.6. Relação com o que já existe

Os motores das provas de conceito (`poc/coortes.js`, `poc/coortes002.js`) são anuais, com evasão, conclusão no prazo e um ano de retenção, calibrados com a PNP. O modelo acima é o mesmo desenho com passo semestral, retenção por mais de um período e saída em matrícula total. A capacidade preditiva continua a que a visão registra: 2% a 3% de erro em técnicos integrados, 8% a 19% em graduação, 63% numa oferta recém-implantada. Um modelo mais detalhado não reduz esse erro sem dados de coorte.

## 9. Exemplo comparativo: ampliar ou melhorar

### 9.1. Partida genérica

Oferta existente: técnico subsequente, peso 1,5, 1.200 horas, três semestres, 40 vagas por semestre. Partida com ocupação de 0,83, evasão de 16% por semestre e 60% de conclusão no prazo, da ordem dos valores da Rede. Regime pleno, valores ao preço de 2026.

| Cenário | Ingressantes por ano | Matrículas atendidas | Matrícula total | Valor de referência | Concluintes por ano | Eficiência do ciclo | Docentes para as turmas |
|---|---|---|---|---|---|---|---|
| Partida | 66 | 131 | 138,8 | R$ 169 mil | 37 | 54,2% | 5,0 |
| A. Mais 20 vagas por semestre, com segunda turma | 100 | 196 | 208,3 (+50,0%) | +R$ 85 mil | 55 | 54,2% | 10,0 |
| B. Ocupação de 0,83 para 0,95 | 76 | 150 | 158,9 (+14,5%) | +R$ 24 mil | 42 | 54,2% | 5,0 |
| C. Evasão semestral de 16% para 10% | 66 | 139 | 145,5 (+4,8%) | +R$ 8 mil | 45 | 67,3% | 5,0 |
| D. Conclusão no prazo de 60% para 80% | 66 | 124 | 136,4 (−1,8%) | −R$ 3 mil | 38 | 56,8% | 5,0 |
| B, C e D juntas | 76 | 150 | 163,1 (+17,5%) | +R$ 30 mil | 54 | 70,2% | 5,0 |

As três melhorias juntas rendem um terço do que rende a expansão em matrícula total, quase o mesmo número de concluintes e nenhum docente a mais. O valor em reais é estimativa marginal de Funcionamento, com preço e Rede de 2026 mantidos; não inclui o efeito da eficiência no bloco de Qualidade, que é institucional e por faixas.

### 9.2. A mesma pergunta, calibrada ao Ifes

A partida acima é ilustrativa e mais favorável que o observado: dá 0,56 concluinte por ingressante, contra 0,39 a 0,41 nos dados. Abaixo, a partida foi calibrada ao técnico concomitante e subsequente presencial do Ifes em 2023–2025.

| Agregado | Observado | Obtido no modelo |
|---|---|---|
| Ocupação | 0,93 | 0,93 (imposta) |
| Evasão anual | 25,1% | 25,2% |
| Concluintes por ingressante | 0,41 (0,47 com ingressantes defasados) | 0,46 |
| Matrículas por ingressante | 2,26 | 2,14 |
| Alunos em ciclos já encerrados | 15,5% (planilha da matriz, 2024) | 15,4% |

Parâmetros que ajustam: evasão de 13% por semestre; 45% de conclusão no prazo; retido conclui 25% e evade 30% a cada semestre adicional. Conclusão no prazo e ritmo de conclusão do retido não se separam: três combinações dão o mesmo ajuste.

| Cenário | Matrícula total | Valor de referência | Concluintes por ano | Eficiência do ciclo | Docentes |
|---|---|---|---|---|---|
| Partida calibrada | 162,3 | R$ 198 mil | 34 | 46,1% | 5,0 |
| A. Mais 20 vagas por semestre, segunda turma | +50,0% | +R$ 99 mil | 51 | 46,1% | 10,0 |
| B. Ocupação de 0,93 para 1,00 | +7,5% | +R$ 15 mil | 37 | 46,1% | 5,0 |
| C. Evasão semestral de 13% para 9% | +3,4% | +R$ 7 mil | 39 | 53,4% | 5,0 |
| D. Conclusão no prazo de 45% para 65% | −2,0% | −R$ 4 mil | 40 | 53,7% | 5,0 |
| B, C e D juntas | +8,7% | +R$ 17 mil | 49 | 61,8% | 5,0 |

No Ifes a ocupação já é alta, e por isso essa alavanca rende menos que no exemplo genérico. O que as melhorias entregam é conclusão: quase os mesmos concluintes da expansão (49 contra 51) e 16 pontos de eficiência, sem docente novo, com um sexto do ganho em matrícula total. É coerente com o [estudo da PNP](../analises/prumo-pnp-inteligencia-comparativa-exploratoria.md): no técnico do Ifes, a perda está depois do ingresso.

Os demais exemplos (intensidade por tipo, rampa de oferta nova, o retido em cada medida, modalidade) estão no [resultado](evidencias/2026-12-30/resultado-coortes-exemplos.txt) e na [proposta do simulador](../analises/prumo-simulador-parametrico-proposta.md).

## 10. Lacunas

| ID | Lacuna | Efeito | Como tratar |
|---|---|---|---|
| LT-01 | Microdados da PNP por ciclo não obtidos. Não estão na máquina: a pasta `indicadores-gestao` e sua cópia idêntica no OneDrive (`Ifes/Indicadores Cefor`) são a exportação de indicadores já agregados, sem linha por matrícula nem por ciclo. Os endereços foram localizados no catálogo dados.gov.br (edição de ano-base 2023), mas os arquivos ficam em dadosabertos.mec.gov.br, que exige verificação humana | Conclusão no prazo, retenção e tempo adicional ficam sem referência por tipo e curso | Baixar manualmente pelo navegador (endereços no [manifesto](evidencias/2026-12-30/manifesto.json)); até lá, parâmetro informado |
| LT-02 | Exceção de FIC retido sem dispositivo na norma | Regra de zero é só observada | Já em L-24; manter como prática de 2026 |
| LT-03 | Composição exata da contagem de matrículas da matriz (§ 4.3) | Confiança média em quem conta no ano | Confirmar com a PROAD ou o Forplan |
| LT-04 | Reprovação e repetência | Fora da PNP | Sistema acadêmico; no modelo, só via conclusão no prazo |
| LT-05 | Duração real dos cursos | A PNP não informa | Projeto do curso; campo obrigatório |
| LT-06 | Valor de cruzar uma faixa de eficiência por campus | Bloqueado na fonte canônica (§ 13.1 de lá) | Tratar eficiência como indicador, sem converter em reais por campus |
| LT-07 | Demanda docente por área | A PNP só tem professor equivalente por campus | Ficha de capacidade do campus, como prevê a visão |
| LT-08 | Texto de N3 × prática de 2026 na produção da matrícula total | Regime de 2027 em diante | Já em L-24 |
| LT-09 | Tratamento do financiamento externo nos indicadores publicados da PNP | Efeito de oferta com fomento externo na relação aluno-professor e nos percentuais | Declarar como premissa; conferir no painel da PNP |

## 11. Reproduzir

Na pasta de evidências. O primeiro comando depende de arquivos não versionados:

```bash
python3 reproduzir_trajetoria.py --matriz caminho/B.xlsx --pnp caminho/indicadores-gestao
```

O segundo não depende de nada:

```bash
python3 simular_coortes_exemplos.py
```

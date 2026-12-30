# Parâmetros de oferta: caracterização paramétrica para planejamento e simulação

> **Situação:** consolidação de conhecimento de domínio, 30/12/2026, revista no mesmo dia com o fechamento de fontes (§§ 4.2, 4.3, 5 e 9). Não é especificação, não altera o motor de simulação e não cria interface.
> **Continua em** [trajetória e coortes](trajetoria-e-coortes.md) e na [proposta do simulador paramétrico](../analises/prumo-simulador-parametrico-proposta.md).
> **Complementa** a [fonte canônica da Matriz](matriz-orcamentaria.md), que na v1.3.0 resume o que aqui se confirmou, sem alterar regra. Onde este documento cita uma regra da matriz, vale o texto de lá.
> **Evidências:** [pasta de 30/12/2026](evidencias/2026-12-30/), com [manifesto](evidencias/2026-12-30/manifesto.json), [script](evidencias/2026-12-30/reproduzir_parametros_oferta.py) e [resultado](evidencias/2026-12-30/resultado-parametros-oferta.txt).

## 1. Em uma página

Uma oferta hipotética pode ser simulada sem estar ligada a um curso existente. Bastam nove atributos: tipo de curso, peso, bônus agropecuária, modalidade e financiamento, carga horária reconhecida, duração, ingressantes por período, periodicidade de ingresso e data de início. Este documento diz de onde vem cada um, o que é regra, o que é só observação e o que ainda é hipótese.

O que a investigação estabeleceu:

1. **A tabela de pesos por tipo é norma, não só observação do Ifes.** As Portarias MEC nº 646/2022 e nº 243/2026 trazem o mesmo texto: quatro faixas por número de laboratórios para cursos técnicos, piso de 1,5 no integrado, 2,5 fixo para Proeja e licenciatura, 1,0 para FIC, 3,75 para stricto sensu. Tecnólogo e bacharelado seguem "verticalização a partir do critério de referência"; especialização, "indicação de peso a partir dos critérios de referência".
2. **O peso de cada curso é um campo de cadastro.** As duas portarias definem o peso como dado "baseado em levantamento efetuado pela Comissão de Pesos e Bonificação". O número de laboratórios é o critério que a Comissão usa, não uma fórmula que o sistema aplica.
3. **O cadastro explica o que pôde ser comparado.** Os pesos de 72 combinações de curso e tipo do Ifes 2026 que têm par no cadastro público coincidem em 72. As 49 especializações do Ifes não têm par e ficam fora dessa conclusão, assim como outras instituições e outros exercícios.
4. **O catálogo público quase reproduz o cadastro, mas não o substitui.** Contando só os itens chamados "Laboratório" no CNCT, o peso previsto coincide com o cadastrado em 78% de 134 cursos técnicos. Contando todo ambiente especializado, menos a biblioteca, coincide em 95%. Nos tecnólogos, 82% a 87%.
5. **Peso sozinho engana.** O que cada aluno rende em matrícula total por ano é a carga horária reconhecida, dividida pela duração e por 800 horas, vezes o peso. Um mestrado tem o maior peso (3,75) e rende cerca de 0,84 por aluno-ano; um técnico integrado de peso 2,5 rende 3,33.
6. **A carga reconhecida vem dos catálogos nos técnicos e tecnólogos.** No Ifes 2026, as 34 linhas de técnico concomitante e subsequente e as 6 de tecnologia usam exatamente a carga mínima do catálogo; as 25 de integrado usam 3.000, 3.100 ou 3.200 horas conforme a habilitação.
7. **Matriz e PNP ponderam por critérios diferentes.** A Matriz usa carga horária, peso de infraestrutura, bônus agro e fator de modalidade. A PNP, desde 2021, usa só o fator de esforço de curso nos cursos regulares: a carga horária não pesa. Os dois conjuntos não se misturam.
8. **Os dois catálogos nacionais podem ser incorporados inteiros.** Ambos publicam CSV completo, com carga mínima e infraestrutura. A obtenção tem de ser manual e versionada, porque os portais recusam acesso por script.

## 2. Fontes e classificação

| ID | Fonte | Uso aqui |
|---|---|---|
| N2 | Portaria MEC nº 646/2022, republicação de 21/09/2022 ([cópia](evidencias/2026-11-08/portaria-646-republicacao.pdf)) | Critérios de peso, bônus e modalidade |
| N3 | Portaria MEC nº 243/2026, DOU de 12/03/2026 ([cópia](evidencias/2026-11-09/portaria-243-2026-dou-impressao-web.pdf)) | Mesmos critérios, relidos nesta data; MOOC 8% |
| C6 | [Cadastro público de cursos e pesos](evidencias/2026-11-08/cadastro-publico.xlsx), vinculado pelo IFMT. Aba PLOA 2025: 16.108 linhas. Aba "Cópia de PLOA 2027": 907 linhas | Peso, carga, eixo e agro por curso em todo o país |
| P146 | Portaria Setec/MEC nº 146/2021 e Portaria MEC nº 1.162/2018, lidas no DOU em 30/12/2026; [tabela de fator de esforço](evidencias/2026-12-30/pnp-fec-portaria-146-2021.csv), 492 linhas | Matrícula equivalente e relação aluno-professor vigentes |
| G26 | Guia da PNP, versão de 2026, [espelho público](https://pnp-ccv.github.io/guiapnp/assets/files/Guia_PNP.pdf) | Fichas dos indicadores |
| C9 | [Guia de Referência Metodológica da PNP, 2018](evidencias/2026-11-09/pnp-guia-referencia-metodologica-2018.pdf) | Fórmula anterior, superada |
| CNE | Resoluções do CNE e decretos de carga horária, lidos em 30/12/2026 (lista no [manifesto](evidencias/2026-12-30/manifesto.json)) | Origem das cargas reconhecidas |
| K1 | CNCT, 4ª edição (2020), [CSV oficial](evidencias/2026-12-30/cnct-catalogo-oficial-2026-12-30.csv) baixado em 30/12/2026; [tabela derivada](evidencias/2026-12-30/cnct-4ed-cursos.csv) | 218 cursos: eixo, área, carga mínima, ambientes |
| K2 | CNCST, 4ª edição (2024), [CSV oficial](evidencias/2026-12-30/cncst-catalogo-oficial-2026-12-30.csv) baixado em 30/12/2026; [tabela derivada](evidencias/2026-12-30/cncst-4ed-cursos.csv) | 153 cursos: idem, mais código Cine Brasil |
| B2 | Planilha "Matriz Orçamentária Ifes 2026: cursos e impacto", derivada de B, 276 linhas. Não pública, fora do Git | Peso, carga e MT observados por tipo |
| RMO | [Fonte canônica](matriz-orcamentaria.md): RMO-008 a 015, 056, 066, 067, 073 | Regra de produção da MT |

Classificação de cada afirmação, na convenção da fonte canônica (§ 0.2 de lá):

| Rótulo | Significado | Na linguagem do pedido |
|---|---|---|
| **NORMATIVA** | Escrito em N2 e N3, lido na cópia preservada | Regra oficial comprovada |
| **OBSERVADO** | Visto em cadastro ou demonstrativo, sem dispositivo que o imponha | Valor observado nos dados |
| **DERIVADA** | Aritmética sobre regras identificadas e premissas declaradas | — |
| **HIPÓTESE** | Interpretação ou valor típico não comprovado | Hipótese a validar |
| **NÃO DETERMINADA** | As fontes não permitem estabelecer | Lacuna |

Vigência: N2 regeu os exercícios de 2023 a 2026. N3 foi publicada em 12/03/2026 e revogou N2. O texto dos critérios de peso é o mesmo nas duas. A prática observada (B, B2, C5) é do exercício 2026, ano-base 2024, anterior a N3.

## 3. Os atributos de uma oferta hipotética

| # | Atributo | O que determina | Origem do valor | Critério |
|---|---|---|---|---|
| PO-01 | Tipo de curso | Regra de peso, carga reconhecida, nível na PNP, percentual legal a que conta | Escolha do gestor | Matriz e PNP |
| PO-02 | Peso do curso | Multiplicador da matrícula total | Cadastro da Comissão; estimativa pelo catálogo; ou premissa (§ 7) | Só Matriz |
| PO-03 | Bônus agropecuária | Multiplicador de 1,5 | Marcação por curso no cadastro | Só Matriz |
| PO-04 | Modalidade e financiamento | Fator sobre o valor da matrícula (1; 0,8; 0,25; 0,08). Na PNP, se a matrícula conta | Escolha do gestor | Matriz e PNP, com regras diferentes |
| PO-05 | Carga horária do curso (PPC) | Entra pelo menor valor entre ela e a reconhecida | Projeto do curso | Só Matriz |
| PO-06 | Carga horária reconhecida | Horas que a matriz aceita | Catálogo ou cadastro, por tipo (§ 4.2) | Matriz. Na PNP a carga só pesa em FIC |
| PO-07 | Duração | Divide a carga: define a intensidade anual | Projeto do curso | Só Matriz |
| PO-08 | Ingressantes por período e periodicidade | Estoque de alunos em cada ano-base | Premissa de cenário | Comum |
| PO-09 | Ano e semestre de início | Em que ano-base o efeito aparece e em que exercício rende | Decisão | Comum |

Três atributos não estão na lista do pedido e são necessários: o **bônus agropecuária** (PO-03), a **condição Proeja**, que muda o peso para 2,5 em qualquer habilitação, e as **premissas de trajetória** (ocupação, evasão, retenção, conclusão). Sem estas últimas só se calcula o regime pleno sem evasão. A [visão](../produto/visao-prumo.md) já determina que, em oferta nova, essas premissas sejam emprestadas de oferta equivalente e marcadas como empréstimo.

## 4. Tabela genérica de referência: Matriz CONIF

### 4.1. Peso do curso, por tipo

| Tipo de curso | Regra de peso | Valores | Classificação | Evidência observada |
|---|---|---|---|---|
| Técnico subsequente | Critério de referência: 1 laboratório, 1,0; 2, 1,5; 3, 2,0; 4 ou mais, 2,5 | 1,0 a 2,5 | NORMATIVA | B2: 16 linhas, pesos 1,0, 1,5 e 2,5 |
| Técnico concomitante | Mesmo critério | 1,0 a 2,5 | NORMATIVA | B2: 18 linhas, os quatro pesos |
| Técnico integrado | Mesmo critério, com piso 1,5 | 1,5 a 2,5 | NORMATIVA | B2: 25 linhas, nenhuma abaixo de 1,5. Administração e Portos valem 1,5 no integrado e 1,0 nas outras formas |
| Técnico Proeja | 2,5 fixo | 2,5 | NORMATIVA | B2: 5 de 5. Guia de Turismo vale 1,0 no subsequente e 2,5 no Proeja |
| Tecnólogo | "Verticalização a partir do critério de referência" | 1,0 a 2,5 | NORMATIVA no princípio; valor por curso no cadastro | C6: os quatro pesos; B2: 6 linhas |
| Bacharelado | Mesma regra do tecnólogo | 1,0 a 2,5 | NORMATIVA no princípio; valor por curso no cadastro | C6: 219 de 355 linhas em 2,5; B2: 20 de 24 em 2,5 |
| Licenciatura | 2,5 fixo | 2,5 | NORMATIVA | C6 (PLOA 2025): 311 de 311; B2: 14 de 14 |
| Especialização | "Indicação de peso a partir dos critérios de referência" | 1,0 a 2,5 | NORMATIVA no princípio; valor por curso no cadastro | C6: 536 de 743 em 1,0; B2: 17, 1, 20 e 12 linhas nos quatro pesos |
| Mestrado acadêmico e profissional | 2,5 mais 50% | 3,75 | NORMATIVA | C6: 151 de 152; B2: 14 de 14 |
| Doutorado | 2,5 mais 50% | 3,75 | NORMATIVA | C6: 34 de 34; B2: 3 de 3 |
| FIC | 1,0 fixo | 1,0 | NORMATIVA | C6: 12.833 de 12.833; B2: 94 de 94 |
| FIC Proeja | 2,5 | 2,5 | OBSERVADO, coerente com a regra do Proeja | B2: 5 de 5 |
| FIC integrado | 1,5 | 1,5 | HIPÓTESE (piso do integrado estendido) | B2: 1 linha |
| Especialização técnica | 1,0 | 1,0 | OBSERVADO; as portarias não a citam | C6: 7 de 7; B2: 1 de 1 |
| Educação básica não profissional | Básico e fundamental I, 2,0; fundamental II e médio, 1,5 | 1,5 e 2,0 | NORMATIVA | C6: todas as linhas |

Fonte das regras: N2 e N3, Anexo, item 1, "Critérios utilizados como referência para os pesos dos cursos" e "Divisão dos Pesos". Contagens de C6 e B2 no [resultado](evidencias/2026-12-30/resultado-parametros-oferta.txt) e no [manifesto](evidencias/2026-12-30/manifesto.json).

### 4.2. Carga horária reconhecida, por tipo

A matriz usa o menor valor entre a carga do ciclo e a carga reconhecida (RMO-014, RMO-066). Horas do projeto de curso acima da reconhecida não rendem. A portaria da matriz só diz que a carga é "ajustada de acordo com o Catálogo"; o valor por tipo é **OBSERVADO** no cadastro. A última coluna registra a norma educacional que origina cada número.

| Tipo de curso | Carga reconhecida na matriz | Evidência | Norma de origem e situação |
|---|---|---|---|
| Técnico subsequente e concomitante | 800, 1.000 ou 1.200 h | B2: 34 de 34 linhas iguais ao CNCT; C6 (PLOA 2027): 133 de 135 cursos | CNCT. A Resolução CNE/CP nº 2/2026, art. 29, fixa essas três cargas "conforme definido no CNCT". **Confirmada** |
| Técnico integrado | 3.000, 3.100 ou 3.200 h, para habilitação de 800, 1.000 ou 1.200 h | B2: 25 de 25 | A escala está na Resolução CNE/CEB nº 6/2012, art. 27, **revogada em 2021**. As normas seguintes (CNE/CP nº 1/2021, art. 26; CNE/CP nº 2/2026, art. 29, § 2º, em vigor desde 24/11/2026) fixam piso único de 3.000 h. O cadastro da matriz conserva a escala antiga: é **convenção herdada**, não norma vigente |
| Técnico Proeja integrado | 2.400 h, para qualquer habilitação | B2: 5 de 5 | Decreto nº 5.840/2006, art. 4º: mínimo de 2.400 h. Em vigor. **Confirmada** |
| Tecnólogo | 1.600, 2.000 ou 2.400 h | B2: 6 de 6; C6 (PLOA 2027): 68 de 68 | CNCST. **Confirmada** |
| Bacharelado | 2.400 a 4.000 h, por curso | C6: 3.600 (168 linhas), 2.400 (55), 3.200 (43), 3.000 (31), 4.000 (31), 2.700 (15), 3.700 (5); B2: 2.400, 3.000, 3.200 e 3.600 | Resolução CNE/CES nº 2/2007, quadro anexo (2.400, 2.700, 3.000, 3.200, 3.600, 3.700 e 4.000 h; 2.700 é Comunicação Social e Cinema, 3.700 é Direito), e nº 4/2009 para a saúde. Em vigor. **Confirmada** |
| Licenciatura | 3.200 h | C6: 290 de 311; B2: 14 de 14 | Resolução CNE/CP nº 4/2024, art. 14, § 1º: mínimo de 3.200 h em 4 anos. Em vigor desde 01/07/2024. **Confirmada** |
| Especialização | 360 h | C6: 740 de 743; B2: 50 de 50 | Resolução CNE/CES nº 4/2026, art. 4º, I, em vigor desde 11/12/2026; antes, CNE/CES nº 1/2018. **Confirmada** |
| Mestrado | 360 h | C6: 150 de 152; B2: 14 de 14 | **Nenhuma norma.** A Resolução CNE/CES nº 7/2017 não fixa horas. Convenção do cadastro |
| Doutorado | 460 h no cadastro | C6: 460 em 21 linhas, vazio em 13; B2: 465, 840 e 885 h em três ciclos do mesmo programa | **Nenhuma norma.** NÃO DETERMINADA |
| FIC | A do próprio ciclo | B2: de 5 a 1.400 h; C6: carga zero ou vazia em 6.047 de 6.542 linhas | Decreto nº 5.154/2004, art. 3º, § 1º: formação inicial com mínimo de 160 h. O guia de cursos FIC do MEC (4ª edição, 2016) segue sem substituto localizado |
| Especialização técnica | Sem padrão | C6: 160 e 300 h; B2: 1.000 h em uma linha | NÃO DETERMINADA |

Leitura das normas: resoluções do CNE conferidas no texto; os dois decretos foram lidos por extração automática da página do Planalto e merecem conferência visual antes de citação formal.

### 4.3. Modalidade e financiamento: norma e planilha

| Situação | Norma (N2 e N3) | Fator no denominador de B, 2026 | Valor unitário aplicado em B, 2026 | Matrícula total da Rede em B |
|---|---|---|---|---|
| Presencial | 1,00 | 1,00 | R$ 1.220,40 | 1.371.415 |
| EaD com financiamento próprio | 0,80 | 0,80 | R$ 976,32 (0,80) | 72.598 |
| EaD com financiamento externo | 0,25 | 0,25 | R$ 76,27 (**0,0625**) | 66.308 |
| MOOC | 0,08 em N3; N2 não trata | 0 | Sem chave de preço: **zero** | 23.140 |

O fator incide sobre o **valor** da matrícula, não sobre a matrícula total. Uma oferta presencial e a mesma oferta a distância com recursos próprios geram a mesma MT; a segunda vale 80% em reais de referência.

Duas diferenças entre a norma e a planilha do Ifes de 2026, ambas **OBSERVADAS** nas fórmulas de B (aba Parâmetros):

- **EaD externo.** O valor da matrícula presencial foi calculado com EaD externo a 0,25 no denominador, mas o valor unitário pago ao EaD externo foi dividido por quatro outra vez (`=D14*E10/4`): 6,25% do presencial. A fonte canônica trata isso como anomalia de B (RMO-040); o demonstrativo do IFMT do mesmo exercício fecha com 25% (RMO-063).
- **MOOC.** Em 2026, anterior a N3, B não monetizou MOOC e o IFMT pagou a 80% fora do montante de Funcionamento (RMO-041, RMO-067). N3 fixa 8%.

Para simular: a norma (1; 0,80; 0,25; 0,08) é o padrão de 2027 em diante; os fatores de B servem só para reproduzir o Ifes de 2026.

### 4.4. Bônus agropecuária

Multiplica a MT por 1,5 quando o curso está marcado como de agropecuária no cadastro da Comissão. **NORMATIVA** (N2 e N3, Etapa 3; RMO-011).

Enquadramento **OBSERVADO** em C6 (PLOA 2027): 16 cursos técnicos e 10 tecnólogos. Quase todos são do eixo Recursos Naturais, nas áreas de Produção Agrícola e Pecuária, Pesca e Aquicultura e Silvicultura. Entram ainda Agroindústria, Viticultura e Enologia, Açúcar e Álcool e Produção Sucroalcooleira, de outros eixos. Mineração e Geologia, embora de Recursos Naturais, não recebem. O eixo não decide: a marcação é por curso.

Combinação com stricto sensu: **NÃO DETERMINADA**. O 3,75 já contém bonificação própria (RMO-012).

### 4.5. Do peso à matrícula total: a intensidade anual

Para um ciclo regular de um ano ou mais, em ano-base completo, a regra de produção da MT (RMO-066) reduz-se a:

```text
MT por matrícula-ano = [ min(CH do ciclo, CH reconhecida) / (duração em anos × 800) ] × peso × (1,5 se agro)
```

O termo entre colchetes é a **intensidade anual**: quantas vezes 800 horas o curso percorre por ano. **DERIVADA** de RMO-066.

| Tipo, carga e duração (duração é HIPÓTESE) | Intensidade | Peso | MT por aluno-ano | Observado no Ifes 2026 (B2), MT por aluno |
|---|---|---|---|---|
| Técnico integrado, 3.200 h em 3 anos | 1,33 | 1,5 a 2,5 | 2,00 a 3,33 | 2,86 |
| Técnico integrado, 3.000 h em 3 anos | 1,25 | 1,5 | 1,88 | — |
| Técnico Proeja, 2.400 h em 3 anos | 1,00 | 2,5 | 2,50 | 1,60 |
| Licenciatura, 3.200 h em 4 anos | 1,00 | 2,5 | 2,50 | 2,00 (presencial) |
| Bacharelado, 3.600 h em 5 anos | 0,90 | 1,0 a 2,5 | 0,90 a 2,25 | 1,68 |
| Técnico subsequente ou concomitante, 1.200 h em 1,5 ano | 1,00 | 1,0 a 2,5 | 1,00 a 2,50 | 1,15 e 1,22 |
| Tecnólogo, 2.400 h em 3 anos | 1,00 | 1,0 a 2,5 | 1,00 a 2,50 | 1,13 (presencial) |
| Especialização, 360 h em 1,5 ano | 0,30 | 1,0 a 2,5 | 0,30 a 0,75 | 0,46 (presencial) |
| Mestrado, 360 h em 2 anos | 0,225 | 3,75 | 0,84 | 0,56 (profissional, presencial) |
| Doutorado, 460 h em 4 anos | 0,14 | 3,75 | 0,54 | 0,79 |
| FIC de 160 h, inteiro no ano-base | 0,20 por matrícula | 1,0 | 0,20 por matrícula | 0,07 (presencial) |

A coluna observada é o estoque real: inclui bônus agro, retidos a um quarto, ciclos que começam ou terminam no meio do ano e a mistura de pesos de cada tipo. Serve para conferir a ordem de grandeza, não para validar a coluna teórica.

**Exemplo, com a oferta da interface proposta.** Técnico subsequente, 2 laboratórios, presencial, 3 semestres, 40 ingressantes por semestre, 1.200 horas (premissa; o exemplo original não fixou a carga).

| Grandeza | Valor | Natureza |
|---|---|---|
| Peso | 1,5 | Regra, se o curso tiver 2 laboratórios no critério da Comissão |
| Ingressantes por ano | 80 | Premissa |
| Alunos simultâneos em regime pleno, sem evasão | 120 | Derivado: 40 × 3 semestres |
| Intensidade anual | 1.200 / (1,5 × 800) = 1,00 | Derivado |
| MT em regime pleno | 120 × 1,00 × 1,5 = **180** | Derivado |
| Primeiro ano letivo (40 no 1º semestre, 80 no 2º) | 60 alunos-ano → 90 de MT | Derivado |
| Referência de Funcionamento, ao preço de 2026 (R$ 1.220,40 por MT) | cerca de R$ 220 mil por ano em regime | Estimativa condicional: preço e Rede de 2026 mantidos; não é receita do campus |
| Quando rende, se iniciar em 2027 | Ano-base 2027 parcial, lido no exercício 2029; regime pleno no ano-base 2028, lido em 2030 | Prática de 2026: exercício = ano-base + 2 (RMO-070) |

A mesma entrada numa especialização de 360 horas e peso 1,5 dá 120 × 0,30 × 1,5 = 54 de MT: menos de um terço, com o mesmo peso e o mesmo número de alunos. A diferença está na carga horária, não no peso.

### 4.6. Exceções e tratamentos específicos

| Caso | Tratamento | Referência |
|---|---|---|
| Ciclo com menos de 365 dias (FIC e outros) | MT = carga reconhecida / 800 × fração do ciclo dentro do ano-base × peso | RMO-066 |
| Aluno retido após o fim previsto | Metade dos dias e metade da matrícula, por até três anos; FIC retido vale zero | RMO-015, RMO-073 |
| Carga do projeto acima da reconhecida | Não conta | RMO-014 |
| Carga do ciclo abaixo da reconhecida | Conta a do ciclo | RMO-066 |
| Proeja | Peso 2,5 e carga própria, qualquer que seja a habilitação | § 4.1, § 4.2 |
| Integrado de habilitação com 1 laboratório | Peso sobe a 1,5 | N2, N3 |
| Mesmo curso com dois pesos no cadastro | Ocorre em 66 de 318 nomes de técnico em C6 (PLOA 2025), que acumula versões. Em B2, três especializações aparecem com 1,0 e 2,0 | § 6.3 |
| Curso fora do catálogo (experimental) | Sem regra; depende de cadastro | LP-05 |
| Texto das portarias × prática de 2026 | Quatro divergências na produção da MT, já registradas | L-24 da fonte canônica |

## 5. Critérios da PNP, separados dos da Matriz

Norma vigente: Portaria Setec/MEC nº 146/2021, com os conceitos da Portaria MEC nº 1.162/2018.

```text
Mateq = Mat × fech × fec                                   (Portaria 146, art. 2º)
fech  = 1 em todo curso, exceto qualificação profissional  (art. 2º, § 1º)
fech  = carga mínima regulamentada ÷ 800 h, em FIC         (art. 2º, § 2º)
fec   = fator de esforço de curso, tabela do Anexo II
RAP   = (Mateq de graduação × 20/18 + Mateq dos demais) ÷ professores equivalentes   (art. 5º)
```

O fator de esforço vem de [tabela por curso](evidencias/2026-12-30/pnp-fec-portaria-146-2021.csv): 492 linhas. Qualificação profissional vale 1,100; especialização, mestrado e doutorado, 1,000; técnicos, tecnólogos, licenciaturas e bacharelados, de 1,000 a 1,500 conforme o curso (Técnico em Administração 1,008; Informática 1,053; Mecânica 1,247; Enfermagem 1,500). A coluna de fator de esforço do cadastro C6 traz esses mesmos valores.

**O guia de 2018 está superado em dois pontos** que a primeira versão deste documento reproduzia: não há mais fator de nível de curso na matrícula equivalente, e a carga horária dividida pela duração deixou de ser usada nos cursos regulares. A mudança aparece nos dados entre os anos-base 2020 e 2021 e quebra a série ([estudo da PNP](../analises/prumo-pnp-inteligencia-comparativa-exploratoria.md), § 2.4). Em 2025, a razão entre matrícula equivalente e matrícula é 1,00 em especialização e mestrado, 1,04 a 1,10 em técnicos e graduação e 0,07 a 0,24 em FIC.

| Aspecto | Matriz CONIF (N2, N3) | PNP (Portaria 146/2021) |
|---|---|---|
| Medida | Matrícula total (MT) | Matrícula equivalente (Mateq) |
| Para que serve | Bloco de Funcionamento e base da Reitoria | Percentuais legais e relação aluno-professor, que alimentam o bloco de Qualidade |
| Carga horária | Menor entre a do ciclo e a reconhecida, dividida pelos dias reais do ciclo | **Não pesa** em curso regular; em FIC, carga mínima ÷ 800 |
| Ponderador do curso | Peso por infraestrutura (1,0 a 3,75), cadastro da Comissão | Fator de esforço (1,000 a 1,500), tabela publicada |
| Nível do curso | Embutido no peso (licenciatura 2,5; stricto 3,75) | Só na relação aluno-professor: graduação × 20/18 |
| Bônus agropecuária | 1,5 | Não existe |
| Financiamento externo | Conta, a 25% do valor | Calculado em separado (art. 7º). Formação de professores só conta matrícula sem financiamento externo |
| Retidos | Um quarto, por até três anos; depois zero | Contam inteiros enquanto estiverem em curso; não há jubilamento |
| FIC | Peso 1,0; conta em Funcionamento; retido vale zero | Fator de esforço 1,1; excluída do índice de eficiência usado na Matriz |
| Onde está o valor por curso | Cadastro da Comissão de Pesos e Bonificação: **não publicado** | Anexo II da Portaria 146/2021: **publicado** |
| Sigla FECH | "Fator de Equalização de Carga Horária", por ciclo e dias | "Fator de Equiparação de Carga Horária", igual a 1 fora de FIC. **Mesma sigla, coisas diferentes** |

Consequências para a simulação:

- **Uma oferta tem dois perfis de ponderação.** Um aluno de especialização de 360 horas vale 1,0 de matrícula equivalente na PNP e de 0,3 a 0,7 de matrícula total na Matriz. Um aluno de técnico integrado em Mecânica vale 1,25 na PNP e 3,33 na Matriz.
- **O tipo de curso decide a que percentual legal a oferta conta:** técnico de nível médio para os 50%, formação de professores para os 20%, Proeja para a EJA. Isso é critério da PNP, lido pela Matriz no bloco de Qualidade. Não depende de peso.
- **O perfil PNP de uma oferta pode ser homologado hoje:** a tabela de fator de esforço é pública. O perfil da Matriz ainda não pode.

Trajetória, retenção e eficiência estão em [trajetória e coortes](trajetoria-e-coortes.md).

## 6. Catálogos nacionais

### 6.1. O que cada catálogo oferece

| | CNCT (K1) | CNCST (K2) |
|---|---|---|
| Edição | 4ª, 2020, "versão vigente"; atualizada no próprio portal | 4ª, Portaria MEC nº 514/2024; portal alterado em 17/11/2026 |
| Cursos no CSV | 218 linhas, 215 denominações | 153 |
| Eixos e áreas | 13 eixos, 35 áreas tecnológicas | 13 eixos, 36 áreas |
| Carga mínima | 800 h (51 cursos), 1.000 h (24), 1.200 h (143) | 1.600 h (54), 2.000 h (17), 2.400 h (82) |
| Infraestrutura mínima | Texto livre, um item por linha | Idem |
| Identificador | Só a denominação; o serviço do portal tem um número interno | Código Cine Brasil, que não é único (128 códigos para 153 cursos) |
| Outros campos | Perfil de conclusão, pré-requisitos, itinerários, campo de atuação, ocupações da CBO, legislação profissional | Os mesmos |
| Arquivos auxiliares | Tabela de convergência (cursos que mudaram de nome), tabela de submissão, registro de alterações | Os mesmos |

Itens "Laboratório" por curso técnico: nenhum em 3 cursos, um em 49, dois em 51, três em 33, quatro ou mais em 82.

### 6.2. A contagem de laboratórios determina o peso?

Teste: aplicar as quatro faixas da portaria à contagem extraída do catálogo e comparar com o peso cadastrado. Três formas de contar:

- **V1:** só as linhas que começam por "Laboratório".
- **V2:** V1, contando em dobro as linhas no plural ("Laboratórios de…").
- **V3:** V1 mais os demais ambientes especializados (oficina, unidade didática, ateliê, estúdio, planta-piloto, equipamentos de campo), isto é, tudo menos a biblioteca.

| Comparação | Cursos com peso único | V1 | V2 | V3 |
|---|---|---|---|---|
| CNCT × C6, aba PLOA 2027, técnicos | 134 | 104 (78%) | 106 (79%) | **127 (95%)** |
| CNCT × C6, aba PLOA 2025, técnicos | 94 | 74 (79%) | 74 (79%) | 80 (85%) |
| CNCT × Ifes 2026, concomitante e subsequente | 24 | 19 (79%) | 19 (79%) | 22 (92%) |
| CNCST × C6, aba PLOA 2027, tecnologia | 67 | 55 (82%) | 55 (82%) | 58 (87%) |
| CNCST × C6, aba PLOA 2025, tecnologia | 49 | 43 (88%) | 43 (88%) | 44 (90%) |

Em V1, o cadastro fica acima do previsto em 26 dos 30 casos divergentes. Quase sempre é um curso com ambientes que o catálogo não chama de laboratório: Agropecuária tem 3 laboratórios e unidades didáticas de produção, e vale 2,5; Logística tem 1 laboratório e um acervo de vídeos, e vale 1,5.

Em V3 restam sete divergências. Seis têm peso 1,0 no cadastro onde o catálogo indicaria 2,0 ou 2,5 (Veterinária, Fabricação Mecânica, Infraestrutura Escolar, Laboratório de Ciências da Natureza, Design de Moda, Guia de Turismo). O padrão sugere cursos não avaliados pela Comissão, que ficaram com o peso mínimo (**HIPÓTESE**). A sétima é Alimentos, cadastrado em 2,5 com 3 ambientes.

Verificação cruzada: os pesos do Ifes 2026 coincidem com o cadastro C6 (PLOA 2027) em 16 de 16 cursos concomitantes, 16 de 16 subsequentes, 5 de 5 tecnólogos, 23 de 23 bacharelados e 12 de 12 licenciaturas com par. As 49 especializações do Ifes não têm par: o nome de especialização é próprio de cada instituição.

### 6.3. Resposta: depende de cadastro homologado

A correlação **não é determinística**. O critério é quase reproduzível pelo catálogo, mas o peso efetivo é o do cadastro. Cinco razões:

1. **A norma diz que é cadastro.** N2 e N3 listam, entre os dados da Matrícula Total, "Peso do Curso (baseado em levantamento efetuado pela Comissão de Pesos e Bonificação)" e "Curso de Agropecuária – sim ou não", com a mesma origem.
2. **A fotografia do catálogo não é identificável.** As portarias citam "CNCT 2022". O portal não lista edição desse ano: a vigente é a 4ª, de 2020, alterada no próprio portal por atos de 2024 e 2025. Os ambientes de um curso hoje podem não ser os que a Comissão leu.
3. **"Laboratório profissionalizante" não está definido.** O melhor ajuste (V3) conta oficinas e unidades didáticas, que o texto da portaria não menciona.
4. **O cadastro acumula versões.** Em C6 (PLOA 2025), 66 de 318 nomes de curso técnico têm mais de um peso; 28 de 130 nos tecnólogos; 15 de 84 nos bacharelados.
5. **Para tecnólogo, bacharelado e especialização não há contagem prevista.** A regra é "verticalização" ou "indicação". O eixo dá a tendência, não o valor: em C6, bacharelados de Gestão e Negócios valem 1,0 em 21 de 21 linhas e os de Controle e Processos Industriais valem 2,5 em 34 de 34, mas os de Informação e Comunicação se dividem entre 1,5 (14), 2,5 (13), 2,0 (4) e 1,0 (1).

### 6.4. Viabilidade de incorporar os catálogos inteiros

**Viável**, com quatro condições:

| Condição | Detalhe |
|---|---|
| Obtenção manual | Os portais devolvem 403 a acesso por script (proteção contra automação). O CSV se baixa pelo navegador, no menu Downloads de cada portal |
| Versão registrada | Guardar o arquivo com data, hash e a edição declarada. Os originais do CNCT e do CNCST de 30/12/2026 estão na pasta de evidências, e o [script de derivação](evidencias/2026-12-30/derivar_catalogo.py) refaz as duas tabelas enxutas byte a byte |
| Chave própria | Não há identificador oficial estável no CSV. A chave prática é a denominação normalizada, ligada à tabela de convergência para nomes antigos |
| Leitura da infraestrutura | Texto livre, com plural, grafias variantes ("Labotarório" em 37 linhas) e ambientes que não são laboratório. A contagem é uma interpretação e deve ser gravada como tal, com a variante usada |

O que o catálogo fornece com segurança: denominação, eixo, área, carga mínima. O que fornece como estimativa: o peso, pela contagem V3. O que não fornece: bônus agro, peso homologado, fator de esforço da PNP.

### 6.5. Cadastro histórico e cadastro homologado

O arquivo público C6 tem duas abas de natureza diferente, e nenhuma é o cadastro homologado do exercício:

| | Aba "PLOA 2025" | Aba "Cópia de PLOA 2027" | Cadastro homologado do exercício |
|---|---|---|---|
| O que é | Cadastro nacional **histórico**: 16.108 linhas com identificador, acumulando versões do mesmo curso | Cópia de trabalho, 907 linhas, um peso por curso e tipo em quase todos os casos | O levantamento da Comissão de Pesos e Bonificação que a portaria cita |
| Sinal de versão | 66 de 318 nomes de técnico com mais de um peso | 2 de 888 chaves com mais de um peso | — |
| Uso aqui | Distribuições por tipo e eixo; regras de peso fixo | Comparação curso a curso | **Não localizado** |
| Proveniência | Planilha vinculada pela página de orçamento do IFMT | A mesma; pesos 1,5 e 2,5 corrompidos em datas e recuperados | Conif, Forplan ou Setec |

O que a comparação de 72 em 72 sustenta: nos cursos técnicos, tecnólogos, bacharelados e licenciaturas do Ifes com par na aba de 2027, o peso usado na matriz de 2026 é o que consta ali. O que ela **não** sustenta: que a aba seja o cadastro homologado; que valha para as 49 especializações do Ifes, que não têm par; que valha para outras instituições; que valha para 2027.

### 6.6. Fontes complementares para os demais tipos

| Tipo | Denominação e carga | Peso | Situação |
|---|---|---|---|
| Bacharelado | Cadastro e-MEC; Resoluções CNE/CES nº 2/2007 e nº 4/2009 | Cadastro da Comissão | Carga confirmada; sem catálogo de infraestrutura |
| Licenciatura | Resolução CNE/CP nº 4/2024 | 2,5 fixo | Basta o tipo |
| Especialização | Sem catálogo; Resolução CNE/CES nº 4/2026 para o mínimo de 360 h | Cadastro da Comissão | Nova oferta sem par no cadastro exige premissa |
| Mestrado e doutorado | Plataforma Sucupira (Capes) | 3,75 fixo | Basta o tipo; carga reconhecida é convenção do cadastro |
| FIC | Guia de cursos FIC do MEC (4ª edição, 2016) | 1,0 fixo | Basta o tipo e a carga do curso |
| Todos | — | **Cadastro da Comissão de Pesos e Bonificação, por exercício** | Não localizado em versão homologada |
| Todos, lado PNP | Portaria Setec nº 146/2021, Anexo II | — | **Fechado:** tabela gravada nas evidências |

## 7. Avaliação da proposta de 30/12/2026

A proposta tem duas partes: uma tabela genérica por tipo e uma interface de "nova oferta hipotética" com duas entradas, genérica e por catálogo.

**O que se confirma.** A direção está certa: a oferta genérica como modelo fundamental e o catálogo como facilitador de preenchimento. As faixas por laboratório, o piso do integrado, as cargas de 800, 1.000 e 1.200 horas, as de 1.600, 2.000 e 2.400 do tecnólogo, o 2,5 da licenciatura e do Proeja e o 3,75 do stricto sensu conferem com norma e dados.

**O que se corrige na tabela.**

| Linha da proposta | Correção |
|---|---|
| Nota de rodapé: pesos específicos seriam "referências observadas na Matriz 2026 do Ifes" | Licenciatura, Proeja, FIC e stricto sensu são regra escrita nas duas portarias. Observados são só especialização técnica, FIC Proeja e FIC integrado |
| FIC com peso de 1,0 a 2,5 | FIC é 1,0. O 2,5 é do FIC Proeja; o 1,5 aparece numa única linha de FIC integrado |
| Tecnólogo nas colunas de laboratórios | A portaria liga a contagem ao curso técnico. Para tecnólogo vale "verticalização"; a contagem no CNCST acerta 82% a 87% e deve ser tratada como estimativa |
| Técnico integrado com 3.000 a 3.200 h | São três valores exatos: 3.000, 3.100 e 3.200, conforme a habilitação |
| Bacharelado com carga "variável" | Sete valores no cadastro, de 2.400 a 4.000 h |
| Coluna "Labs (ref.)" da planilha de origem | Foi inferida do peso. Não comprova quantos laboratórios o curso tem; o CNCT mostra casos em que a inferência falha |
| Ausentes | Bônus agropecuária, fatores de modalidade com MOOC, duração e intensidade anual |

**O que se ajusta na interface.**

1. **Mostrar a MT por aluno-ano ao lado do peso.** O campo "Peso do curso 1,50" isolado leva a comparar ofertas pelo número errado (§ 4.5).
2. **"Laboratórios exigidos" só determina peso em curso técnico.** Nos demais tipos o campo deve ser o próprio peso, com a origem declarada. Para o técnico, o rótulo mais fiel é "ambientes especializados exigidos".
3. **Carga reconhecida é consequência, não entrada livre.** Sai do tipo e do catálogo; a carga do projeto é outro campo, e vale a menor.
4. **Acrescentar agropecuária e Proeja** como marcações, e as premissas de trajetória como bloco próprio, com origem emprestada.
5. **"Capacidade em regime pleno, sem evasão"** deve vir acompanhada do ano-base em que o regime se completa e do exercício que o lê.

**Três origens para o peso, sempre visíveis.** Decorre do princípio "todo número carrega natureza e origem":

| Origem | Quando | Natureza exibida |
|---|---|---|
| Cadastro da Comissão, do exercício | O curso existe no cadastro | Fato |
| Critério de referência aplicado ao catálogo (V3) | Curso do catálogo sem cadastro, ou oferta genérica com número de ambientes informado | Estimado; aderência de 95% nos técnicos |
| Informado pelo gestor | Bacharelado, especialização ou curso fora do catálogo, sem par no cadastro | Premissa |

## 8. Consequências para o modelo de domínio

Sem implementar nada, o conhecimento acima pede cinco estruturas, todas versionadas por exercício ou edição, conforme a regra "regras orçamentárias são versionadas por exercício" da visão:

| Estrutura | Conteúdo | Hoje |
|---|---|---|
| Regra de peso por tipo | § 4.1, com vigência (N2, N3) | [parametros-oferta.json](evidencias/2026-12-30/parametros-oferta.json), versão 0.1.0 |
| Regra de carga reconhecida por tipo | § 4.2 | Idem |
| Catálogo de cursos | Denominação, eixo, área, carga mínima, ambientes; por edição e data de leitura | Tabelas derivadas K1 e K2 |
| Cadastro de pesos | Curso, tipo, peso, agro; por exercício, com origem | C6, não homologado |
| Perfil PNP por curso | Fator de esforço e percentual legal a que conta | § 5 e a [tabela da Portaria 146/2021](evidencias/2026-12-30/pnp-fec-portaria-146-2021.csv) |

A oferta hipotética genérica e a oferta de catálogo são a mesma entidade Oferta. A segunda só chega com os atributos PO-02, PO-03 e PO-06 preenchidos e com a origem de cada um registrada. O motor não precisa distinguir as duas.

Nada disso é específico do Ifes. Normas, catálogos e cadastro são nacionais. Do Ifes há só a conferência (B2) e as premissas de trajetória.

## 9. Lacunas

| ID | Lacuna | Situação em 30/12/2026 |
|---|---|---|
| LP-01 | Cadastro homologado da Comissão de Pesos e Bonificação, por exercício | **Aberta.** Sem ele, o peso por curso é "estimado", nunca "homologado" (§ 6.5) |
| LP-02 | Fotografia do catálogo usada pela Comissão ("CNCT 2022") | **Aberta.** Não há edição de 2022. A 4ª edição é documento vivo, com data de "alteração de conteúdo"; a expressão designaria o estado do catálogo em 2022 (HIPÓTESE) |
| LP-03 | Definição de "laboratório profissionalizante" | **Aberta.** A variante V3 é a que melhor se ajusta, mas é interpretação |
| LP-04 | Normas de origem das cargas horárias | **Fechada** para técnico, Proeja, tecnólogo, bacharelado, licenciatura e especialização (§ 4.2). Achado: a escala do integrado vem de norma revogada |
| LP-05 | Peso e carga de curso fora de catálogo, de especialização técnica e de FIC integrado | **Aberta.** Uma ou poucas ocorrências |
| LP-06 | Carga reconhecida de mestrado e doutorado | **Esclarecida:** não há norma; é convenção do cadastro. O valor do doutorado segue indeterminado |
| LP-07 | Metodologia vigente da PNP | **Fechada** (§ 5): Portaria Setec nº 146/2021 e guia de 2026 |
| LP-08 | Durações típicas por tipo | **Aberta.** A PNP não informa duração; vem do projeto do curso |
| LP-09 | Bônus agro combinado com stricto sensu | **Aberta** |
| LP-10 | Originais dos CSV dos catálogos | **Fechada para o CNCT**, gravado e rederivado. **Fechada para o CNCST**: o CSV oficial foi gravado e reproduz a tabela derivada byte a byte. O PDF recebido no mesmo dia é a 1ª edição, de dezembro de 2006 (94 cursos lidos), não a vigente. Das 84 denominações que persistem, 80 mantêm a carga mínima; a contagem de laboratórios de 2006 explica os pesos pior que a de 2024 (71% a 76%, contra 82% a 87%) |
| LP-11 | Regime de 2027 em diante: prática de 2026 ou texto de N3 | **Aberta**; é a L-24 da fonte canônica |
| LP-12 | Carga reconhecida do integrado depois da Resolução CNE/CP nº 2/2026 | **Nova.** O cadastro usa 3.000, 3.100 e 3.200 h; a norma vigente tem piso único de 3.000 h. Não se sabe se a Comissão vai rever |

## 10. Decisões necessárias

| # | Decisão | Recomendação |
|---|---|---|
| D1 | Pedir o cadastro homologado de pesos e de agropecuária do exercício à PROAD do Ifes ou ao Forplan | Sim. É a única forma de fechar LP-01 e LP-02 |
| D2 | Que contagem usar quando o curso não está no cadastro | V3, todo ambiente especializado menos a biblioteca, sempre exibida como estimativa |
| D3 | Versionar no repositório os CSV originais dos catálogos | Feito para os dois catálogos |
| D4 | Durações padrão por tipo | Confirmar com o registro acadêmico; até lá, a duração é campo obrigatório sem padrão silencioso |
| D5 | O que fazer com tipos sem regra (especialização técnica, FIC integrado, doutorado) | Aceitar só com peso e carga informados como premissa |
| D6 | Incorporar à fonte canônica a confirmação de que N3 repete os critérios de peso | Feito na v1.3.0 da fonte canônica |

## 11. Próximos passos recomendados

1. **Pedir o cadastro da Comissão** (D1).
2. **Baixar os microdados da PNP por ciclo**, para dar referência a conclusão no prazo e retenção ([trajetória e coortes](trajetoria-e-coortes.md), LT-01).
3. **Especificar pelo Spec Kit** a oferta paramétrica, a partir da [proposta do simulador](../analises/prumo-simulador-parametrico-proposta.md). Nenhuma lacuna aberta impede o cálculo; elas limitam o que pode ser exibido como homologado.

## 12. Reproduzir

Na pasta de evidências:

```bash
python3 reproduzir_parametros_oferta.py
```

Usa só arquivos públicos versionados e refaz as seções 1 a 6 do resultado. Com a planilha B2, que não é pública, acrescenta a seção 7:

```bash
python3 reproduzir_parametros_oferta.py --matriz-ifes caminho/para/matriz-cursos-ifes-2026.xlsx
```

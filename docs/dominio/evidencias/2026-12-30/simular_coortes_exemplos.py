#!/usr/bin/env python3
"""Exemplos comparativos reproduzíveis do modelo conceitual de coortes (30/12/2026).

Acompanha docs/dominio/trajetoria-e-coortes.md e docs/analises/prumo-simulador-parametrico-proposta.md.
NÃO é o motor do PRUMO: é uma demonstração mínima, legível, do que o modelo conceitual calcula,
para que os números citados nos documentos possam ser refeitos.

Modelo: coortes de ingresso em passos semestrais. Cada estudante está em exatamente um estado:
  em fluxo (dentro do prazo) -> concluído no prazo | retido | evadido
  retido                     -> concluído fora do prazo | evadido | segue retido (até o limite)
Reprovação não é estado: é causa de retenção e entra só pela taxa de conclusão no prazo.

Medidas, por ano-base:
  M     matrículas atendidas (PNP): ativas em ao menos um dia do ano
  MT    matrícula total (Matriz, prática de 2026, RMO-066): por ciclo, com retido a 1/4 por até 3 anos
  ME    matrícula equivalente (PNP 2021+): M x FECH x FEC, com FECH = 1 em curso regular; retido conta inteiro
  IEA   por ciclo, apurado dois semestres depois do fim previsto (a PNP apura em 31/12 do ano seguinte)

Uso:
  python3 simular_coortes_exemplos.py                 # exemplos
  python3 simular_coortes_exemplos.py --matriz B.xlsx # também confere a função de MT contra a planilha B

Só biblioteca padrão.
"""
import os
import sys
from dataclasses import dataclass, replace
from datetime import date, timedelta

PRECO_2026 = 1220.3988573849524   # R$ por MT presencial, exercício 2026 (B, Parâmetros!D14)
FATOR_MODALIDADE = {"presencial": 1.0, "ead_proprio": 0.8, "ead_externo": 0.25, "mooc": 0.08}  # N3
JUBILAMENTO_DIAS = 1095           # observado em B e C5 para não FIC (RMO-073)


# ------------------------------------------------------------------ regra de MT (RMO-066, F-28)
def mt_ciclo(dic, dtc, dj, chc, chm, pc, agro, qtm, dip, dfp):
    """MT de um ciclo num ano-base, pela prática de 2026. Datas como date."""
    np_ = (dfp - dip).days + 1
    qtdc = (dtc - dic).days + 1
    longo = qtdc >= 365
    ch = min(chc, chm) if longo else chm
    if dtc < dip:                      # ciclo encerrado: só conta retido dentro do prazo de jubilamento
        if dj < dip:
            return 0.0
        dacp, fret = np_ / 2.0, 0.5
    else:
        ini, fim = max(dic, dip), min(dtc, dfp)
        dacp, fret = max(0, (fim - ini).days + 1), 1.0
    fechda = (ch / qtdc * 365 / 800) * (dacp / np_) if longo else (ch / 800) * (dacp / qtdc)
    return fechda * qtm * pc * (1.5 if agro else 1.0) * fret


# ------------------------------------------------------------------ oferta e coorte
@dataclass(frozen=True)
class Oferta:
    nome: str
    tipo: str = "tecnico"            # tecnico | graduacao | pos | fic  (para RAP e percentuais)
    peso: float = 1.0
    agro: bool = False
    modalidade: str = "presencial"
    ch_reconhecida: float = 1200.0
    ch_curso: float = 1200.0
    semestres: int = 3
    vagas: float = 40.0              # por ingresso
    entradas_por_ano: int = 2
    ocupacao: float = 1.0            # ingressantes / vagas
    evasao_sem: float = 0.0          # fração dos que estão em fluxo que evade a cada semestre
    conclusao_prazo: float = 1.0     # fração dos que chegam ao fim do prazo e concluem nele
    conclusao_retido_sem: float = 0.5  # fração dos retidos que conclui a cada semestre adicional
    evasao_retido_sem: float = 0.1   # fração dos retidos que evade a cada semestre adicional
    fec: float = 1.0                 # fator de esforço de curso (PNP)
    fech_pnp: float = None           # se None: 1 em curso regular; CH/800 em FIC (PNP 2021+)
    turmas_por_ingresso: int = 1
    horas_docente_semana: float = 12.0   # premissa: horas de aula por docente por semana


def semestre_inicio(ano, s):          # s = 1 ou 2
    return date(ano, 1, 1) if s == 1 else date(ano, 7, 1)


def semestre_fim(ano, s):
    return date(ano, 6, 30) if s == 1 else date(ano, 12, 31)


def avancar(ano, s, k):
    i = (ano * 2 + (s - 1)) + k
    return i // 2, i % 2 + 1


def trajetoria(of):
    """Estoque no início de cada semestre de vida da coorte e fluxos durante ele."""
    passos = []
    n = of.vagas * of.ocupacao
    for k in range(of.semestres):
        ev = n * of.evasao_sem
        fim = n - ev
        conc = fim * of.conclusao_prazo if k == of.semestres - 1 else 0.0
        passos.append(dict(k=k, estado="fluxo", ativos=n, evadem=ev, concluem=conc))
        n = fim - conc
    k = of.semestres
    while n > 1e-9 and k < of.semestres + 12:      # no máximo 6 anos além do prazo
        conc, ev = n * of.conclusao_retido_sem, n * of.evasao_retido_sem
        passos.append(dict(k=k, estado="retido", ativos=n, evadem=ev, concluem=conc))
        n -= conc + ev
        k += 1
    return passos


def simular(of, ano_inicio, sem_inicio, anos, ultimo_ingresso=None):
    """Série anual. ultimo_ingresso=(ano, sem) limita as coortes; None = ingresso contínuo."""
    tr = trajetoria(of)
    saida = []
    coortes = []
    a, s = ano_inicio, sem_inicio
    passo = 2 // of.entradas_por_ano
    while a < ano_inicio + anos:
        if ultimo_ingresso is None or (a, s) <= ultimo_ingresso:
            coortes.append((a, s))
        a, s = avancar(a, s, passo)
    # PNP 2021+ (Portaria Setec 146/2021): FECH = 1 nos cursos regulares; em FIC, carga horária / 800.
    fech_pnp = of.fech_pnp if of.fech_pnp is not None else (of.ch_reconhecida / 800 if of.tipo == "fic" else 1.0)
    for ano in range(ano_inicio, ano_inicio + anos):
        dip, dfp = date(ano, 1, 1), date(ano, 12, 31)
        r = dict(ano=ano, ingressantes=0.0, M=0.0, M_fluxo=0.0, M_retidos=0.0, MT=0.0, MT_retidos=0.0, concluintes=0.0,
                 evadidos=0.0, turmas_s1=0, turmas_s2=0, alunos_ano=0.0)
        for (ca, cs) in coortes:
            dic = semestre_inicio(ca, cs)
            fa, fs = avancar(ca, cs, of.semestres - 1)
            dtc = semestre_fim(fa, fs)
            dj = dtc + timedelta(days=JUBILAMENTO_DIAS if of.tipo != "fic" else 0)
            idade0 = (ano * 2) - (ca * 2 + (cs - 1))           # semestre de vida no 1º semestre do ano
            atendidos = None
            for sem in (0, 1):
                k = idade0 + sem
                if 0 <= k < len(tr):
                    p = tr[k]
                    if atendidos is None:
                        atendidos = p["ativos"]
                        if p["estado"] == "retido":
                            r["M_retidos"] += p["ativos"]
                        else:
                            r["M_fluxo"] += p["ativos"]
                    r["alunos_ano"] += p["ativos"] / 2.0       # presença média: meio ano por semestre
                    if k == 0:
                        r["ingressantes"] += p["ativos"]
                    r["concluintes"] += p["concluem"]
                    r["evadidos"] += p["evadem"]
                    if p["estado"] == "fluxo":
                        r["turmas_s%d" % (sem + 1)] += of.turmas_por_ingresso
            if atendidos is None:
                continue
            r["M"] += atendidos
            mt = mt_ciclo(dic, dtc, dj, of.ch_curso, of.ch_reconhecida, of.peso, of.agro, atendidos, dip, dfp)
            r["MT"] += mt
            if dtc < dip:
                r["MT_retidos"] += mt
        r["valor"] = r["MT"] * PRECO_2026 * FATOR_MODALIDADE[of.modalidade]
        r["ME"] = r["M"] * fech_pnp * of.fec
        r["ME_RAP"] = r["ME"] * (20 / 18 if of.tipo == "graduacao" else 1.0) if of.modalidade == "presencial" else 0.0
        horas_sem = of.ch_curso / of.semestres / 20.0          # horas de aula por semana de uma turma
        r["docentes"] = max(r["turmas_s1"], r["turmas_s2"]) * horas_sem / of.horas_docente_semana
        saida.append(r)
    return saida


def desfecho_ciclo(of):
    """Conclusão, evasão e retenção por ciclo, apuradas dois semestres depois do fim previsto (PNP)."""
    tr = trajetoria(of)
    n0 = of.vagas * of.ocupacao
    corte = of.semestres + 2
    conc = sum(p["concluem"] for p in tr if p["k"] < corte)
    ev = sum(p["evadem"] for p in tr if p["k"] < corte)
    ret = n0 - conc - ev
    c, e, t = conc / n0, ev / n0, ret / n0
    # IEA da PNP = C + [C/(C+Ev)] x R. Como C + Ev + R = 1, isso é idêntico a C/(C+Ev), a forma usada na matriz (RMO-068).
    return dict(conclusao=c, evasao=e, retencao=t, iea=c + (c / (c + e)) * t if c + e else 0.0)


def regime(of, anos=14):
    """Último ano de uma simulação longa: regime pleno."""
    return simular(of, 2027, 1, anos)[-1]


# ------------------------------------------------------------------ exemplos
def linha(rot, r, d):
    print("%-34s %6.0f %7.0f %6.0f %8.1f %6.1f %11.0f %6.0f %6.0f %7.1f %6.1f%% %6.1f %5.1f" % (
        rot, r["ingressantes"], r["M"], r["M_retidos"], r["MT"], r["MT_retidos"], r["valor"], r["concluintes"], r["evadidos"],
        r["ME"], 100 * d["iea"], r["ME_RAP"] / 20.0, r["docentes"]))


CAB = "%-34s %6s %7s %6s %8s %6s %11s %6s %6s %7s %7s %6s %5s" % (
    "cenário (regime pleno)", "ingr.", "M", "retid.", "MT", "MTret", "valor R$", "concl.", "evad.", "ME", "IEA", "doc20", "doc.")


def exemplos():
    print("=" * 78 + "\nE1. Matrícula total por aluno-ano em regime pleno, sem evasão e com ocupação integral\n" + "=" * 78)
    casos = [
        Oferta("Técnico integrado, 3.200 h, 3 anos, peso 2,5", peso=2.5, ch_reconhecida=3200, ch_curso=3200, semestres=6, entradas_por_ano=1),
        Oferta("Licenciatura, 3.200 h, 4 anos, peso 2,5", tipo="graduacao", peso=2.5, ch_reconhecida=3200, ch_curso=3200, semestres=8, entradas_por_ano=1),
        Oferta("Bacharelado, 3.600 h, 5 anos, peso 2,5", tipo="graduacao", peso=2.5, ch_reconhecida=3600, ch_curso=3600, semestres=10, entradas_por_ano=1),
        Oferta("Técnico subsequente, 1.200 h, 1,5 ano, peso 1,5", peso=1.5, semestres=3),
        Oferta("Tecnólogo, 2.400 h, 3 anos, peso 1,5", tipo="graduacao", peso=1.5, ch_reconhecida=2400, ch_curso=2400, semestres=6, entradas_por_ano=1),
        Oferta("Mestrado, 360 h, 2 anos, peso 3,75", tipo="pos", peso=3.75, ch_reconhecida=360, ch_curso=360, semestres=4, entradas_por_ano=1),
        Oferta("Especialização, 360 h, 1 ano, peso 1,5", tipo="pos", peso=1.5, ch_reconhecida=360, ch_curso=360, semestres=2, entradas_por_ano=1),
    ]
    print("%-50s %6s %12s %14s %16s %18s" % ("oferta", "peso", "intensidade", "MT/aluno-ano", "R$ ref./aluno-ano", "MT/matríc. atendida"))
    for of in casos:
        r = regime(of)
        print("%-50s %6.2f %12.3f %14.2f %16.0f %18.2f" % (of.nome, of.peso, of.ch_reconhecida / (of.semestres / 2 * 800),
                                                          r["MT"] / r["alunos_ano"], r["valor"] / r["alunos_ano"], r["MT"] / r["M"]))
    print("aluno-ano = presença média no ano. Matrícula atendida (PNP) = quem esteve ativo em ao menos um dia do ano;")
    print("num curso de 3 semestres com ingresso semestral, 4 coortes tocam o mesmo ano e a razão por matrícula cai.")
    print("R$ ao preço de 2026, presencial. Diferenças na 3ª casa vêm do ano bissexto de 2040.")

    print("\n" + "=" * 78 + "\nE2. Rampa de uma oferta nova: técnico subsequente, 2 ambientes (peso 1,5), 1.200 h,\n    3 semestres, 40 ingressantes por semestre, início em 2027/1, sem evasão\n" + "=" * 78)
    base = Oferta("subsequente novo", peso=1.5, semestres=3)
    print("%-6s %10s %6s %8s %12s %8s %10s" % ("ano", "exercício*", "M", "MT", "valor R$", "turmas", "docentes"))
    for r in simular(base, 2027, 1, 4):
        print("%-6d %10d %6.0f %8.1f %12.0f %8d %10.1f" % (r["ano"], r["ano"] + 2, r["M"], r["MT"], r["valor"], max(r["turmas_s1"], r["turmas_s2"]), r["docentes"]))
    print("* exercício que lê o ano-base, pela prática de 2026 (ano-base + 2).")
    print("M conta quem esteve ativo em algum dia do ano: em regime são 4 coortes no ano (160), não os 120 simultâneos.")

    print("\n" + "=" * 78 + "\nE3. Ampliar ou melhorar? Oferta existente: técnico subsequente, peso 1,5, 1.200 h, 3 semestres,\n    40 vagas por semestre. Partida com parâmetros da ordem dos observados na Rede (2023-2025).\n" + "=" * 78)
    partida = Oferta("partida", peso=1.5, semestres=3, ocupacao=0.83, evasao_sem=0.16, conclusao_prazo=0.60)
    cen = [
        ("partida", partida),
        ("A. +20 vagas/semestre (2ª turma)", replace(partida, vagas=60, turmas_por_ingresso=2)),
        ("B. ocupação 0,83 -> 0,95", replace(partida, ocupacao=0.95)),
        ("C. evasão semestral 16% -> 10%", replace(partida, evasao_sem=0.10)),
        ("D. conclusão no prazo 60% -> 80%", replace(partida, conclusao_prazo=0.80)),
        ("B + C + D", replace(partida, ocupacao=0.95, evasao_sem=0.10, conclusao_prazo=0.80)),
    ]
    print(CAB)
    ref = None
    for rot, of in cen:
        r, d = regime(of), desfecho_ciclo(of)
        linha(rot, r, d)
        if ref is None:
            ref = r
        else:
            print("%-34s %s" % ("", "   MT %+.1f%% | valor %+.0f R$ | concluintes %+.1f%% | docentes %+.1f" % (
                100 * (r["MT"] / ref["MT"] - 1), r["valor"] - ref["valor"], 100 * (r["concluintes"] / ref["concluintes"] - 1), r["docentes"] - ref["docentes"])))
    ev_anual = ref["evadidos"] / ref["M"]
    print("Na partida: evasão anual no conceito da PNP (evadidos / matrículas atendidas) = %.1f%%." % (100 * ev_anual))
    print("doc20 = docentes equivalentes que a ME presencial comporta à RAP 20. doc. = docentes para as turmas em andamento (premissa: 12 h de aula/semana).")

    print("\n" + "=" * 78 + "\nE4. O mesmo retido em cada medida: 100 ingressantes, técnico subsequente, peso 1,5, 1.200 h, 3 semestres\n" + "=" * 78)
    of = Oferta("coorte única", peso=1.5, semestres=3, vagas=100, entradas_por_ano=1, evasao_sem=0.10,
                conclusao_prazo=0.60, conclusao_retido_sem=0.35, evasao_retido_sem=0.10)
    print("%-6s %8s %8s %8s %8s %8s %10s %10s %10s" % ("ano", "M", "em fluxo", "retidos", "MT", "MT ret.", "ME (PNP)", "concluem", "evadem"))
    for r in simular(of, 2027, 1, 7, ultimo_ingresso=(2027, 1)):
        if r["M"] > 0.05:
            print("%-6d %8.1f %8.1f %8.1f %8.1f %8.1f %10.1f %10.1f %10.1f" % (r["ano"], r["M"], r["M_fluxo"], r["M_retidos"], r["MT"], r["MT_retidos"], r["ME"], r["concluintes"], r["evadidos"]))
    d = desfecho_ciclo(of)
    print("desfecho do ciclo (PNP): conclusão %.1f%% | evasão %.1f%% | retenção %.1f%% | IEA %.1f%% (= conclusão / (conclusão + evasão))" % (
        100 * d["conclusao"], 100 * d["evasao"], 100 * d["retencao"], 100 * d["iea"]))
    print("Nos anos em que o ciclo já terminou, cada retido vale 1/4 da intensidade na MT e 1 inteiro na ME da PNP.")

    print("\n" + "=" * 78 + "\nE5. Modalidade: a mesma oferta do E2 em regime pleno\n" + "=" * 78)
    for m in ("presencial", "ead_proprio", "ead_externo"):
        r = regime(replace(base, modalidade=m))
        print("%-14s MT %7.1f | valor R$ %9.0f | ME que entra na RAP presencial %6.1f" % (m, r["MT"], r["valor"], r["ME_RAP"]))
    print("Fatores de N3. A MT não muda; muda o valor. EaD não entra na RAP presencial.")

    print("\n" + "=" * 78 + "\nE6. A mesma pergunta do E3 com partida calibrada ao Ifes: técnico concomitante e subsequente presencial,\n    2023-2025. Alvos: ocupação 0,93; evasão anual 25,1%; concluintes por ingressante 0,41 a 0,47;\n    matrículas por ingressante 2,26 (PNP); 15,5% dos alunos em ciclos já encerrados (planilha B, 2024)\n" + "=" * 78)
    cal = Oferta("calibrada", peso=1.5, semestres=3, ocupacao=0.93, evasao_sem=0.13, conclusao_prazo=0.45,
                 conclusao_retido_sem=0.25, evasao_retido_sem=0.30)
    r = regime(cal)
    print("obtido na partida: evasão anual %.1f%% | concluintes por ingressante %.2f | matrículas por ingressante %.2f | retidos %.1f%% das matrículas" % (
        100 * r["evadidos"] / r["M"], r["concluintes"] / r["ingressantes"], r["M"] / r["ingressantes"], 100 * r["M_retidos"] / r["M"]))
    alt = Oferta("alternativa", peso=1.5, semestres=4, ocupacao=0.93, evasao_sem=0.16, conclusao_prazo=0.70,
                 conclusao_retido_sem=0.30, evasao_retido_sem=0.20)
    ra = regime(alt)
    print("sem a parcela de retidos, outra combinação ajusta os três agregados da PNP igualmente bem (4 semestres, 70% no prazo):")
    print("   evasão anual %.1f%% | concluintes por ingressante %.2f | matrículas por ingressante %.2f | retidos %.1f%% das matrículas" % (
        100 * ra["evadidos"] / ra["M"], ra["concluintes"] / ra["ingressantes"], ra["M"] / ra["ingressantes"], 100 * ra["M_retidos"] / ra["M"]))
    print("   Agregados não identificam a trajetória: é preciso dado por ciclo.")
    cen = [
        ("partida calibrada", cal),
        ("A. +20 vagas/semestre (2ª turma)", replace(cal, vagas=60, turmas_por_ingresso=2)),
        ("B. ocupação 0,93 -> 1,00", replace(cal, ocupacao=1.0)),
        ("C. evasão semestral 13% -> 9%", replace(cal, evasao_sem=0.09)),
        ("D. conclusão no prazo 45% -> 65%", replace(cal, conclusao_prazo=0.65)),
        ("B + C + D", replace(cal, ocupacao=1.0, evasao_sem=0.09, conclusao_prazo=0.65)),
    ]
    print(CAB)
    ref = None
    for rot, of in cen:
        r, d = regime(of), desfecho_ciclo(of)
        linha(rot, r, d)
        if ref is None:
            ref = r
        else:
            print("%-34s %s" % ("", "   MT %+.1f%% | valor %+.0f R$ | concluintes %+.1f%% | docentes %+.1f" % (
                100 * (r["MT"] / ref["MT"] - 1), r["valor"] - ref["valor"], 100 * (r["concluintes"] / ref["concluintes"] - 1), r["docentes"] - ref["docentes"])))


def conferir(caminho):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from reproduzir_parametros_oferta import ler_xlsx, num
    abas = ler_xlsx(caminho)
    cic = abas[[k for k in abas if "CICLO" in k.upper()][0]]
    d0 = date(1899, 12, 30)
    dip, dfp = date(2024, 1, 1), date(2024, 12, 31)
    ok = tot = 0
    for r in cic[6:]:
        r = r + [""] * (33 - len(r))
        if num(r[24]) is None or not r[8]:
            continue
        dic, dtc, dj = (d0 + timedelta(days=int(num(r[k]))) for k in (15, 16, 17))
        args = (dic, dtc, dj, num(r[18]) or 0.0, num(r[20]) or 0.0, num(r[22]) or 0.0)
        alvo = num(r[28]) or 0.0
        tot += 1
        if any(abs(mt_ciclo(*args, agro, num(r[24]), dip, dfp) - alvo) < 1.5e-4 for agro in (False, True)):
            ok += 1
    print("\n" + "=" * 78 + "\nConferência da função mt_ciclo contra a planilha B (ano-base 2024)\n" + "=" * 78)
    print("ciclos reproduzidos a quatro casas, com o bônus agro livre: %d de %d" % (ok, tot))


if __name__ == "__main__":
    exemplos()
    if "--matriz" in sys.argv:
        conferir(sys.argv[sys.argv.index("--matriz") + 1])

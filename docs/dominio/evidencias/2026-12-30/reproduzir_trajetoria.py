#!/usr/bin/env python3
"""Evidências de docs/dominio/trajetoria-e-coortes.md (30/12/2026). Somente leitura.

Duas perguntas:
  A. Como a matriz de 2026 contabilizou ciclos regulares, retidos e fora do limite,
     e que fatores de modalidade a planilha aplicou de fato?
  B. Que parâmetros de trajetória (ocupação, evasão, permanência, conclusão, retenção)
     a exportação da PNP permite estabelecer, e em que granularidade?

Entradas, nenhuma versionada:
  --matriz <xlsx>   B: "6ª Fase - Participação matrículas totais 2026 IFES" (não pública)
  --pnp <pasta>     exportação "indicadores-gestao" da PNP, 2017-2025 (pública, 93 MB)

Uso:
  python3 reproduzir_trajetoria.py --matriz B.xlsx --pnp indicadores-gestao > resultado-trajetoria.txt

Só biblioteca padrão. A saída traz apenas agregados.
"""
import csv
import os
import statistics
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reproduzir_parametros_oferta import ler_xlsx, norm, num, titulo  # noqa: E402

DIP, DFP, NP = 45292, 45657, 366  # 01/01/2024 a 31/12/2024, em número de série de planilha
ANOS_REF = ("2023", "2024", "2025")


def arg(nome):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else None


def tipo_oferta(tipo, oferta):
    t, o = norm(tipo), norm(oferta)
    if t == "TECNICO":
        return "Técnico " + (o.lower() if o not in ("-", "") else "(sem forma)")
    if "QUALIFICACAO" in t or t.startswith("FORMACAO"):
        return "FIC"
    return t.capitalize()


# ------------------------------------------------------------------ A. matriz
def matriz(caminho):
    abas = ler_xlsx(caminho)
    par = abas["Parâmetros"]
    titulo("A1. Fatores de modalidade na planilha B (aba Parâmetros)")
    p = num(par[13][3])
    print("valor da MT presencial (D14): R$ %.4f" % p)
    print("%-28s %14s %8s %14s" % ("situação", "MT da Rede", "fator*", "MT ponderada"))
    for i, rot in ((8, "presencial"), (9, "EaD financiamento externo"), (10, "MOOC"), (11, "EaD financiamento próprio")):
        r = par[i] + [""] * 6
        print("%-28s %14.1f %8s %14.1f" % (rot, num(r[3]), r[4], num(r[5])))
    print("* fator usado no denominador que define o valor da MT presencial")
    print("valor unitário aplicado: presencial %.4f | EaD externo %.4f (%.4f do presencial) | EaD próprio %.4f (%.4f)"
          % (p, num(par[14][3]), num(par[14][3]) / p, num(par[15][3]), num(par[15][3]) / p))
    print("MOOC: sem chave de preço; valor zero.")
    print("Norma: N2 = 0,25 e 0,80; N3 = 0,25, 0,80 e 0,08 (MOOC).")

    cic = abas[[k for k in abas if "CICLO" in k.upper()][0]]
    regs = []
    for r in cic[6:]:
        r = r + [""] * (33 - len(r))
        y = num(r[24])
        if y is None or not r[8]:
            continue
        dic, dtc, dj = num(r[15]), num(r[16]), num(r[17])
        fic = "QUALIFICACAO" in norm(r[8]) or norm(r[8]).startswith("FORMACAO")
        classe = "fora do limite" if dj < DIP else ("regular" if dtc >= DIP else "retido elegível")
        regs.append(dict(tipo=tipo_oferta(r[8], r[12]), fic=fic, classe=classe, alunos=y, mt=num(r[28]) or 0.0,
                         valor=num(r[30]) or 0.0, dic=dic, dtc=dtc, dj=dj, chc=num(r[18]) or 0.0, chm=num(r[20]) or 0.0,
                         pc=num(r[22]) or 0.0, sit=norm(r[32]), mod=norm(r[5])))
    titulo("A2. Ciclos de B por classe de contabilização (ano-base 2024)")
    print("ciclos: %d | alunos: %d | MT: %.1f" % (len(regs), sum(x["alunos"] for x in regs), sum(x["mt"] for x in regs)))
    print("%-10s %-16s %7s %8s %10s %9s %14s" % ("grupo", "classe", "ciclos", "alunos", "MT", "MT/aluno", "valor (R$)"))
    for grupo, f in (("não FIC", lambda x: not x["fic"]), ("FIC", lambda x: x["fic"])):
        for cl in ("regular", "retido elegível", "fora do limite"):
            rs = [x for x in regs if f(x) and x["classe"] == cl]
            al, mt = sum(x["alunos"] for x in rs), sum(x["mt"] for x in rs)
            print("%-10s %-16s %7d %8d %10.1f %9.3f %14.2f" % (grupo, cl, len(rs), al, mt, mt / al if al else 0, sum(x["valor"] for x in rs)))
    print("prazo de jubilamento (DJ - DTC), em dias: não FIC %s | FIC %s" % (
        dict(Counter(int(x["dj"] - x["dtc"]) for x in regs if not x["fic"])),
        dict(Counter(int(x["dj"] - x["dtc"]) for x in regs if x["fic"]))))

    titulo("A3. Quanto vale um retido: MT observada / (intensidade anual x alunos x peso)")
    for cl in ("regular", "retido elegível"):
        razoes = []
        for x in regs:
            q = x["dtc"] - x["dic"] + 1
            if x["classe"] != cl or x["fic"] or q < 365 or x["mt"] <= 0 or x["pc"] <= 0 or x["alunos"] <= 0:
                continue
            if cl == "regular" and not (x["dic"] <= DIP and x["dtc"] >= DFP):
                continue  # só ciclos que cobrem o ano-base inteiro
            base = min(x["chc"], x["chm"]) / q * 365 / 800 * x["alunos"] * x["pc"]
            razoes.append(round(x["mt"] / base, 2))
        c = Counter(razoes)
        print("%-16s ciclos longos: %4d | razão (valor: ciclos): %s" % (cl, len(razoes), dict(sorted(c.items()))))
    print("Leitura: regular = 1,00 (1,50 com bônus agro); retido = 0,25 (0,37 ou 0,38 com agro).")
    print("O retido vale um quarto, não metade: metade dos dias e metade da matrícula (RMO-015, RMO-066).")

    titulo("A4. Regulares e retidos por tipo (não FIC e FIC), B 2024")
    por = defaultdict(lambda: defaultdict(lambda: [0, 0.0]))
    for x in regs:
        por[x["tipo"]][x["classe"]][0] += x["alunos"]
        por[x["tipo"]][x["classe"]][1] += x["mt"]
    print("%-28s %9s %9s %7s %8s %10s %10s %9s" % ("tipo", "regulares", "retidos", "fora", "% retid.", "MT regul.", "MT retid.", "% MT ret."))
    for t, d in sorted(por.items(), key=lambda kv: -sum(v[0] for v in kv[1].values())):
        a, b, c = d["regular"], d["retido elegível"], d["fora do limite"]
        tot = a[0] + b[0] + c[0]
        print("%-28s %9d %9d %7d %7.1f%% %10.1f %10.1f %8.1f%%" % (
            t, a[0], b[0], c[0], 100 * (b[0] + c[0]) / tot if tot else 0, a[1], b[1], 100 * b[1] / (a[1] + b[1]) if a[1] + b[1] else 0))
    tot_al = sum(x["alunos"] for x in regs)
    ret = sum(x["alunos"] for x in regs if x["classe"] != "regular")
    mt_ret = sum(x["mt"] for x in regs if x["classe"] == "retido elegível")
    print("total: %d alunos em ciclos já encerrados (%.1f%% de %d); MT desses ciclos: %.1f (%.1f%% da MT)" % (
        ret, 100 * ret / tot_al, tot_al, mt_ret, 100 * mt_ret / sum(x["mt"] for x in regs)))
    return tot_al


# ------------------------------------------------------------------ B. PNP
def n(x):
    x = (x or "").strip()
    return float(x.replace(".", "").replace(",", ".")) if x else 0.0


def ler(pnp, rel):
    with open(os.path.join(pnp, rel), encoding="utf-8-sig", newline="") as fh:
        yield from csv.DictReader(fh, delimiter=";")


def grupo(r):
    t, o = r["tipoCurso"], r.get("tipoOferta", "")
    if t == "Técnico":
        if "PROEJA" in o.upper():
            return "Técnico Proeja"
        return "Técnico integrado" if o == "Integrado" else "Técnico concomitante/subsequente"
    if t.startswith("Qualifica"):
        return "FIC"
    if t.startswith("Mestrado") or t.startswith("Doutorado"):
        return "Stricto sensu"
    if t.startswith("Especializa") and "Lato" in t:
        return "Especialização"
    return t


def quartis(xs):
    xs = sorted(xs)
    if len(xs) < 4:
        return None
    q = statistics.quantiles(xs, n=4)
    return q[0], q[1], q[2]


def pnp(pasta, total_b):
    ETV = "Escola Técnica Vinculada"
    titulo("B1. PNP, DadosGerais: ocupação e permanência por tipo e modalidade, 2023-2025 somados")
    ag = defaultdict(lambda: [0.0] * 5)      # vagas, ingressantes, matrículas, concluintes, linhas
    campus = defaultdict(lambda: [0.0, 0.0])  # (escopo, grupo, mod, inst, unidade) -> vagas, ingr
    ifes24 = 0.0
    for r in ler(pasta, "DadosGerais.csv"):
        if r["Instituicao"] == "IFES" and r["Ano"] == "2024":
            ifes24 += n(r["Número de Matrículas"])
        if r["Ano"] not in ANOS_REF or r["Organização Acadêmica PNP"] == ETV:
            continue
        g, m = grupo(r), ("presencial" if "Presencial" in r["ModalidadeEnsino"] else "EaD")
        v, i, mt, c = n(r["Número de vagas"]), n(r["Número de ingressantes"]), n(r["Número de Matrículas"]), n(r["Número de concluintes"])
        for esc in ("Rede",) + (("Ifes",) if r["Instituicao"] == "IFES" else ()):
            a = ag[(esc, g, m)]
            a[0] += v; a[1] += i; a[2] += mt; a[3] += c; a[4] += 1
            k = (esc, g, m, r["Instituicao"], r["nomeUnidadeRecente"])
            campus[k][0] += v; campus[k][1] += i
    print("Ifes, matrículas PNP no ano-base 2024: %d | alunos em B: %d" % (ifes24, total_b or 0))
    print("%-34s %-10s | %-28s | %-28s | %s" % ("tipo", "modalidade", "Rede: ingr/vaga  mat/ingr", "Ifes: ingr/vaga  mat/ingr", "ingr/vaga por campus da Rede (p25, mediana, p75; n)"))
    for g in sorted(set(k[1] for k in ag)):
        for m in ("presencial", "EaD"):
            a, b = ag.get(("Rede", g, m)), ag.get(("Ifes", g, m))
            if not a or a[0] < 1000:
                continue
            xs = [v[1] / v[0] for k, v in campus.items() if k[:3] == ("Rede", g, m) and v[0] >= 30]
            q = quartis(xs)
            fmt = lambda z: ("%5.2f  %5.2f (n=%d)" % (z[1] / z[0], z[2] / z[1], z[4])) if z and z[0] > 0 and z[1] > 0 else "—"
            print("%-34s %-10s | %-28s | %-28s | %s" % (g, m, fmt(a), fmt(b), ("%.2f, %.2f, %.2f; %d" % (q + (len(xs),))) if q else "—"))

    titulo("B1b. PNP, DadosGerais: concluintes por ingressante, presencial, 2023-2025 somados (aproxima a conclusão final, no prazo ou não)")
    print("%-34s %8s %8s" % ("tipo", "Rede", "Ifes"))
    for g in sorted(set(k[1] for k in ag)):
        a, b = ag.get(("Rede", g, "presencial")), ag.get(("Ifes", g, "presencial"))
        if a and a[1] >= 3000:
            print("%-34s %8.2f %8s" % (g, a[3] / a[1], ("%.2f" % (b[3] / b[1])) if b and b[1] > 0 else "—"))
    print("Vale como referência só com ingresso estável; não separa quem conclui no prazo de quem conclui depois.")

    titulo("B2. PNP, TaxaEvasao: evasão anual (evadidos / matrículas), 2023-2025 somados")
    ev = defaultdict(lambda: [0.0, 0.0])
    evc = defaultdict(lambda: [0.0, 0.0])
    progs = Counter()
    for r in ler(pasta, "indicadores-academicos/TaxaEvasao.csv"):
        if r["Ano"] not in ANOS_REF or r["Organização Acadêmica PNP"] == ETV:
            continue
        g, m = grupo(r), ("presencial" if "Presencial" in r["ModalidadeEnsino"] else "EaD")
        fin = "próprio" if r["nomePrograma"] == "Sem Programa Associado" else "externo/MOOC"
        mt, e = n(r["Número de Matrículas"]), n(r["Matrículas | Número de Evadidos"])
        progs[r["nomePrograma"]] += mt
        for esc in ("Rede",) + (("Ifes",) if r["Instituicao"] == "IFES" else ()):
            x = ev[(esc, g, m, fin)]
            x[0] += mt; x[1] += e
            k = (esc, g, m, fin, r["Instituicao"], r["nomeUnidadeRecente"])
            evc[k][0] += mt; evc[k][1] += e
    print("%-34s %-10s %-13s | %-12s | %-12s | %s" % ("tipo", "modalidade", "financiamento", "Rede", "Ifes", "por campus da Rede (p25, mediana, p75; n)"))
    for g in sorted(set(k[1] for k in ev)):
        for m in ("presencial", "EaD"):
            for fin in ("próprio", "externo/MOOC"):
                a, b = ev.get(("Rede", g, m, fin)), ev.get(("Ifes", g, m, fin))
                if not a or a[0] < 3000:
                    continue
                xs = [v[1] / v[0] for k, v in evc.items() if k[:4] == ("Rede", g, m, fin) and v[0] >= 60]
                q = quartis(xs)
                print("%-34s %-10s %-13s | %10.1f%%  | %10s  | %s" % (
                    g, m, fin, 100 * a[1] / a[0], ("%.1f%%" % (100 * b[1] / b[0])) if b and b[0] > 0 else "—",
                    ("%.1f%%, %.1f%%, %.1f%%; %d" % (100 * q[0], 100 * q[1], 100 * q[2], len(xs))) if q else "—"))
    print("programas com mais matrículas: %s" % ", ".join("%s (%d)" % kv for kv in progs.most_common(6)))

    titulo("B3. PNP, EficienciaAcademica: desfecho por ciclo (inclui FIC; só por campus)")
    ef = defaultdict(lambda: [0.0, 0.0, 0.0])
    for r in ler(pasta, "indicadores-academicos/EficienciaAcademica.csv"):
        if r["Organização Acadêmica PNP"] == ETV:
            continue
        c, e, t = n(r["Eficiência Acadêmica | Concluídos"]), n(r["Eficiência Acadêmica | Número de Evadidos"]), n(r["Eficiência Acadêmica | Retidos"])
        for esc in ("Rede",) + (("Ifes",) if r["Instituicao"] == "IFES" else ()):
            x = ef[(esc, r["Ano"])]
            x[0] += c; x[1] += e; x[2] += t
    print("%-6s %-6s %10s %10s %10s %8s" % ("escopo", "ano", "conclusão", "evasão", "retenção", "IEA"))
    for esc in ("Rede", "Ifes"):
        for a in ("2019", "2023", "2024", "2025"):
            c, e, t = ef[(esc, a)]
            s = c + e + t
            if s:
                cc, ee, tt = c / s, e / s, t / s
                print("%-6s %-6s %9.1f%% %9.1f%% %9.1f%% %7.1f%%" % (esc, a, 100 * cc, 100 * ee, 100 * tt, 100 * (cc + cc / (cc + ee) * tt)))
    print("IEA = conclusão + conclusão/(conclusão+evasão) x retenção (guia PNP 2026). A matriz usa o IEA sem FIC, que este arquivo não permite reconstruir.")

    titulo("B4. PNP, SituacaoMatricula: retidos entre os que seguem em curso (inclui FIC e EaD; só por campus)")
    sm = defaultdict(lambda: [0.0, 0.0])
    sit = Counter()
    for r in ler(pasta, "dados-academicos/SituacaoMatricula.csv"):
        if r["Organização Acadêmica PNP"] == ETV:
            continue
        if r["Ano"] == "2025":
            sit[(r["categoriaSituacao"], r["nomeSituacao"])] += n(r["Número de Matrículas"])
        if r["categoriaSituacao"] != "Em curso":
            continue
        for esc in ("Rede",) + (("Ifes",) if r["Instituicao"] == "IFES" else ()):
            x = sm[(esc, r["Ano"])]
            x[0] += n(r["Número de Matrículas"])
            if r["FluxoRetido"].strip().lower().startswith("retid"):
                x[1] += n(r["Número de Matrículas"])
    for esc in ("Rede", "Ifes"):
        print("%-5s %s" % (esc, " | ".join("%s: %.1f%%" % (a, 100 * sm[(esc, a)][1] / sm[(esc, a)][0]) for a in ("2017", "2019", "2021", "2023", "2024", "2025") if sm[(esc, a)][0])))
    print("situações registradas em 2025 (categoria, nome: matrículas):")
    for k, v in sorted(sit.items(), key=lambda kv: -kv[1]):
        print("   %-12s %-22s %10d" % (k[0], k[1], v))


def main():
    total_b = None
    if arg("--matriz"):
        total_b = matriz(arg("--matriz"))
    if arg("--pnp"):
        pnp(arg("--pnp"), total_b)
    if not arg("--matriz") and not arg("--pnp"):
        print(__doc__)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Reproduz as verificações de docs/dominio/parametros-de-oferta.md (30/12/2026).

Pergunta central: a regra "número de laboratórios do CNCT -> peso do curso",
escrita nas Portarias MEC 646/2022 e 243/2026, é determinística a partir do
catálogo público, ou o peso depende do cadastro da Comissão de Pesos e Bonificação?

Entradas (todas públicas e versionadas, salvo a opcional):
  cnct-4ed-cursos.csv, cncst-4ed-cursos.csv   derivadas dos CSV oficiais dos catálogos
  ../2026-11-08/cadastro-publico.xlsx          cadastro público de cursos e pesos (C6)
  --matriz-ifes <xlsx>                         opcional, NÃO pública: planilha derivada
                                               "Matriz Orçamentária Ifes 2026: cursos e impacto"

Uso:
  python3 reproduzir_parametros_oferta.py [--matriz-ifes caminho.xlsx] > resultado.txt

Só usa a biblioteca padrão. Não altera nenhuma entrada.
"""
import csv
import datetime
import os
import re
import sys
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
C6 = os.path.join(AQUI, "..", "2026-11-08", "cadastro-publico.xlsx")
NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pr": "http://schemas.openxmlformats.org/package/2006/relationships",
}


# ---------------------------------------------------------------- leitura
def ler_xlsx(caminho):
    """Devolve {nome_da_aba: [linhas]} com os valores armazenados (sem recalcular)."""
    z = zipfile.ZipFile(caminho)
    comp = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            comp.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    alvo = {r.get("Id"): r.get("Target") for r in rels.findall("pr:Relationship", NS)}
    abas = {}
    for s in wb.find("m:sheets", NS).findall("m:sheet", NS):
        t = alvo[s.get("{%s}id" % NS["r"])].lstrip("/")
        if not t.startswith("xl/"):
            t = "xl/" + t
        linhas = []
        for row in ET.fromstring(z.read(t)).iter("{%s}row" % NS["m"]):
            cel = {}
            for c in row.findall("m:c", NS):
                letras = re.match(r"[A-Z]+", c.get("r")).group(0)
                i = 0
                for ch in letras:
                    i = i * 26 + (ord(ch) - 64)
                v = c.find("m:v", NS)
                if c.get("t") == "s" and v is not None:
                    val = comp[int(v.text)]
                elif c.get("t") == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter("{%s}t" % NS["m"]))
                else:
                    val = v.text if v is not None else ""
                cel[i - 1] = val
            if cel:
                linhas.append([cel.get(i, "") for i in range(max(cel) + 1)])
        abas[s.get("name")] = linhas
    return abas


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", s.upper()).strip()


def chave_curso(nome):
    """Nome sem o prefixo de tipo, para casar catálogo e cadastro."""
    n = norm(nome)
    n = re.sub(r"^(CURSO )?(SUPERIOR DE )?(TECNICO|TECNOLOGIA|TECNOLOGO)( EM| DE)? ", "", n)
    return n


def num(x):
    try:
        return float(str(x).replace(",", "."))
    except ValueError:
        return None


def peso_ploa2027(x):
    """Na aba 'Cópia de PLOA 2027' os pesos 1,5 e 2,5 viraram datas (1/5 e 2/5 de 2026)."""
    v = num(x)
    if v is None:
        return None
    if v > 40000:
        d = datetime.date(1899, 12, 30) + datetime.timedelta(days=int(v))
        return float("%d.%d" % (d.day, d.month))
    return v


def peso_por_labs(n):
    """Critério de referência das Portarias 646/2022 e 243/2026 (Anexo, item 1)."""
    if n >= 4:
        return 2.5
    if n == 3:
        return 2.0
    if n == 2:
        return 1.5
    return 1.0


def ler_catalogo(nome):
    with open(os.path.join(AQUI, nome), encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def titulo(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)


# ---------------------------------------------------------------- análises
def cadastro_ploa2025(linhas):
    titulo("1. Cadastro público C6, aba PLOA 2025: peso por tipo de curso")
    regs = []
    for p in linhas[1:]:
        p = p + [""] * (8 - len(p))
        regs.append(dict(nome=norm(p[1]), eixo=norm(p[2]), tipo=norm(p[3]), peso=num(p[4]),
                         fec=num(p[5]), ch=num(p[6]), agro=norm(p[7])))
    print("linhas: %d" % len(regs))
    por = defaultdict(list)
    for r in regs:
        por[r["tipo"]].append(r)
    print("%-36s %6s %6s  %s" % ("tipo", "linhas", "nomes", "pesos (valor: linhas)"))
    for t, rs in sorted(por.items(), key=lambda kv: -len(kv[1])):
        c = Counter(r["peso"] for r in rs)
        print("%-36s %6d %6d  %s" % (t, len(rs), len(set(r["nome"] for r in rs)),
                                     ", ".join("%s: %d" % (k, v) for k, v in sorted(c.items(), key=lambda kv: str(kv[0])))))
    print("\nRegras de peso fixo conferidas contra o cadastro:")
    fixas = [("QUALIFICACAO PROFISSIONAL (FIC)", 1.0), ("FORMACAO INICIAL", 1.0), ("FORMACAO CONTINUADA", 1.0),
             ("LICENCIATURA", 2.5), ("MESTRADO", 3.75), ("MESTRADO PROFISSIONAL", 3.75),
             ("DOUTORADO", 3.75), ("DOUTORADO PROFISSIONAL", 3.75), ("ENSINO MEDIO", 1.5),
             ("ENSINO FUNDAMENTAL I", 2.0), ("ENSINO FUNDAMENTAL II", 1.5), ("ESPECIALIZACAO TECNICA", 1.0)]
    for t, w in fixas:
        rs = por.get(t, [])
        ok = sum(1 for r in rs if r["peso"] == w)
        print("  %-36s peso %-4s  %5d de %5d linhas%s" % (t, w, ok, len(rs), "" if ok == len(rs) else "  <-- exceções"))
    print("\nMesmo nome e tipo com mais de um peso (cadastro acumula versões):")
    for t in ("TECNICO", "TECNOLOGIA", "BACHARELADO", "ESPECIALIZACAO (LATO SENSU)"):
        m = defaultdict(set)
        for r in por[t]:
            m[r["nome"]].add(r["peso"])
        amb = sum(1 for v in m.values() if len(v) > 1)
        print("  %-36s %4d de %4d nomes (%.1f%%)" % (t, amb, len(m), 100.0 * amb / len(m)))
    print("\nFator de esforço de curso (coluna do cadastro; é insumo da PNP, não da Matriz):")
    for t in ("TECNICO", "TECNOLOGIA", "BACHARELADO", "LICENCIATURA", "ESPECIALIZACAO (LATO SENSU)", "MESTRADO"):
        fs = [r["fec"] for r in por[t] if r["fec"] is not None]
        print("  %-36s min %.2f  max %.2f  igual a 1,00 em %d de %d" % (t, min(fs), max(fs), sum(1 for f in fs if f == 1.0), len(fs)))
    print("\nBônus agropecuária = SIM, por tipo:")
    c = Counter(r["tipo"] for r in regs if r["agro"] == "SIM")
    print("  " + ", ".join("%s: %d" % kv for kv in c.most_common()))
    c = Counter(r["eixo"] for r in regs if r["agro"] == "SIM")
    print("  por eixo: " + ", ".join("%s: %d" % kv for kv in c.most_common()))
    print("\nCarga horária de catálogo no cadastro, por tipo (valor: linhas):")
    for t in ("TECNICO", "TECNOLOGIA", "BACHARELADO", "LICENCIATURA", "ESPECIALIZACAO (LATO SENSU)",
              "MESTRADO", "MESTRADO PROFISSIONAL", "DOUTORADO"):
        c = Counter(r["ch"] for r in por[t])
        print("  %-28s %s" % (t, ", ".join("%s: %d" % (("%g" % k) if k is not None else "vazio", v) for k, v in c.most_common(8))))
    return por


def cadastro_ploa2027(linhas):
    titulo("2. Cadastro público C6, aba 'Cópia de PLOA 2027' (pesos 1,5 e 2,5 recuperados de datas)")
    regs = []
    for p in linhas[1:]:
        p = p + [""] * (8 - len(p))
        regs.append(dict(nome=norm(p[0]), peso=peso_ploa2027(p[1]), agro=norm(p[2]), ch=num(p[3]),
                         eixo=norm(p[5]), tipo=norm(p[6])))
    print("linhas: %d (todas com situação Ativo)" % len(regs))
    por = defaultdict(list)
    for r in regs:
        por[r["tipo"]].append(r)
    for t, rs in sorted(por.items(), key=lambda kv: -len(kv[1])):
        c = Counter(r["peso"] for r in rs)
        print("  %-36s %4d  %s" % (t, len(rs), ", ".join("%s: %d" % (k, v) for k, v in sorted(c.items(), key=lambda kv: str(kv[0])))))
    return por


def comparar(nome_cat, catalogo, alvos, variantes):
    """alvos: {rotulo: {chave: set(pesos)}}"""
    for rot, mapa in alvos.items():
        print("\n-- %s x %s" % (nome_cat, rot))
        casados = [(c, mapa[chave_curso(c["denominacao"])]) for c in catalogo if chave_curso(c["denominacao"]) in mapa]
        print("   cursos do catálogo: %d | com peso no alvo: %d" % (len(catalogo), len(casados)))
        if not casados:
            continue
        for vnome, f in variantes:
            exato = unico = contido = 0
            dif = Counter()
            for c, pesos in casados:
                prev = peso_por_labs(f(c))
                if prev in pesos:
                    contido += 1
                if len(pesos) == 1:
                    unico += 1
                    real = next(iter(pesos))
                    if real == prev:
                        exato += 1
                    else:
                        dif[(prev, real)] += 1
            print("   %-46s peso único: %3d | iguais: %3d (%.0f%%) | previsto ∈ pesos do alvo: %3d de %3d"
                  % (vnome, unico, exato, 100.0 * exato / max(1, unico), contido, len(casados)))
            if dif:
                acima = sum(v for (p, r), v in dif.items() if r > p)
                abaixo = sum(v for (p, r), v in dif.items() if r < p)
                print("      divergências (previsto -> cadastrado): %s" % ", ".join(
                    "%s->%s: %d" % (p, r, v) for (p, r), v in sorted(dif.items())))
                print("      cadastro acima do previsto: %d | abaixo: %d" % (acima, abaixo))


def exemplos_divergentes(catalogo, mapa, f, limite=30):
    out = []
    for c in catalogo:
        k = chave_curso(c["denominacao"])
        if k in mapa and len(mapa[k]) == 1:
            real = next(iter(mapa[k]))
            prev = peso_por_labs(f(c))
            if real != prev:
                out.append("%s: %d lab. (+%d outros) -> previsto %s, cadastrado %s" % (
                    c["denominacao"], int(c["laboratorios_itens"]),
                    len(c["outros_ambientes"].split()), prev, real))
    for o in out[:limite]:
        print("      " + o)
    if len(out) > limite:
        print("      ... e mais %d" % (len(out) - limite))


def ler_matriz_ifes(caminho):
    abas = ler_xlsx(caminho)
    linhas = next(iter(abas.values()))
    regs = []
    for p in linhas:
        p = p + [""] * (11 - len(p))
        w = num(p[5])
        if w is None or not p[2] or p[1] == "Curso":
            continue
        regs.append(dict(nome=norm(p[1]), tipo=p[2].strip(), mod=p[3].strip(), peso=w, ch=num(p[6]),
                         alunos=num(p[7]) or 0, mt=num(p[8]) or 0))
    return regs


def main():
    ifes = None
    if "--matriz-ifes" in sys.argv:
        ifes = ler_matriz_ifes(sys.argv[sys.argv.index("--matriz-ifes") + 1])

    c6 = ler_xlsx(C6)
    p25 = cadastro_ploa2025(c6["PLOA 2025"])
    p27 = cadastro_ploa2027(c6["Cópia de PLOA 2027"])

    cnct = ler_catalogo("cnct-4ed-cursos.csv")
    cncst = ler_catalogo("cncst-4ed-cursos.csv")

    labs = lambda c: int(c["laboratorios_itens"])
    labs_pl = lambda c: int(c["laboratorios_itens"]) + int(c["laboratorios_itens_no_plural"])
    todos = lambda c: int(c["laboratorios_itens"]) + len(c["outros_ambientes"].split())
    variantes = [("V1 itens 'Laboratório…'", labs),
                 ("V2 V1 + 1 por item no plural ('Laboratórios…')", labs_pl),
                 ("V3 V1 + demais ambientes (oficina, unidade…)", todos)]

    def mapa(regs):
        m = defaultdict(set)
        for r in regs:
            if r["peso"] is not None:
                m[chave_curso(r["nome"])].add(r["peso"])
        return m

    titulo("3. CNCT (4ª ed., portal em 30/12/2026): laboratórios -> peso, contra os cadastros")
    c = Counter(labs(x) for x in cnct)
    print("cursos: %d | CH mínima: %s" % (len(cnct), dict(Counter(x["carga_horaria_minima_h"] for x in cnct))))
    print("itens 'Laboratório…' por curso (n: cursos): %s" % dict(sorted(c.items())))
    prev = Counter(peso_por_labs(labs(x)) for x in cnct)
    print("peso previsto por V1 (peso: cursos): %s" % dict(sorted(prev.items())))
    alvos = {"C6 PLOA 2027 (TECNICO)": mapa(p27["TECNICO"]), "C6 PLOA 2025 (TECNICO)": mapa(p25["TECNICO"])}
    if ifes:
        alvos["Ifes 2026 (técnico concomitante/subsequente)"] = mapa(
            [r for r in ifes if r["tipo"] in ("Técnico concomitante", "Técnico subsequente")])
    comparar("CNCT", cnct, alvos, variantes)
    print("\n   Divergências V1 contra C6 PLOA 2027:")
    exemplos_divergentes(cnct, alvos["C6 PLOA 2027 (TECNICO)"], labs, 60)

    titulo("4. CNCST (4ª ed., portal em 30/12/2026): laboratórios -> peso de TECNOLOGIA")
    print("cursos: %d | CH mínima: %s" % (len(cncst), dict(Counter(x["carga_horaria_minima_h"] for x in cncst))))
    alvos = {"C6 PLOA 2027 (TECNOLOGIA)": mapa(p27["TECNOLOGIA"]), "C6 PLOA 2025 (TECNOLOGIA)": mapa(p25["TECNOLOGIA"])}
    if ifes:
        alvos["Ifes 2026 (Tecnologia)"] = mapa([r for r in ifes if r["tipo"] == "Tecnologia"])
    comparar("CNCST", cncst, alvos, variantes)
    print("\n   Divergências V1 contra C6 PLOA 2027:")
    exemplos_divergentes(cncst, alvos["C6 PLOA 2027 (TECNOLOGIA)"], labs, 60)

    titulo("5. Carga horária: CH mínima do catálogo x 'CH' do cadastro C6 PLOA 2027")
    for rot, cat, tipo in (("CNCT x TECNICO", cnct, "TECNICO"), ("CNCST x TECNOLOGIA", cncst, "TECNOLOGIA")):
        m = defaultdict(set)
        for r in p27[tipo]:
            m[chave_curso(r["nome"])].add(r["ch"])
        ig = dif = 0
        ex = []
        for c in cat:
            k = chave_curso(c["denominacao"])
            if k in m:
                if float(c["carga_horaria_minima_h"]) in m[k]:
                    ig += 1
                else:
                    dif += 1
                    ex.append("%s: catálogo %s, cadastro %s" % (c["denominacao"], c["carga_horaria_minima_h"], sorted(m[k])))
        print("  %-22s iguais: %d | diferentes: %d" % (rot, ig, dif))
        for e in ex[:12]:
            print("      " + e)

    titulo("6. Verticalização: peso de TECNOLOGIA e BACHARELADO por eixo (C6 PLOA 2025)")
    for tipo in ("TECNICO", "TECNOLOGIA", "BACHARELADO", "ESPECIALIZACAO (LATO SENSU)"):
        print("  " + tipo)
        m = defaultdict(Counter)
        for r in p25[tipo]:
            m[r["eixo"]][r["peso"]] += 1
        for e, c in sorted(m.items()):
            tot = sum(c.values())
            moda, n = c.most_common(1)[0]
            print("    %-42s n=%4d  moda %s (%.0f%%)  %s" % (e, tot, moda, 100.0 * n / tot, dict(sorted(c.items()))))

    if ifes:
        titulo("7. Matriz Ifes 2026 (planilha derivada, não pública): peso e CH por tipo")
        por = defaultdict(list)
        for r in ifes:
            por[r["tipo"]].append(r)
        print("linhas: %d | alunos: %d | MT: %.1f" % (len(ifes), sum(r["alunos"] for r in ifes), sum(r["mt"] for r in ifes)))
        for t, rs in sorted(por.items()):
            pw = Counter(r["peso"] for r in rs)
            ch = Counter(r["ch"] for r in rs)
            chs = ", ".join("%g: %d" % kv for kv in ch.most_common(6))
            if len(ch) > 6:
                chs += ", … (%d valores, %g a %g)" % (len(ch), min(ch), max(ch))
            print("  %-28s linhas %3d | pesos %s | CH %s" % (
                t, len(rs), ", ".join("%s: %d" % kv for kv in sorted(pw.items())), chs))
        print("\n  Piso do integrado (mesmo curso, integrado x concomitante/subsequente):")
        m = defaultdict(dict)
        for r in ifes:
            if r["tipo"].startswith("Técnico"):
                m[r["nome"]].setdefault(r["tipo"], set()).add(r["peso"])
        for nome, d in sorted(m.items()):
            if "Técnico integrado" in d and len(d) > 1:
                outros = set().union(*[v for k, v in d.items() if k in ("Técnico concomitante", "Técnico subsequente")])
                if outros and outros != d["Técnico integrado"]:
                    print("    %-34s integrado %s | conc./subs. %s" % (nome, sorted(d["Técnico integrado"]), sorted(outros)))
        print("\n  Ifes x C6 PLOA 2027, peso por nome e tipo:")
        de_para = {"Técnico concomitante": "TECNICO", "Técnico subsequente": "TECNICO", "Tecnologia": "TECNOLOGIA",
                   "Bacharelado": "BACHARELADO", "Licenciatura": "LICENCIATURA", "Especialização": "ESPECIALIZACAO (LATO SENSU)"}
        for t, alvo in de_para.items():
            mp = defaultdict(set)
            for r in p27[alvo]:
                mp[chave_curso(r["nome"])].add(r["peso"])
            ok = nok = sem = 0
            ex = []
            vistos = set()
            for r in por[t]:
                k = (chave_curso(r["nome"]), r["peso"])
                if k in vistos:
                    continue
                vistos.add(k)
                if k[0] not in mp:
                    sem += 1
                elif r["peso"] in mp[k[0]]:
                    ok += 1
                else:
                    nok += 1
                    ex.append("%s: Ifes %s, cadastro %s" % (r["nome"], r["peso"], sorted(mp[k[0]])))
            print("    %-24s iguais %2d | diferentes %2d | sem par no cadastro %2d" % (t, ok, nok, sem))
            for e in ex[:8]:
                print("        " + e)


if __name__ == "__main__":
    main()

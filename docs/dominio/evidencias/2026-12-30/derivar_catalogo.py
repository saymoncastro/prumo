#!/usr/bin/env python3
"""Deriva a tabela enxuta (cnct-4ed-cursos.csv ou cncst-4ed-cursos.csv) do CSV oficial do catálogo.

Uso:
  python3 derivar_catalogo.py <catalogo_oficial.csv> [saida.csv]

Sem o segundo argumento, escreve na saída padrão. Aceita o arquivo em UTF-8 (resposta do serviço)
ou em ISO-8859-1 (como o botão "Catálogo em CSV" do portal grava). Detecta CNCT (12 colunas) ou
CNCST (13 colunas, com Cine Brasil). Só biblioteca padrão.

Regra de contagem, a mesma descrita no manifesto:
  laboratorios_itens           linhas de "Infraestrutura Mínima" que começam por Laboratório,
                               Laboratórios ou Labotarório (grafia do original)
  laboratorios_itens_no_plural quantas dessas começam por Laboratórios
  outros_ambientes             primeira palavra, sem acento, das demais linhas que não são biblioteca
"""
import csv
import io
import re
import sys
import unicodedata


def sem_acento(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def ler(caminho):
    bruto = open(caminho, "rb").read()
    try:
        texto = bruto.decode("utf-8")
    except UnicodeDecodeError:
        texto = bruto.decode("iso-8859-1")
    linhas = list(csv.reader(io.StringIO(texto, newline=""), delimiter=";", quotechar='"'))
    cab = linhas[0]
    return cab, [r for r in linhas[1:] if len(r) == len(cab)]


def derivar(cab, linhas):
    cst = len(cab) == 13
    i_ch, i_infra = (5, 11) if cst else (4, 10)
    yield ["eixo_tecnologico", "area_tecnologica", "denominacao", "carga_horaria_minima_h", "laboratorios_itens",
           "laboratorios_itens_no_plural", "outros_ambientes"] + (["cine_brasil"] if cst else [])
    e_lab = re.compile(r"^(laboratorio|laboratorios|labotarorio)\b|^laboratorio/")
    for r in linhas:
        itens = [sem_acento(x.strip()) for x in re.split(r"\n+", r[i_infra]) if x.strip()]
        labs = [x for x in itens if e_lab.search(x)]
        outros = [re.split(r"[\s,]", x)[0] for x in itens if not e_lab.search(x) and not x.startswith("biblioteca")]
        area = r[1].strip()
        if area.lower().startswith("este eixo"):
            area = ""
        ch = int(re.sub(r"\D", "", r[i_ch].split("hora")[0]))
        out = [r[0].strip(), area, r[2].strip(), str(ch), str(len(labs)),
               str(sum(1 for x in labs if x.startswith("laboratorios"))), " ".join(outros)]
        if cst:
            out.append(r[3].split(" ")[0])
        yield out


def main():
    cab, linhas = ler(sys.argv[1])
    destino = open(sys.argv[2], "w", encoding="utf-8", newline="") if len(sys.argv) > 2 else sys.stdout
    w = csv.writer(destino, delimiter=";", lineterminator="\n")
    for row in derivar(cab, linhas):
        w.writerow(row)


if __name__ == "__main__":
    main()

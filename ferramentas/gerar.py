"""Gera os CSVs em português a partir dos originais do jogo e de traducoes/*.txt.

    python ferramentas/gerar.py              gera a pasta Traducao_UYW2_PTBR
    python ferramentas/gerar.py --instalar   gera e copia para o jogo

O português ocupa as colunas do inglês; o francês fica intacto. Os CSVs
originais são guardados em originais/ (fora do git) na primeira execução.
Perguntas ficam em <Modo>.txt e Respostas da Casa em <Modo>.respostas.txt.
Formato das traduções: "#Id [coluna]texto [coluna]texto". Texto sem tradução
continua em inglês.
"""
import csv
import io
import os
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
JOGO = Path(os.environ.get("UYW2_DIR", r"E:\steam\steamapps\common\Use Your Words 2"))
CONTEUDO = Path("UseYourWords2_Data/StreamingAssets/Content")
ORIGINAIS = RAIZ / "originais"
SAIDA = RAIZ / "Traducao_UYW2_PTBR" / CONTEUDO

# Tudo que o jogo interpreta e que precisa sobreviver à tradução.
MARCAS = re.compile(r"<[^>]+>|\{\d+\}|\[NUMBER\]|%ANSWER%|♫|^\^\^")


def ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as f:
        return list(csv.reader(f))


def serializar(linhas):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\r\n").writerows(linhas)
    return buf.getvalue().encode("utf-8")


def ler_traducao(caminho):
    traducao = {}
    for n, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), 1):
        if not linha.strip():
            continue
        ident, resto = linha[1:].split(" ", 1)
        partes = re.split(r" ?\[(\d+)\]", resto)
        if linha[0] != "#" or partes[0] or ident in traducao:
            sys.exit(f"{caminho.name}:{n}: linha inválida ou Id repetido")
        traducao[ident] = {int(c): t for c, t in zip(partes[1::2], partes[2::2])}
    return traducao


def marcas(texto):
    return sorted(MARCAS.findall(texto))


def main():
    if not ORIGINAIS.exists():
        shutil.copytree(JOGO / CONTEUDO, ORIGINAIS)
        print("Originais guardados em", ORIGINAIS)

    SAIDA.mkdir(parents=True, exist_ok=True)
    erros = []
    prontos = {}
    for original in sorted(ORIGINAIS.glob("*.csv")):
        linhas = ler(original)
        if ler_de_bytes(serializar(linhas)) != linhas:
            erros.append(f"{original.name}: não sobrevive à regravação")
        ingles = {i for i, c in enumerate(linhas[0]) if c == "en" or "_en" in c}
        por_id = {l[0]: l for l in linhas[1:]}
        total = sum(bool(l[i].strip()) for l in linhas[1:] for i in ingles)
        feitos = 0

        traducoes = [
            item
            for arquivo in sorted((RAIZ / "traducoes").glob(f"{original.stem}*.txt"))
            for item in ler_traducao(arquivo).items()
        ]
        for ident, celulas in traducoes:
            for col, texto in celulas.items():
                onde = f"{original.stem} #{ident} [{col}]"
                if ident not in por_id or col not in ingles:
                    erros.append(f"{onde}: não existe no original")
                    continue
                antes = por_id[ident][col]
                if not antes.strip() or not texto.strip():
                    erros.append(f"{onde}: célula vazia")
                elif marcas(antes) != marcas(texto):
                    erros.append(f"{onde}: marcações diferentes: {antes!r} -> {texto!r}")
                por_id[ident][col] = texto
                feitos += 1

        prontos[original.name] = serializar(linhas)
        print(f"{original.stem:20} {feitos:5}/{total} textos")

    if erros:
        sys.exit("ERROS:\n" + "\n".join(erros))
    for nome, dados in prontos.items():
        (SAIDA / nome).write_bytes(dados)
    if "--instalar" in sys.argv:
        shutil.copytree(SAIDA, JOGO / CONTEUDO, dirs_exist_ok=True)
        print("Instalado em", JOGO)


def ler_de_bytes(dados):
    return list(csv.reader(io.StringIO(dados.decode("utf-8"), newline="")))


if __name__ == "__main__":
    main()

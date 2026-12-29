"""Gera o gráfico principal de cada análise a partir dos dados do repositório.

Uso: pip install pandas matplotlib && python gerar_graficos.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).parent
AZUL, LARANJA = "#257de0", "#f47230"
TINTA, TINTA_CLARA, GRADE = "#191919", "#666666", "#e4e4e4"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": TINTA,
    "axes.edgecolor": GRADE, "axes.labelcolor": TINTA_CLARA, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "xtick.color": TINTA_CLARA, "ytick.color": TINTA_CLARA, "ytick.left": False,
    "xtick.bottom": False, "grid.color": GRADE, "grid.linewidth": 0.8,
})


def nova_figura(titulo, subtitulo, altura=4.2):
    fig, ax = plt.subplots(figsize=(8, altura), layout="constrained")
    fig.suptitle(titulo, x=0.01, ha="left", fontsize=13, fontweight="bold")
    ax.set_title(subtitulo, loc="left", fontsize=10, color=TINTA_CLARA, pad=12, x=0)
    return fig, ax


def salvar(fig, pasta):
    destino = RAIZ / pasta / "img" / "resultado.png"
    destino.parent.mkdir(exist_ok=True)
    fig.savefig(destino, dpi=160, facecolor="white")
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def barras(pasta, titulo, subtitulo, serie, eixo_x="", altura=4.2):
    """Barras verticais com porcentagens. A série tem o rótulo no índice."""
    fig, ax = nova_figura(titulo, subtitulo, altura)
    colunas = ax.bar(serie.index.astype(str), serie.values, color=AZUL, width=0.62)
    ax.bar_label(colunas, [f"{v:.0%}" for v in serie], padding=3, color=TINTA)
    ax.yaxis.set_visible(False)
    ax.set_xlabel(eixo_x)
    salvar(fig, pasta)


def renda():
    df = pd.read_csv(RAIZ / "Adult-income/data/adult.csv")
    niveis = {
        "Até o 12º ano": df["educational-num"] <= 8, "Ensino médio": df["educational-num"] == 9,
        "Superior\nincompleto": df["educational-num"] == 10, "Técnico": df["educational-num"].isin([11, 12]),
        "Graduação": df["educational-num"] == 13, "Mestrado": df["educational-num"] == 14,
        "Profissional\nou doutorado": df["educational-num"] >= 15,
    }
    alta = df["income"].eq(">50K")
    barras("Adult-income", "A renda alta cresce com a escolaridade",
           "Pessoas que ganham mais de US$ 50 mil por ano, por escolaridade",
           pd.Series({nome: alta[filtro].mean() for nome, filtro in niveis.items()}))


def apple():
    # O arquivo se chama "amazon", mas as cotações são da Apple (ver Amazon/README.md)
    df = pd.read_csv(RAIZ / "Amazon/data/amazon_stock_price.csv", parse_dates=["Date"])
    preco = df.set_index("Date")["Close"]
    fig, ax = nova_figura("A ação da Apple caiu 82% antes de disparar",
                          "Preço de fechamento em dólares, em escala logarítmica")
    ax.plot(preco, color=AZUL, linewidth=1.6)
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
    ax.grid(axis="y")
    fundo = (preco / preco.cummax()).idxmin()
    for dia, texto, desloca in (
        (preco[:fundo].idxmax(), "Pico de 2000", (0, 14)),
        (fundo, "82% abaixo do pico, em abr/2003", (12, -4)),
        (preco.idxmax(), "Máxima\nem jan/2022", (-68, -4)),
    ):
        # O fundo é medido em relação ao pico anterior, e não é a mínima da série
        ax.plot(dia, preco[dia], "o", color=AZUL, markersize=8, markeredgecolor="white", markeredgewidth=2)
        ax.annotate(texto, (dia, preco[dia]), xytext=desloca, textcoords="offset points", color=TINTA)
    salvar(fig, "Amazon")


def cirrose():
    df = pd.read_csv(RAIZ / "Cirrhosis/data/cirrhosis.csv")
    faixas = pd.cut(df["Bilirubin"], [0, 1.2, 3, 6, 30], labels=["Até 1,2", "1,3 a 3", "3,1 a 6", "Acima de 6"])
    barras("Cirrhosis", "A mortalidade cresce com a bilirrubina",
           "Pacientes que morreram durante o acompanhamento, por faixa de bilirrubina",
           df["Status"].eq("D").groupby(faixas, observed=True).mean(), "Bilirrubina (mg/dL)")


def temperatura():
    df = pd.read_csv(RAIZ / "GlobalTemperatures/data/GlobalTemperatures.csv", parse_dates=["dt"])
    media = df.groupby(df["dt"].dt.year)["LandAndOceanAverageTemperature"].mean().dropna()
    desvio = media - media.loc[1850:1900].mean()
    fig, ax = nova_figura("O planeta aqueceu 0,9 °C desde o século 19",
                          "Diferença em relação à média de 1850 a 1900, em °C (continentes e oceanos)")
    ax.axhline(0, color=TINTA_CLARA, linewidth=0.8)
    ax.plot(desvio, color=AZUL, alpha=0.35, linewidth=1.2, label="Média do ano")
    ax.plot(desvio.rolling(10).mean(), color=AZUL, linewidth=2.2, label="Média de 10 anos")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:+.1f}".replace(".", ",") if abs(v) > 1e-9 else "0"))
    ax.grid(axis="y")
    ax.legend(frameon=False, loc="upper left")
    salvar(fig, "GlobalTemperatures")


def netflix():
    df = pd.read_csv(RAIZ / "Netflix/data/netflix_data.csv")
    ano = pd.to_datetime(df["date_added"].str.strip(), errors="coerce").dt.year
    por_ano = df.groupby([ano, "type"]).size().unstack(fill_value=0).loc[2015:2020]
    fig, ax = nova_figura("O catálogo cresceu mais em filmes, mas as séries não pararam",
                          "Títulos adicionados por ano, entre os que estavam no catálogo em janeiro de 2021")
    for tipo, nome, cor in (("Movie", "Filmes", AZUL), ("TV Show", "Séries", LARANJA)):
        ax.plot(por_ano[tipo], color=cor, linewidth=2, marker="o", markersize=8, markeredgecolor="white",
                markeredgewidth=1.5)
        ax.annotate(f"{nome}: {por_ano[tipo].iloc[-1]}", (2020, por_ano[tipo].iloc[-1]), xytext=(10, -4),
                    textcoords="offset points", color=TINTA)
    ax.set_xticks(por_ano.index, por_ano.index.astype(int))
    ax.set_xlim(2014.8, 2020.95)
    ax.set_ylim(0)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", ".")))
    ax.grid(axis="y")
    salvar(fig, "Netflix")


def estudantes():
    df = pd.read_csv(RAIZ / "Student-perfomace/data/StudentsPerformance.csv")
    df["media"] = df[["math score", "reading score", "writing score"]].mean(axis=1)
    grupos = {
        ("test preparation course", "none"): "Sem curso preparatório",
        ("test preparation course", "completed"): "Com curso preparatório",
        ("lunch", "free/reduced"): "Almoço gratuito ou com desconto",
        ("lunch", "standard"): "Almoço padrão",
    }
    valores = pd.Series({nome: df.loc[df[c] == v, "media"].mean() for (c, v), nome in grupos.items()})
    fig, ax = nova_figura("Preparação e condição econômica pesam cerca de 8 pontos",
                          "Média das três provas, de 0 a 100", 3.4)
    linhas = ax.barh([4.2, 3.4, 2, 1.2], valores, color=AZUL, height=0.6)
    ax.set_yticks([4.2, 3.4, 2, 1.2], valores.index)
    ax.bar_label(linhas, [f"{v:.1f}".replace(".", ",") for v in valores], padding=4, color=TINTA)
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)
    salvar(fig, "Student-perfomace")


def doacoes():
    df = pd.read_csv(RAIZ / "Transfusion/data/transfusion.csv")
    meses, doou = df.iloc[:, 0], df.iloc[:, 4]
    faixas = pd.cut(meses, [-1, 3, 6, 12, 100], labels=["Até 3", "4 a 6", "7 a 12", "Mais de 12"])
    barras("Transfusion", "Quem doou há pouco tempo volta mais",
           "Doadores que voltaram em março de 2007, por tempo desde a última doação",
           doou.groupby(faixas, observed=True).mean(), "Meses desde a última doação")


if __name__ == "__main__":
    for gerar in (renda, apple, cirrose, temperatura, netflix, estudantes, doacoes):
        gerar()

# Doação de sangue

Quais doadores têm mais chance de voltar a doar?

![Barras: 38% de quem doou há até 3 meses voltou, contra 9% depois de um ano](img/resultado.png)

## Principais conclusões

- **Tempo desde a última doação:** 38% de quem doou há até 3 meses voltou, contra 9% de quem estava parado havia mais de um ano.
- **Frequência:** 13% de quem doou uma única vez voltou. Com mais de 15 doações, foram 49%.
- **Coluna repetida:** o volume doado é sempre 250 vezes o número de doações, então não acrescenta informação.
- **Modelo:** a regressão logística acerta 79% no teste, mas só identifica 6 dos 29 doadores que voltaram.

## Limites da análise

- Só 24% dos doadores voltaram. Por isso, a acurácia parece melhor do que o modelo realmente é.
- A faixa com mais de 15 doações tem só 39 pessoas.
- Há 215 linhas repetidas, que podem ser doadores diferentes com os mesmos números.

## Dados

748 doadores e 5 colunas, em `data/transfusion.csv`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook EDA-transfusion.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

## Fonte

[Blood Transfusion Service Center, UCI](https://archive.ics.uci.edu/ml/datasets/Blood+Transfusion+Service+Center)

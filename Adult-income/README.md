# Renda de adultos

Quais características aparecem com mais frequência entre quem ganha mais de US$ 50 mil por ano?

![Barras: a parcela com renda alta sobe de 6% a 73% conforme a escolaridade](img/resultado.png)

## Principais conclusões

- **Escolaridade:** a parcela com renda alta vai de 6% entre quem não concluiu o ensino médio a 73% entre quem tem formação profissional ou doutorado.
- **Gênero:** 30% dos homens têm renda alta, contra 11% das mulheres.
- **Horas de trabalho:** entre quem trabalha 40 horas por semana, são 21%. Acima disso, cerca de 40%.
- **Estado civil:** 45% dos casados têm renda alta, contra 5% de quem nunca se casou. Parte da diferença pode vir da idade.

## Limites da análise

- Os números mostram associação, não causa.
- Só 24% das pessoas têm renda alta. Um modelo que sempre responda "não" acerta 76%, então a acurácia sozinha engana.
- Há 6.465 valores marcados com `?` e 52 linhas repetidas. O notebook troca os `?` pelo valor mais comum da coluna.

## Dados

48.842 pessoas e 15 colunas, em `data/adult.csv`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook EDA-Adult-income.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

## Fonte

[Adult, UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/adult)

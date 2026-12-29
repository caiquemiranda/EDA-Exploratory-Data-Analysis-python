# Cirrose biliar primária

Quais exames e condições acompanham a mortalidade dos pacientes?

![Barras: a mortalidade sobe de 16% a 77% conforme a bilirrubina](img/resultado.png)

## Principais conclusões

- **Bilirrubina:** a mortalidade vai de 16%, com até 1,2 mg/dL, a 77%, acima de 6 mg/dL.
- **Estágio da doença:** 10% dos pacientes no estágio 1 morreram, contra 58% no estágio 4.
- **Tratamento:** a mortalidade foi parecida com D-penicilamina (41%) e com placebo (39%).

## Limites da análise

- Os percentuais não descontam o tempo de acompanhamento, diferente para cada paciente. O ideal seria uma análise de sobrevivência.
- 89% dos pacientes são mulheres.
- 106 dos 418 pacientes não participaram do ensaio e estão sem vários exames.
- É um estudo de dados, sem valor para decisões médicas.

## Dados

418 pacientes e 20 colunas, em `data/cirrhosis.csv`. Durante o acompanhamento, 161 morreram e 25 receberam transplante.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook EDA-Cirrhosis.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

## Fonte

[Cirrhosis Prediction Dataset, Kaggle](https://www.kaggle.com/datasets/fedesoriano/cirrhosis-prediction-dataset)

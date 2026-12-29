# Catálogo da Netflix

Como o catálogo da Netflix cresceu e do que ele é feito?

![Linhas: filmes e séries adicionados por ano, de 2015 a 2020](img/resultado.png)

## Principais conclusões

- **Composição:** 69% dos títulos são filmes e 31% são séries.
- **Crescimento:** os títulos adicionados por ano passaram de 88, em 2015, para mais de 2.100 em 2019. Em 2020, só as séries continuaram crescendo.
- **Origem:** 37% dos títulos são só dos Estados Unidos. A Índia vem em seguida, com 12%.
- **Séries curtas:** 67% das séries têm uma única temporada.
- **Filmes mais curtos:** a duração média caiu de 113 minutos, nos lançados na década de 2000, para 97 na de 2010.

## Limites da análise

- Os dados são um retrato de janeiro de 2021. Títulos que já tinham saído do catálogo não aparecem, o que afeta a comparação entre anos.
- A média dos filmes inclui especiais e documentários curtos.
- Faltam o diretor em 2.389 títulos e o país em 507.

## Dados

7.787 títulos e 11 colunas, em `data/netflix_data.csv`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook EDA-Netflix.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

## Fonte

[Netflix Movies and TV Shows, Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)

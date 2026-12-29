# Análise exploratória de dados em Python

Sete análises de dados públicos, da limpeza às conclusões. Cada pasta traz os dados, o notebook e um README com os resultados e os limites da análise.

| Análise | Principal conclusão |
|---|---|
| [Temperatura global](GlobalTemperatures) | O planeta aqueceu 0,9 °C desde o século 19, e 1,5 °C nos continentes |
| [Doação de sangue](Transfusion) | 38% de quem doou há até 3 meses volta, contra 9% depois de um ano |
| [Cirrose](Cirrhosis) | A mortalidade vai de 16% a 77% conforme a bilirrubina |
| [Renda de adultos](Adult-income) | A parcela com renda alta vai de 6% a 73% conforme a escolaridade |
| [Catálogo da Netflix](Netflix) | 69% do catálogo são filmes, e 67% das séries têm só uma temporada |
| [Desempenho de estudantes](Student-perfomace) | Curso preparatório e condição econômica acompanham diferenças de cerca de 8 pontos |
| [Ação da Apple](Amazon) | A ação perdeu 82% entre 2000 e 2003 e terminou 2022 valendo 820 vezes o preço de 1997 |

![Temperatura global de 1850 a 2015, com alta acelerada depois de 1975](GlobalTemperatures/img/resultado.png)

## Como usar

```bash
git clone https://github.com/caiquemiranda/EDA-Exploratory-Data-Analysis-python.git
cd EDA-Exploratory-Data-Analysis-python/Netflix
pip install -r requirements.txt
jupyter notebook EDA-Netflix.ipynb
```

Para gerar de novo os gráficos dos READMEs, rode na raiz:

```bash
pip install pandas matplotlib
python gerar_graficos.py
```

## Tecnologias

Python, pandas, NumPy, Matplotlib, Seaborn, SciPy e scikit-learn.

## Licença

[MIT](LICENSE)

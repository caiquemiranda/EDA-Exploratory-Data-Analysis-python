# Desempenho de estudantes

O que diferencia as notas de matemática, leitura e escrita?

![Barras: médias maiores com curso preparatório e com almoço padrão](img/resultado.png)

## Principais conclusões

- **Curso preparatório:** quem concluiu o curso tirou, em média, 72,7. Quem não fez, 65,0.
- **Condição econômica:** alunos com almoço padrão tiveram média 70,8, contra 62,2 dos que recebem almoço gratuito ou com desconto.
- **Gênero:** as meninas foram melhor em leitura (72,6 contra 65,5) e os meninos em matemática (68,7 contra 63,6).
- **Leitura e escrita andam juntas:** a correlação entre as duas notas é de 0,95.

## Limites da análise

- As diferenças mostram associação. Não dá para afirmar que o curso causou a nota maior.
- Os dados não trazem escola, data nem hábitos de estudo.

## Dados

1.000 estudantes e 8 colunas, em `data/StudentsPerformance.csv`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook EDA-Student-perfomace.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

## Fonte

[Students Performance in Exams, Kaggle](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

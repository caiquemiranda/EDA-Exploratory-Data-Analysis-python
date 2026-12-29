# Preço de ação de tecnologia (1997 a 2022)

Como se comportaram o preço, o volume e o risco de uma ação ao longo de 25 anos?

![Linha em escala logarítmica: queda de 82% entre 2000 e 2003 e alta até 2022](img/resultado.png)

> **Atenção:** o arquivo e o notebook se chamam "amazon", mas as cotações são da **Apple**. O fechamento de US$ 182,01 em 03/01/2022, por exemplo, é o da Apple nesse dia.

## Principais conclusões

- **Valorização:** o preço foi de US$ 0,16 a US$ 129,93, cerca de 820 vezes o valor inicial.
- **Queda:** entre março de 2000 e abril de 2003, a ação perdeu 82% do valor.
- **Pior dia:** em 29/09/2000, ela caiu 52% em um único pregão.
- **Risco:** a volatilidade anual foi de 88% em 2000 e de 18% em 2017, a menor do período.

## Limites da análise

- Os preços consideram desdobramentos, mas não dividendos. O notebook descarta a coluna `Adj Close`, que os inclui.
- A coluna `Market Cap` do notebook é preço vezes volume, ou seja, o valor negociado no dia, e não o valor de mercado da empresa.
- A previsão com rede neural (LSTM) está no notebook sem resultados salvos.

## Dados

6.451 pregões, de 15/05/1997 a 30/12/2022, em `data/amazon_stock_price.csv`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook amazon.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

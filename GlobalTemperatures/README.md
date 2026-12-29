# Temperatura global (1750 a 2015)

Quanto a temperatura da Terra mudou desde o século 19?

![Linhas: temperatura global de 1850 a 2015, com alta acelerada depois de 1975](img/resultado.png)

## Principais conclusões

- **Aquecimento:** a média de 2006 a 2015 ficou 0,9 °C acima da média de 1850 a 1900.
- **Continentes:** considerando só a terra firme, o aumento foi de 1,5 °C.
- **Ritmo recente:** desde 1975, a temperatura sobe cerca de 0,16 °C por década.
- **Recorde:** 2015 é o ano mais quente da série, e os dez mais quentes são de 1998 em diante.

## Limites da análise

- As medições antigas são menos confiáveis: a incerteza média caiu de 2,6 °C, entre 1750 e 1799, para menos de 0,1 °C a partir de 2000.
- Os dados dos oceanos só começam em 1850 e terminam em 2015.
- O modelo do notebook estima a temperatura global a partir da terrestre do mesmo mês. Ele não prevê o futuro.

## Dados

3.192 meses e 9 colunas, em `data/GlobalTemperatures.csv`.

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook Weather-Prediction.ipynb
```

O gráfico acima é gerado pelo script [`gerar_graficos.py`](../gerar_graficos.py), na raiz do repositório.

## Fonte

[Berkeley Earth](http://berkeleyearth.org/data/)

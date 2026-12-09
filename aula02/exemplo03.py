import pandas as pd
import numpy as np

#obter os dados
df_planilha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')
print(df_planilha_de_custo.head())

# Preparando os dados

df_planilha_de_custo['Custo Total (R$)'] = (
    df_planilha_de_custo['Preco de Compra (R$)']+
   (df_planilha_de_custo['Preco de Compra (R$)'] * df_planilha_de_custo['Imposto (%)'] / 100)+
   df_planilha_de_custo['Frete (R$)']+
   df_planilha_de_custo['Taxa Operacional (R$)']
)

# print('\n\n========Exibindo os custos dos produtos===========')
# print(df_planilha_de_custo [['Produto', 'Custo Total (R$)']])

# Numpy - uma biblioteca que é boa para fazer contas no python

# Array Numpy - Ganho de performance - Array é uma estrutura unidimencional, parecido com as séries

array_custo_total = np.array(df_planilha_de_custo['Custo Total (R$)'])

media = np.mean(array_custo_total)
mediana = np.median(df_planilha_de_custo['Custo Total (R$)'])

print(f'Média: {media}')

print (f'Mediana: {mediana}')

#Medidas de posição
#Obtendo quatris
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print(f'\n\nQuartis: ')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')

print ('\n Produtos com mais custo: ')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] > q3])

print ('\n Produtos com menor custo: ')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] < q1])
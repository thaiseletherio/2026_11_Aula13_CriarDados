import pandas as pd

df_vendasroupas = pd.read_excel('./aula02/vendas_roupas.xlsx')
media_faturamento = df_vendasroupas ['Faturamento Total (R$)'].mean()

print(df_vendasroupas.head)

print('\n==========Unidades Vendidas=============')
print(f'Unidades Vendidas no Período: {df_vendasroupas['Unidades Vendidas'].sum()}')

print('\n==========Média de Preços=============')
print(f'Preço médio: R$ {df_vendasroupas['Preco por Unidade (R$)'].mean()}')

print('\n==========Maior Valor=============')
print(f'Maior faturamento R$ {round (df_vendasroupas['Faturamento Total (R$)']).max()}')

print('\n==========Menor Valor=============')
print(f'Menor faturamento R$ {round (df_vendasroupas['Faturamento Total (R$)']).min()}')

print('\n====================================Produtos com Avaliações Ruins=======================================') 
print(df_vendasroupas [df_vendasroupas ['Satisfacao'] == 'BAIXO'])


print('\n==================================Produtos com Faturamento Maior que a Média=======================================') 
print(df_vendasroupas [df_vendasroupas ['Faturamento Total (R$)'] > media_faturamento])
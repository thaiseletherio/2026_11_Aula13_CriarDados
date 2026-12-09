import pandas as pd

#recebendo os dados

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')

#print (df_vendas.head(10)
print(df_vendas.head)

print('\nFaturamento Total (R$)')
print(f'{df_vendas['Faturamento Total (R$)'].sum()} ')

print('\nMínimo valor de faturamento (R$)')
print(f'{df_vendas['Faturamento Total (R$)'].min()} ')

print('\nMáximo valor de faturamento (R$)')
print(f'{df_vendas['Faturamento Total (R$)'].max()} ')

print('\nMédia do Faturamento (R$)')
print(f'Valor R$ {round [df_vendas['Faturamento Total (R$)'].mean(), 2]}')
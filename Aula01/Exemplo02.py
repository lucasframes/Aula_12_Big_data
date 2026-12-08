import pandas as pd

df_vendas = pd.read_excel('./Aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\nMaior Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].max())

print('\nMaior Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nTotal geral: ')
print(df_vendas['Faturamento Total (R$)'].sum())


import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

serie = pd.Series(estoque)
 
print('1 - estoque completo')
print(serie)

print('\nQuantidade de 8° produtos:')
print(serie[7])

print('\nProdutos do indice 20 a 30:')
print(serie[20 : 31])

print('\nProdutos nas posições 3, 7 ,15:')
print(serie[[3, 7, 15]])

print('\nEstoque com acrescimos de 10 unidades:')
print(serie + 10)

print('\nRedução de 5 unidades:')
print(serie - 5)

print('\nProdução de estoque superior 50:')
print(serie [serie > 50])

print('\nProduos com exatamente 30 unidades:')
print(serie [serie== 30])


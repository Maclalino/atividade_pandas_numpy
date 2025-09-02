# Exercício 4: Matriz de Dados
# Uma empresa tem vendas em 3 produtos durante 4 meses:
# Linhas = produtos, Colunas = meses

import numpy as np

vendas_matriz = np.array([
[1500, 1800, 1650, 1900], # Produto A
[2200, 2100, 2400, 2300], # Produto B
[800, 950, 900, 1100] # Produto C
])

# a) Calcule o total de vendas por produto
total_por_produto = np.sum(vendas_matriz, axis=1)

# b) Calcule o total de vendas por mês
total_por_mes = np.sum(vendas_matriz, axis=0)

# c) Encontre o produto mais vendido
produto_top = np.argmax(total_por_produto)

# d) Encontre o mês com maiores vendas
mes_top = np.argmax(total_por_mes)

produtos = ['Produto A', 'Produto B', 'Produto C']
meses = ['Jan', 'Fev', 'Mar', 'Abr']

print(f"Vendas por produto: {dict(zip(produtos, total_por_produto))}")
print(f"Vendas por mês: {dict(zip(meses, total_por_mes))}")
print(f"Produto mais vendido: {produtos[produto_top]}")
print(f"Mês com maiores vendas: {meses[mes_top]}")

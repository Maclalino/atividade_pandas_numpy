# Exercício 3: Análise de Vendas Semanais
# Uma loja registrou as seguintes vendas por dia da semana:
import numpy as np

dias_semana = np.array(['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sab', 'Dom'])
vendas = np.array([1200, 980, 1150, 1300, 1800, 2200, 1600])

# a) Qual foi o dia com maior venda?
dia_maior_venda = np.argmax(vendas)

# b) Qual foi o dia com menor venda?
dia_menor_venda = np.argmin(vendas)

# c) Calcule a venda total da semana
total_semana = np.sum(vendas)

# d) Calcule a média diária
media_diaria = np.mean(vendas)

print(f"Dia com maior venda: {dias_semana[dia_maior_venda]} (R$ {vendas[dia_maior_venda]})")
print(f"Dia com menor venda: {dias_semana[dia_menor_venda]} (R$ {vendas[dia_menor_venda]})")
print(f"Total da semana: R$ {total_semana}")
print(f"Média diária: R$ {media_diaria:.2f}")
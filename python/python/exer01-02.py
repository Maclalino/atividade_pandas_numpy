# Atividade para ser feita em dupla e entregue em pdf pelos dois membros da dupla no ulife.

# Lista de Exercícios: Pandas e NumPy com Estatística Básica
# Instruções Gerais
# Resolva os exercícios em ordem crescente de dificuldade
# Use NumPy para cálculos matemáticos e Pandas para manipulação de dados
# Teste seu código e verifique os resultados
# Consulte a documentação quando necessário

# Exercícios com NumPy
# Exercício 1: Medidas de Tendência Central
# Você tem as notas de um aluno em 8 provas: [7.5, 8.2, 6.8, 9.1, 7.0, 8.5, 6.9, 8.8]
import numpy as np

notas = np.array([7.5, 8.2, 6.8, 9.1, 7.0, 8.5, 6.9, 8.8])

# a) Calcule a média das notas
media = np.mean(notas)

# b) Calcule a mediana
mediana = np.median(notas)

# c) Encontre a nota máxima e mínima
nota_max = np.max(notas)
nota_min = np.min(notas)

print(f"Média: {media:.2f}")
print(f"Mediana: {mediana:.2f}")
print(f"Nota máxima: {nota_max}")
print(f"Nota mínima: {nota_min}")


# Exercício 2: Medidas de Dispersão
# Com as mesmas notas do exercício anterior:
# a) Calcule o desvio padrão
desvio_padrao = np.std(notas)
# b) Calcule a variância
variancia = np.var(notas)

# c) Calcule o coeficiente de variação (desvio_padrão / média)
coef_variacao = (desvio_padrao / media)

print(f"Desvio padrão: {desvio_padrao:.2f}")
print(f"Variância: {variancia:.2f}")
print(f"Coeficiente de variação: {coef_variacao:.2f}")









# Exercícios com Pandas
# Exercício 5: Criação e Análise de DataFrame
# Crie um DataFrame com dados de funcionários:

import pandas as pd

dados_funcionarios = {
    'nome': ['Ana', 'Carlos', 'Bruno', 'Diana', 'Eduardo'],
    'idade': [28, 35, 29, 42, 31],
    'salario': [4500, 6200, 5100, 7800, 5500],
    'departamento': ['TI', 'Vendas', 'TI', 'RH', 'Vendas'],
    'anos_empresa': [3, 8, 2, 12, 5]
}

df_funcionarios = pd.DataFrame(dados_funcionarios)

# a) Exiba as primeiras 3 linhas
primeiras_linhas = df_funcionarios.head(3)

# b) Calcule a idade média dos funcionários
idade_media = df_funcionarios['idade'].mean()

# c) Encontre o salário máximo e mínimo
salario_max = df_funcionarios['salario'].max()
salario_min = df_funcionarios['salario'].min()

# d) Quantos funcionários há em cada departamento?
funcionarios_depto = df_funcionarios['departamento'].value_counts()

print("Primeiras 3 linhas:")
print(primeiras_linhas)
print(f"\nIdade média: {idade_media:.1f} anos")
print(f"Salário máximo: R$ {salario_max}")
print(f"Salário mínimo: R$ {salario_min}")
print(f"\nFuncionários por departamento:")
print(funcionarios_depto)


# Exercício 6: Filtros e Seleções
# Usando o DataFrame do exercício anterior:
# a) Selecione funcionários com mais de 30 anos
funcionarios_30plus = df_funcionarios[df_funcionarios['idade'] > 30]

# b) Selecione funcionários do departamento de TI
funcionarios_ti = df_funcionarios[df_funcionarios['departamento'] == 'TI']

# c) Selecione funcionários com salário acima da média
salario_medio = df_funcionarios['salario'].mean()
funcionarios_acima_media = df_funcionarios[df_funcionarios['salario'] > salario_medio]

# d) Crie uma nova coluna com o salário anual
df_funcionarios['salario_anual'] = df_funcionarios['salario'] * 12

print("Funcionários com mais de 30 anos:")
print(funcionarios_30plus['nome'].values)
print(f"\nFuncionários de TI:")
print(funcionarios_ti['nome'].values)
print(f"\nFuncionários com salário acima da média (R$ {salario_medio:.2f}):")
print(funcionarios_acima_media['nome'].values)
print(f"\nDataFrame com salário anual:")
print(df_funcionarios[['nome', 'salario', 'salario_anual']])

# Exercício 7: Agrupamentos e Estatísticas
# Continue com o DataFrame de funcionários:
# a) Calcule o salário médio por departamento
salario_medio_depto = df_funcionarios.groupby('departamento')['salario'].mean()

# b) Calcule a idade média por departamento
idade_media_depto = df_funcionarios.groupby('departamento')['idade'].mean()

# c) Encontre o funcionário mais experiente de cada departamento
mais_experiente = df_funcionarios.loc[df_funcionarios.groupby('departamento')['anos_empresa'].idxmax()]


# d) Crie um resumo estatístico dos salários por departamento
resumo_salarios = df_funcionarios.groupby('departamento')['salario'].describe()

print("Salário médio por departamento:")
print(salario_medio_depto)
print(f"\nIdade média por departamento:")
print(idade_media_depto)
print(f"\nFuncionário mais experiente por departamento:")
print(mais_experiente[['nome', 'departamento', 'anos_empresa']])
print(f"\nResumo estatístico dos salários por departamento:")
print(resumo_salarios)

# Exercício 8: Correlação e Análise
# Analise a relação entre variáveis:
# a) Calcule a correlação entre idade e salário
correlacao_idade_salario = df_funcionarios['idade'].corr(df_funcionarios['salario'])

# b) Calcule a correlação entre anos na empresa e salário
correlacao_experiencia_salario = df_funcionarios['anos_empresa'].corr(df_funcionarios['salario'])

# c) Crie uma coluna com a faixa etária


def classificar_idade(idade):
    if idade < 30:
        return 'Jovem'
    elif idade < 40:
        return 'Adulto'
    else:
        return 'Experiente'


df_funcionarios['faixa_etaria'] = df_funcionarios['idade'].apply(classificar_idade)

# d) Calcule o salário médio por faixa etária
salario_por_faixa = df_funcionarios.groupby('faixa_etaria')['salario'].mean()

print(f"Correlação idade x salário: {correlacao_idade_salario:.3f}")
print(
    f"Correlação experiência x salário: {correlacao_experiencia_salario:.3f}")
print(f"\nSalário médio por faixa etária:")
print(salario_por_faixa)

# Exercícios Integrados (NumPy + Pandas)
# Exercício 9: Simulação de Dados de Vendas
# Simule e analise dados de vendas usando ambas as bibliotecas:

import numpy as np
import pandas as pd

# Simular dados (use random seed para reproduzibilidade)
np.random.seed(42)

# a) Crie 100 valores de vendas com distribuição normal (média=1000, desvio=200)
vendas_simuladas = np.random.normal(loc=1000, scale=200, size=100)

# b) Crie datas para 100 dias consecutivos
datas = pd.date_range(start='2025-01-01', periods=100, freq='D')

# c) Crie um DataFrame com as vendas e datas
df_vendas_sim = pd.DataFrame({
    'data': datas,
    'vendas': vendas_simuladas
})

# d) Calcule estatísticas básicas usando NumPy
media_np = np.mean(vendas_simuladas)
desvio_np = np.std(vendas_simuladas)
mediana_np = np.median(vendas_simuladas)

# e) Confirme com Pandas
estatisticas_pd = df_vendas_sim["vendas"].describe()

print("Estatísticas com NumPy:")
print(f"Média: R$ {media_np:.2f}")
print(f"Desvio: R$ {desvio_np:.2f}")
print(f"Mediana: R$ {mediana_np:.2f}")
print(f"\nEstatísticas com Pandas:")
print(estatisticas_pd)


# Exercício 10: Análise Temporal
# Continue com os dados simulados:
# a) Adicione uma coluna com o mês
df_vendas_sim['mes'] = df_vendas_sim['data'].dt.month

# b) Calcule a média de vendas por mês
vendas_por_mes = df_vendas_sim.groupby('mes')['vendas'].mean()

# c) Encontre o mês com maior variação (desvio padrão)
variacao_por_mes = df_vendas_sim.groupby('mes')['vendas'].std()
mes_maior_variacao = variacao_por_mes.idxmax()

# d) Crie uma coluna com vendas acumuladas
df_vendas_sim['vendas_acumuladas'] = np.cumsum(df_vendas_sim['vendas'])

# e) Identifique os dias com vendas acima de 1200
dias_boas_vendas = df_vendas_sim[df_vendas_sim['vendas'] > 1200]

print("Vendas médias por mês:")
print(vendas_por_mes)
print(f"\nMês com maior variação: {mes_maior_variacao}")
print(f"Número de dias com vendas > R$ 1200: {len(dias_boas_vendas)}")
print(
    f"Vendas acumuladas no último dia: R$ {df_vendas_sim['vendas_acumuladas'].iloc[-1]:.2f}")

# Respostas e Dicas
# Dicas importantes:
# NumPy: Use np.mean(), np.std(), np.median(), np.max(), np.min()
# Pandas: Use df.mean(), df.std(), df.describe(), df.groupby()
# Filtros: df[df['coluna'] > valor]
# Correlação: df['col1'].corr(df['col2'])
# Apply: df['coluna'].apply(funcao)
# Para verificar suas respostas:
# Execute cada exercício e compare com os resultados esperados. Se houver dúvidas, consulte a documentação oficial do NumPy e Pandas ou peça ajuda ao instrutor.

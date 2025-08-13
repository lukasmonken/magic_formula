import pandas as pd
import quantstats as qs
import matplotlib.pyplot as plt

dados_empresas = pd.read_csv('dados_empresas.csv')

dados_empresas['retorno'] = dados_empresas.groupby('ticker')['preco_fechamento_ajustado'].pct_change()

dados_empresas['retorno'] = dados_empresas.groupby('ticker')['retorno'].shift(-1)

dados_empresas = dados_empresas[dados_empresas['volume_negociado'] > 1000000]

dados_empresas['ranking_ebit_ev'] = dados_empresas.groupby('data')['ebit_ev'].rank(ascending=False)

dados_empresas['ranking_roic'] = dados_empresas.groupby('data')['roic'].rank(ascending=False)

dados_empresas['ranking_final'] = dados_empresas['ranking_ebit_ev'] + dados_empresas['ranking_roic']

dados_empresas['ranking_final'] = dados_empresas.groupby('data')['ranking_final'].rank(ascending=True)

dados_empresas = dados_empresas[dados_empresas['ranking_final'] <=10]

rentabilidade_por_carteiras = dados_empresas.groupby('data')['retorno'].mean()

rentabilidade_por_carteiras = rentabilidade_por_carteiras.to_frame()

rentabilidade_por_carteiras['Magic Formula'] = (rentabilidade_por_carteiras['retorno'] + 1).cumprod()-1

rentabilidade_por_carteiras = rentabilidade_por_carteiras.shift(1)

rentabilidade_por_carteiras = rentabilidade_por_carteiras.dropna()

ibov = pd.read_csv('ibov.csv')

retornos_ibov = ibov['fechamento'].pct_change().dropna()

retorno_acum_ibov = (1 + retornos_ibov).cumprod()-1

rentabilidade_por_carteiras['Ibovespa'] = retorno_acum_ibov.values

rentabilidade_por_carteiras =  rentabilidade_por_carteiras.drop('retorno', axis = 1)

print(rentabilidade_por_carteiras)

qs.extend_pandas()

rentabilidade_por_carteiras.index = pd.to_datetime(rentabilidade_por_carteiras.index)
# Gera e salva o gráfico da Magic Formula
rentabilidade_por_carteiras['Magic Formula'].plot_monthly_heatmap()
plt.savefig('magic_formula_heatmap.png')
plt.clf()  # Limpa o canvas para o próximo gráfico

# Gera e salva o gráfico do Ibovespa
rentabilidade_por_carteiras['Ibovespa'].plot_monthly_heatmap()
plt.savefig('ibovespa_heatmap.png')
plt.clf()

# Mantém o script aberto até você decidir fechar
input("Pressione Enter para encerrar...")
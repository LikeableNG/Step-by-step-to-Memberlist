import pandas as pd
from google.colab import files
import io

# Configuração para mostrar os números decimais claramente (sem o e-05)
pd.options.display.float_format = '{:.5f}'.format

# Upload do arquivo
print("Selecione o arquivo da sua tabela:")
uploaded = files.upload()
file_name = list(uploaded.keys())[0]

# Leitura dos dados
df = pd.read_csv(io.BytesIO(uploaded[file_name]))
  if file_name.endswith('.csv')

  else pd.read_excel(io.BytesIO(uploaded[file_name]))

# --- CONFIGURAÇÃO DA TABELA ---
# Coluna do código das estrelas
col_estrela = 'Gaia_ID'

# Coluna da data de observação
col_data = 'noite'

# Colunas dos dados coletados no Gaia
colunas_dados = [
    'MAG', 'EMAG', 'delta_theta', 'delta_theta_err',
    'P_CORR', 'EP_CORR', 'THETA_CORR', 'ETHETA_CORR',
    'Pint(%)', 'σPint(%)', 'θint(°)', 'σθint(°)'
]
# --------------------

# Agrupamento e Cálculo da Mediana
df_resumo = df.groupby([col_estrela, col_data])[colunas_dados].median().reset_index()

# Ajuste do Formato da Data para AAAAMMDD
# Convertemos para datetime primeiro e depois formatamos como string sem traços
df_resumo[col_data] = pd.to_datetime(df_resumo[col_data]).dt.strftime('%Y%m%d')

# Renomear as colunas (opcional: identifica que é mediana)
df_resumo = df_resumo.rename(columns={c: f'mediana_{c}' for c in colunas_dados})

# Exibir prévia e baixar
print("Processamento concluído!")
display(df_resumo.head())

nome_saida = 'dados_estrelas.csv'
df_resumo.to_csv(nome_saida, index=False)
files.download(nome_saida)

import pandas as pd
import os

#pasta base
pasta_downloads = '/home/likeableng/Downloads/'

#lista com os dados do gaia obtido com "pegar-dados-do-gaia.sql"
arquivo_dados_gaia = os.path.join(pasta_downloads, 'novo.csv')

#lista com dados originais
arquivo_dados_originais = os.path.join(pasta_downloads, 'NGC4755_c1_gaia_matched.csv')

#arquivo com o crossmatch das duas listas
arquivo_saida = os.path.join(pasta_downloads, 'NGC4755_final_completo.csv')


def processar_mantendo_tudo():
    try:
        print("Lendo a tabela de dados originais...")
       
        #ler os dados originais
        df_originais = pd.read_csv(arquivo_dados_originais, sep=None, engine='python')
      
      
        print("Lendo a tabela de dados do Gaia...")
        
        # ler a tabela do gaia
        df_gaia = pd.read_csv(arquivo_dados_gaia, sep=None, engine='python')
        
        # isso evita que o python tente cruzar "vazio com vazio"
        df_gaia = df_gaia.dropna(subset=['Gaia_ID'])
      
        # colocar os nome dos ids como string para melhor comparação
        df_originais['Gaia_ID'] = df_originais['Gaia_ID'].astype(str).str.strip()
        df_gaia['Gaia_ID'] = df_gaia['Gaia_ID'].astype(str).str.strip()


        print("Cruzando dados (mantendo todas as suas linhas originais)...")

        #'left' faz com que tudo que está na df_originais continue, apenas
        # colocando os dados que estavam no df_gaia quando o 'Gaia_ID' bater
        df_resultado = pd.merge(df_originais, df_gaia, on='Gaia_ID', how='left')


        # Salvar o resultado
        df_resultado.to_csv(arquivo_saida, index=False)
      
        print("-" * 40)
        print(f"CONCLUÍDO!")
        print(f"Arquivo salvo: {arquivo_saida}")
        print(f" Total de linhas: {len(df_resultado)}  ")
        print("-" * 40)

    except MemoryError:
        print("Erro de Memória: O arquivo de dados ainda é muito grande para o seu PC.")
        print("Dica: Tente converter o arquivo para um formato menor ou filtrar colunas inúteis antes.")
        
    except Exception as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
   processar_mantendo_tudo()


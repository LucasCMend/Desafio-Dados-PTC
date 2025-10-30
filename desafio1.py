import pandas as pd
import numpy as np

arquivo_csv = "Base_Membros_Desempenho.csv"

df = pd.read_csv(arquivo_csv)

mapa_senioridade = {
    "Júnior": "Júnior",
    "Jr": "Júnior",
    "JR": "Júnior",

    "Pleno": "Pleno",
    "P": "Pleno",
    "pleno": "Pleno",

    "Sênior": "Sênior",
    "senior": "Sênior",

}

df['Nivel_Senioridade'] = df['Nivel_Senioridade'].map(mapa_senioridade)

moda_senioridade = df['Nivel_Senioridade'].mode()[0]

df['Nivel_Senioridade'] = df['Nivel_Senioridade'].fillna(moda_senioridade)

colunas_avaliacao = ['Avaliacao_Tecnica', 'Avaliacao_Comportamental']

for coluna in colunas_avaliacao:

    df[coluna] = pd.to_numeric(df[coluna], errors='coerce')

    media_coluna = df[coluna].mean()
    df[coluna] = df[coluna].fillna(media_coluna)
    df[coluna] = df[coluna].round(1)


df['Engajamento_PIGs'] = df['Engajamento_PIGs'].replace(['N/A', 'NA', 'N/a'], np.nan)

df['Engajamento_PIGs'] = df['Engajamento_PIGs'].str.replace('%', '')

df['Engajamento_PIGs'] = pd.to_numeric(df['Engajamento_PIGs'], errors='coerce')

df['Engajamento_PIGs'] = df['Engajamento_PIGs'] / 100

media_engajamento = df['Engajamento_PIGs'].mean()
media_engajamento = (media_engajamento).round(1)


df['Engajamento_PIGs'] = df['Engajamento_PIGs'].fillna(media_engajamento)

df['Engajamento_PIGs'] = df['Engajamento_PIGs'].round(2)

df['Score_Desempenho'] = (df['Avaliacao_Tecnica'] * 0.5) + (df['Avaliacao_Comportamental'] * 0.5)
df['Score_Desempenho'] = df['Score_Desempenho'].round(2)

nota_destaque = (pd.to_numeric(df['Score_Desempenho'] >= 7.0)) & (pd.to_numeric(df['Engajamento_PIGs'] >= 0.8))

df['Status_Membro'] = np.where(nota_destaque, 'Em Destaque', 'Padrão')

df['Avaliacao_Tecnica'] = df['Avaliacao_Tecnica'].astype(str).str.replace(".", ",", regex=False)
df['Avaliacao_Comportamental'] = df['Avaliacao_Comportamental'].astype(str).str.replace(".", ",", regex=False)

arquivo_tratado = 'Base_Tratada_Desempenho.xlsx'

df.to_excel(arquivo_tratado, index=False, engine='openpyxl')
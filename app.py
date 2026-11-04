import pandas as pd
import json
import os

arquivo_escolas = 'data/Tabela_Escola_2025_V2.csv'
arquivo_matri = 'data/Tabela_Matricula_2025_V2.csv'

colunas_desejadas = [
    'no_entidade', 'co_entidade', 'no_uf', 'sg_uf', 'co_uf',
    'no_municipio', 'co_municipio', 'no_mesorregiao', 'co_mesorregiao',
    'no_microrregiao', 'co_microrregiao', 'nu_ano_censo', 'no_regiao',
    'co_regiao', 'qt_mat_bas', 'qt_mat_inf', 'qt_mat_fund',
    'qt_mat_med', 'qt_mat_prof', 'qt_mat_eja', 'qt_mat_esp'
]

chunk_size = 500
dados_pb = []

for chunk in pd.read_csv(arquivo_escolas, sep=';', encoding='latin1', chunksize=chunk_size, low_memory=False):
    chunk.columns = [c.lower() for c in chunk.columns]
    
    if 'sg_uf' in chunk.columns:
        filtrado = chunk[chunk['sg_uf'] == 'PB']
        if not filtrado.empty:
            dados_pb.append(filtrado)

if dados_pb:
    df_escolas_pb = pd.concat(dados_pb, ignore_index=True)
    
    df_matri = pd.read_csv(arquivo_matri, sep=';', encoding='latin1', low_memory=False)
    df_matri.columns = [c.lower() for c in df_matri.columns]
    
    # Fazendo o merge das tabelas usando o código da entidade (co_entidade) como chave
    df_final = pd.merge(df_escolas_pb, df_matri, on='co_entidade', how='inner')
    
    colunas_presentes = [c for c in colunas_desejadas if c in df_final.columns]
    df_final = df_final[colunas_presentes]
    
    os.makedirs('output', exist_ok=True)
    caminho_json = 'output/instituicoes_pb.json'
    
    df_final.to_json(caminho_json, orient='records', indent=4, force_ascii=False)
    print(f"Sucesso! Arquivo JSON gerado com {len(df_final)} registros em: {caminho_json}")
else:
    print("Nenhum registro encontrado para a Paraíba.")
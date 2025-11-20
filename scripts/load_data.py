import pandas as pd

def carregar_dados(caminho: str):
    return pd.read_csv(caminho)
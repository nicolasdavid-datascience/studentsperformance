import pandas as pd

def tratar_dados(df):
    """
    Função responsável por:
    - renomear colunas do inglês para português;
    - traduzir valores dentro das colunas;
    - criar nova coluna com média geral das notas;
    - criar classificação de desempenho (Baixo / Médio / Alto).

    Tudo foi feito baseado na estrutura REAL do CSV StudentsPerformance.
    """

    # ============================================================
    # 1. RENOMEAR COLUNAS PARA PORTUGUÊS
    # ------------------------------------------------------------
    # Aqui criamos um dicionário que mapeia cada nome original
    # da coluna (em inglês) para o nome novo (em português).
    # Isso ajuda muito na leitura dos dados.
    # ============================================================
    mapa_colunas = {
        "gender": "genero",
        "race/ethnicity": "grupo_etnico",
        "parental level of education": "escolaridade_pais",
        "lunch": "alimentacao",
        "test preparation course": "curso_preparacao",
        "math score": "nota_matematica",
        "reading score": "nota_leitura",
        "writing score": "nota_escrita"
    }

    # Renomeia somente as colunas que existem no DataFrame
    df = df.rename(columns={c: mapa_colunas[c] for c in df.columns if c in mapa_colunas})

    # ============================================================
    # 2. TRADUZIR VALORES DAS COLUNAS PARA PORTUGUÊS
    # ------------------------------------------------------------
    # Aqui, além de renomear as colunas, traduzimos os valores
    # dentro delas. Ex: "female" → "mulher".
    # Sempre verificamos antes se a coluna existe para evitar erros.
    # ============================================================

    # Traduz gênero
    if "genero" in df.columns:
        df["genero"] = df["genero"].replace({
            "female": "mulher",
            "male": "homem"
        })

    # Traduz escolaridade dos pais
    if "escolaridade_pais" in df.columns:
        df["escolaridade_pais"] = df["escolaridade_pais"].replace({
            "bachelor's degree": "bacharelado",
            "master's degree": "mestrado",
            "associate's degree": "tecnólogo",
            "some college": "iniciou faculdade",
            "some high school": "iniciou ensino médio",
            "high school": "ensino médio"
        })

    # Traduz tipo de alimentação
    if "alimentacao" in df.columns:
        df["alimentacao"] = df["alimentacao"].replace({
            "standard": "padrão",
            "free/reduced": "gratuito/reduzido",
        })

    # Traduz curso de preparação
    if "curso_preparacao" in df.columns:
        df["curso_preparacao"] = df["curso_preparacao"].replace({
            "completed": "concluído",
            "none": "nenhum",
        })

    # ============================================================
    # 3. CRIAR COLUNA "media_geral"
    # ------------------------------------------------------------
    # Se as 3 notas existirem, calculamos a média de cada aluno.
    # mean(axis=1) → calcula média por linha.
    # ============================================================
    if {"nota_matematica", "nota_leitura", "nota_escrita"}.issubset(df.columns):
        df["media_geral"] = df[["nota_matematica", "nota_leitura", "nota_escrita"]].mean(axis=1)

    # ============================================================
    # 4. CLASSIFICAR DESEMPENHO
    # ------------------------------------------------------------
    # Com a média em mãos, classificamos o aluno em:
    # - Baixo  (< 60)
    # - Médio  (60 a 79)
    # - Alto   (80+)
    # Isso gera uma nova coluna chamada "desempenho".
    # ============================================================
    if "media_geral" in df.columns:

        def classificar(m):
            if m < 60:
                return "Baixo"
            elif m < 80:
                return "Médio"
            else:
                return "Alto"

        df["desempenho"] = df["media_geral"].apply(classificar)

    # Retorna o DataFrame tratado
    return df
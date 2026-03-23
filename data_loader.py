"""
data_loader.py - Módulo para carregar e pré-processar dados
Carrega CSV e prepara os dados para visualização
"""

import pandas as pd
import os
from datetime import datetime


def carregar_dados(caminho_arquivo: str = None) -> pd.DataFrame:
    """
    Carrega os dados do arquivo CSV.

    Args:
        caminho_arquivo: Caminho do arquivo CSV (padrão: data/sample_data.csv)

    Returns:
        DataFrame com os dados carregados e processados
    """
    if not caminho_arquivo:
        # Caminho padrão relativo ao diretório do script
        diretorio = os.path.dirname(os.path.abspath(__file__))
        caminho_arquivo = os.path.join(diretorio, "data", "sample_data.csv")

    try:
        df = pd.read_csv(caminho_arquivo)
        return processar_dados(df)
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
    except Exception as e:
        raise Exception(f"Erro ao carregar dados: {e}")


def processar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Processa e limpa os dados do DataFrame.

    Args:
        df: DataFrame com dados brutos

    Returns:
        DataFrame processado
    """
    # Converte a coluna de data para datetime
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])

        # Extrai componentes de data úteis
        df["year"] = df["date"].dt.year
        df["month"] = df["date"].dt.month
        df["month_name"] = df["date"].dt.strftime("%b/%Y")
        df["month_order"] = df["date"].dt.to_period("M").astype(str)
        df["day_of_week"] = df["date"].dt.day_name()
        df["quarter"] = df["date"].dt.quarter

    # Garante tipos corretos
    if "sales" in df.columns:
        df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

    if "quantity" in df.columns:
        df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    # Calcula receita por unidade
    if "sales" in df.columns and "quantity" in df.columns:
        df["unit_price"] = (df["sales"] / df["quantity"]).round(2)

    # Remove linhas com valores nulos essenciais
    df = df.dropna(subset=["sales", "quantity"])

    return df


def obter_metricas_gerais(df: pd.DataFrame) -> dict:
    """
    Calcula as métricas gerais dos dados.

    Args:
        df: DataFrame processado

    Returns:
        Dicionário com as métricas principais
    """
    return {
        "total_vendas": df["sales"].sum(),
        "total_pedidos": len(df),
        "total_produtos_unicos": df["product"].nunique() if "product" in df.columns else 0,
        "ticket_medio": df["sales"].mean(),
        "total_itens": df["quantity"].sum(),
        "categorias": df["category"].nunique() if "category" in df.columns else 0,
        "regioes": df["region"].nunique() if "region" in df.columns else 0,
    }


def filtrar_dados(
    df: pd.DataFrame,
    categorias: list = None,
    regioes: list = None,
    data_inicio=None,
    data_fim=None
) -> pd.DataFrame:
    """
    Aplica filtros ao DataFrame.

    Args:
        df: DataFrame original
        categorias: Lista de categorias a incluir
        regioes: Lista de regiões a incluir
        data_inicio: Data de início do filtro
        data_fim: Data de fim do filtro

    Returns:
        DataFrame filtrado
    """
    df_filtrado = df.copy()

    if categorias and "category" in df.columns:
        df_filtrado = df_filtrado[df_filtrado["category"].isin(categorias)]

    if regioes and "region" in df.columns:
        df_filtrado = df_filtrado[df_filtrado["region"].isin(regioes)]

    if data_inicio and "date" in df.columns:
        df_filtrado = df_filtrado[df_filtrado["date"] >= pd.Timestamp(data_inicio)]

    if data_fim and "date" in df.columns:
        df_filtrado = df_filtrado[df_filtrado["date"] <= pd.Timestamp(data_fim)]

    return df_filtrado


def agregar_por_periodo(df: pd.DataFrame, coluna: str = "sales") -> pd.DataFrame:
    """
    Agrega dados por mês.

    Args:
        df: DataFrame com dados
        coluna: Coluna a agregar

    Returns:
        DataFrame agregado por mês
    """
    if "date" not in df.columns:
        return df

    mensal = (
        df.groupby("month_order")
        .agg(
            total=(coluna, "sum"),
            quantidade=("quantity", "sum"),
            pedidos=("sales", "count")
        )
        .reset_index()
        .sort_values("month_order")
    )

    return mensal


def top_produtos(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Retorna os N produtos mais vendidos por receita.

    Args:
        df: DataFrame com dados
        n: Número de produtos a retornar

    Returns:
        DataFrame com os top N produtos
    """
    if "product" not in df.columns:
        return df

    return (
        df.groupby("product")
        .agg(
            total_vendas=("sales", "sum"),
            total_itens=("quantity", "sum"),
            num_pedidos=("sales", "count")
        )
        .reset_index()
        .sort_values("total_vendas", ascending=False)
        .head(n)
    )


def vendas_por_categoria(df: pd.DataFrame) -> pd.DataFrame:
    """Agrega vendas por categoria."""
    if "category" not in df.columns:
        return df

    return (
        df.groupby("category")
        .agg(
            total_vendas=("sales", "sum"),
            total_itens=("quantity", "sum"),
            num_pedidos=("sales", "count")
        )
        .reset_index()
        .sort_values("total_vendas", ascending=False)
    )


def vendas_por_regiao(df: pd.DataFrame) -> pd.DataFrame:
    """Agrega vendas por região."""
    if "region" not in df.columns:
        return df

    return (
        df.groupby("region")
        .agg(
            total_vendas=("sales", "sum"),
            total_itens=("quantity", "sum"),
            num_pedidos=("sales", "count")
        )
        .reset_index()
        .sort_values("total_vendas", ascending=False)
    )

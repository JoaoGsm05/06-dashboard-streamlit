"""
charts.py - Módulo para criação de gráficos com Plotly
Gera visualizações interativas para o dashboard
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# Paleta de cores consistente
CORES_CATEGORIAS = px.colors.qualitative.Set3
CORES_REGIOES = px.colors.qualitative.Pastel
COR_PRIMARIA = "#1f77b4"
COR_SECUNDARIA = "#ff7f0e"


def grafico_vendas_por_mes(df_mensal: pd.DataFrame) -> go.Figure:
    """
    Cria gráfico de linha com evolução mensal das vendas.

    Args:
        df_mensal: DataFrame com dados agregados por mês

    Returns:
        Figura Plotly com o gráfico de linha
    """
    fig = px.line(
        df_mensal,
        x="month_order",
        y="total",
        markers=True,
        title="📈 Evolução Mensal das Vendas",
        labels={
            "month_order": "Mês",
            "total": "Total de Vendas (R$)"
        },
        color_discrete_sequence=[COR_PRIMARIA]
    )

    # Personaliza a linha
    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8, symbol="circle"),
        fill="tozeroy",
        fillcolor="rgba(31, 119, 180, 0.1)"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis=dict(showgrid=True, gridcolor="#f0f0f0"),
        yaxis=dict(showgrid=True, gridcolor="#f0f0f0", tickformat="R$,.0f"),
        hovermode="x unified",
        font=dict(size=12),
        margin=dict(t=60, b=40)
    )

    return fig


def grafico_barras_categoria(df_cat: pd.DataFrame) -> go.Figure:
    """
    Cria gráfico de barras horizontais por categoria.

    Args:
        df_cat: DataFrame com vendas por categoria

    Returns:
        Figura Plotly com o gráfico de barras
    """
    # Ordena por total de vendas
    df_cat = df_cat.sort_values("total_vendas", ascending=True)

    fig = px.bar(
        df_cat,
        x="total_vendas",
        y="category",
        orientation="h",
        title="📊 Vendas por Categoria",
        labels={
            "total_vendas": "Total de Vendas (R$)",
            "category": "Categoria"
        },
        color="total_vendas",
        color_continuous_scale="Blues",
        text="total_vendas"
    )

    fig.update_traces(
        texttemplate="R$ %{text:,.0f}",
        textposition="outside"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        showlegend=False,
        coloraxis_showscale=False,
        xaxis=dict(tickformat="R$,.0f"),
        font=dict(size=12),
        margin=dict(t=60, b=40, l=10, r=80)
    )

    return fig


def grafico_pizza_regiao(df_reg: pd.DataFrame) -> go.Figure:
    """
    Cria gráfico de pizza com distribuição de vendas por região.

    Args:
        df_reg: DataFrame com vendas por região

    Returns:
        Figura Plotly com o gráfico de pizza
    """
    fig = px.pie(
        df_reg,
        values="total_vendas",
        names="region",
        title="🗺️ Distribuição por Região",
        color_discrete_sequence=CORES_REGIOES,
        hole=0.4  # Cria efeito de donut
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>R$ %{value:,.2f}<br>%{percent}<extra></extra>"
    )

    fig.update_layout(
        paper_bgcolor="white",
        font=dict(size=12),
        legend=dict(orientation="v", x=1.0, y=0.5),
        margin=dict(t=60, b=40)
    )

    return fig


def grafico_scatter_preco_quantidade(df: pd.DataFrame) -> go.Figure:
    """
    Cria gráfico de dispersão mostrando relação entre preço unitário e quantidade.

    Args:
        df: DataFrame com dados de produtos

    Returns:
        Figura Plotly com o gráfico de dispersão
    """
    # Agrega por produto para evitar sobreposição
    df_produto = df.groupby(["product", "category"]).agg(
        unit_price=("unit_price", "mean"),
        total_quantity=("quantity", "sum"),
        total_sales=("sales", "sum")
    ).reset_index()

    fig = px.scatter(
        df_produto,
        x="unit_price",
        y="total_quantity",
        color="category",
        size="total_sales",
        hover_name="product",
        title="🔍 Preço vs Quantidade Vendida",
        labels={
            "unit_price": "Preço Unitário Médio (R$)",
            "total_quantity": "Quantidade Total Vendida",
            "category": "Categoria",
            "total_sales": "Total Vendido"
        },
        color_discrete_sequence=CORES_CATEGORIAS
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis=dict(showgrid=True, gridcolor="#f0f0f0", tickformat="R$,.0f"),
        yaxis=dict(showgrid=True, gridcolor="#f0f0f0"),
        font=dict(size=12),
        margin=dict(t=60, b=40)
    )

    return fig


def grafico_top_produtos(df_top: pd.DataFrame) -> go.Figure:
    """
    Cria gráfico de barras dos top produtos mais vendidos.

    Args:
        df_top: DataFrame com os top produtos

    Returns:
        Figura Plotly com o gráfico
    """
    fig = px.bar(
        df_top,
        x="product",
        y="total_vendas",
        title="🏆 Top Produtos por Receita",
        labels={
            "product": "Produto",
            "total_vendas": "Total de Vendas (R$)"
        },
        color="total_vendas",
        color_continuous_scale="Oranges",
        text="total_vendas"
    )

    fig.update_traces(
        texttemplate="R$ %{text:,.0f}",
        textposition="outside"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        coloraxis_showscale=False,
        xaxis=dict(tickangle=-35),
        yaxis=dict(tickformat="R$,.0f"),
        font=dict(size=11),
        margin=dict(t=60, b=100)
    )

    return fig


def grafico_heatmap_vendas(df: pd.DataFrame) -> go.Figure:
    """
    Cria mapa de calor de vendas por categoria e região.

    Args:
        df: DataFrame com dados de vendas

    Returns:
        Figura Plotly com o heatmap
    """
    # Cria tabela pivô: categorias x regiões
    pivot = df.pivot_table(
        values="sales",
        index="category",
        columns="region",
        aggfunc="sum",
        fill_value=0
    )

    fig = go.Figure(data=go.Heatmap(
        z=pivot.values,
        x=pivot.columns.tolist(),
        y=pivot.index.tolist(),
        colorscale="YlOrRd",
        text=[[f"R$ {val:,.0f}" for val in row] for row in pivot.values],
        texttemplate="%{text}",
        textfont={"size": 10},
        hoverongaps=False
    ))

    fig.update_layout(
        title="🔥 Mapa de Calor: Vendas por Categoria e Região",
        xaxis_title="Região",
        yaxis_title="Categoria",
        paper_bgcolor="white",
        font=dict(size=12),
        margin=dict(t=60, b=60)
    )

    return fig


def grafico_quantidade_por_mes(df_mensal: pd.DataFrame) -> go.Figure:
    """
    Gráfico de barras com quantidade de itens vendidos por mês.

    Args:
        df_mensal: DataFrame mensal

    Returns:
        Figura Plotly
    """
    fig = px.bar(
        df_mensal,
        x="month_order",
        y="quantidade",
        title="📦 Quantidade de Itens Vendidos por Mês",
        labels={
            "month_order": "Mês",
            "quantidade": "Quantidade de Itens"
        },
        color="quantidade",
        color_continuous_scale="Greens",
        text="quantidade"
    )

    fig.update_traces(
        texttemplate="%{text}",
        textposition="outside"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        coloraxis_showscale=False,
        font=dict(size=12),
        margin=dict(t=60, b=40)
    )

    return fig

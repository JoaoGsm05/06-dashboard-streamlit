"""
app.py - Dashboard de Vendas com Streamlit
Ponto de entrada da aplicação de visualização de dados

Para executar:
    streamlit run app.py
    Acesse: http://localhost:8501
"""

import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import (
    carregar_dados,
    obter_metricas_gerais,
    filtrar_dados,
    agregar_por_periodo,
    top_produtos,
    vendas_por_categoria,
    vendas_por_regiao
)
from charts import (
    grafico_vendas_por_mes,
    grafico_barras_categoria,
    grafico_pizza_regiao,
    grafico_scatter_preco_quantidade,
    grafico_top_produtos,
    grafico_heatmap_vendas,
    grafico_quantidade_por_mes
)

# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para melhorar a aparência
st.markdown("""
<style>
    /* Estilo dos cards de métricas */
    [data-testid="metric-container"] {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }

    /* Título principal */
    h1 {
        color: #1a1a2e;
    }

    /* Subtítulos das seções */
    h2 {
        color: #16213e;
        border-bottom: 2px solid #0f3460;
        padding-bottom: 8px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #1a1a2e;
    }
    [data-testid="stSidebar"] * {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# CARREGAMENTO DE DADOS
# ============================================================

@st.cache_data
def carregar_dados_cached():
    """Carrega dados com cache para melhor performance."""
    return carregar_dados()


# ============================================================
# SIDEBAR - FILTROS
# ============================================================

with st.sidebar:
    st.title("📊 Dashboard de Vendas")
    st.markdown("---")

    st.header("🔧 Filtros")

    # Carrega os dados para preencher os filtros
    try:
        df_completo = carregar_dados_cached()
    except Exception as e:
        st.error(f"Erro ao carregar dados: {e}")
        st.stop()

    # Filtro de categorias
    todas_categorias = sorted(df_completo["category"].unique().tolist())
    categorias_selecionadas = st.multiselect(
        "📦 Categorias",
        options=todas_categorias,
        default=todas_categorias,
        help="Selecione as categorias para filtrar"
    )

    st.markdown("---")

    # Filtro de regiões
    todas_regioes = sorted(df_completo["region"].unique().tolist())
    regioes_selecionadas = st.multiselect(
        "🗺️ Regiões",
        options=todas_regioes,
        default=todas_regioes,
        help="Selecione as regiões para filtrar"
    )

    st.markdown("---")

    # Filtro de período
    data_min = df_completo["date"].min().date()
    data_max = df_completo["date"].max().date()

    data_inicio = st.date_input(
        "📅 Data Início",
        value=data_min,
        min_value=data_min,
        max_value=data_max
    )

    data_fim = st.date_input(
        "📅 Data Fim",
        value=data_max,
        min_value=data_min,
        max_value=data_max
    )

    st.markdown("---")

    # Número de top produtos
    n_top_produtos = st.slider(
        "🏆 Top N Produtos",
        min_value=3,
        max_value=15,
        value=8,
        help="Quantos top produtos exibir"
    )

    st.markdown("---")

    # Upload de arquivo customizado
    st.header("📁 Seus Dados")
    arquivo_upload = st.file_uploader(
        "Carregar CSV personalizado",
        type=["csv"],
        help="Formato: date, product, category, sales, quantity, region"
    )

    if arquivo_upload:
        try:
            from data_loader import processar_dados
            df_completo = processar_dados(pd.read_csv(arquivo_upload))
            st.success("✓ Arquivo carregado!")
        except Exception as e:
            st.error(f"Erro: {e}")

    st.markdown("---")
    st.caption("💡 Dashboard criado com Streamlit + Plotly")


# ============================================================
# APLICAR FILTROS
# ============================================================

df = filtrar_dados(
    df_completo,
    categorias=categorias_selecionadas if categorias_selecionadas else None,
    regioes=regioes_selecionadas if regioes_selecionadas else None,
    data_inicio=data_inicio,
    data_fim=data_fim
)

# Aviso se não há dados após filtros
if df.empty:
    st.warning("⚠️ Nenhum dado encontrado com os filtros selecionados. Ajuste os filtros.")
    st.stop()


# ============================================================
# CONTEÚDO PRINCIPAL
# ============================================================

# Título principal
st.title("📊 Dashboard de Vendas")
st.caption(f"Período: {data_inicio.strftime('%d/%m/%Y')} até {data_fim.strftime('%d/%m/%Y')} | "
           f"{len(df)} registros filtrados")
st.markdown("---")


# ============================================================
# SEÇÃO 1: MÉTRICAS PRINCIPAIS
# ============================================================

st.header("📈 Métricas Principais")

metricas = obter_metricas_gerais(df)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="💰 Total de Vendas",
        value=f"R$ {metricas['total_vendas']:,.0f}",
        help="Soma total de todas as vendas no período"
    )

with col2:
    st.metric(
        label="📋 Total de Pedidos",
        value=f"{metricas['total_pedidos']:,}",
        help="Número total de transações"
    )

with col3:
    st.metric(
        label="🎯 Ticket Médio",
        value=f"R$ {metricas['ticket_medio']:,.0f}",
        help="Valor médio por pedido"
    )

with col4:
    st.metric(
        label="📦 Itens Vendidos",
        value=f"{int(metricas['total_itens']):,}",
        help="Quantidade total de itens vendidos"
    )

with col5:
    st.metric(
        label="🏷️ Produtos Únicos",
        value=f"{metricas['total_produtos_unicos']}",
        help="Número de produtos diferentes vendidos"
    )

st.markdown("---")


# ============================================================
# SEÇÃO 2: GRÁFICOS DE SÉRIE TEMPORAL
# ============================================================

st.header("📅 Evolução Temporal")

df_mensal = agregar_por_periodo(df)

col1, col2 = st.columns(2)

with col1:
    fig_linha = grafico_vendas_por_mes(df_mensal)
    st.plotly_chart(fig_linha, use_container_width=True)

with col2:
    fig_qtd_mes = grafico_quantidade_por_mes(df_mensal)
    st.plotly_chart(fig_qtd_mes, use_container_width=True)

st.markdown("---")


# ============================================================
# SEÇÃO 3: ANÁLISE POR CATEGORIA E REGIÃO
# ============================================================

st.header("📊 Por Categoria e Região")

df_cat = vendas_por_categoria(df)
df_reg = vendas_por_regiao(df)

col1, col2 = st.columns([3, 2])

with col1:
    fig_barras = grafico_barras_categoria(df_cat)
    st.plotly_chart(fig_barras, use_container_width=True)

with col2:
    fig_pizza = grafico_pizza_regiao(df_reg)
    st.plotly_chart(fig_pizza, use_container_width=True)

st.markdown("---")


# ============================================================
# SEÇÃO 4: TOP PRODUTOS E DISPERSÃO
# ============================================================

st.header("🏆 Produtos em Destaque")

df_top = top_produtos(df, n=n_top_produtos)

col1, col2 = st.columns(2)

with col1:
    fig_top = grafico_top_produtos(df_top)
    st.plotly_chart(fig_top, use_container_width=True)

with col2:
    if "unit_price" in df.columns:
        fig_scatter = grafico_scatter_preco_quantidade(df)
        st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown("---")


# ============================================================
# SEÇÃO 5: MAPA DE CALOR
# ============================================================

st.header("🔥 Mapa de Calor")

if len(df["category"].unique()) > 1 and len(df["region"].unique()) > 1:
    fig_heat = grafico_heatmap_vendas(df)
    st.plotly_chart(fig_heat, use_container_width=True)
else:
    st.info("Selecione mais categorias e regiões para ver o mapa de calor.")

st.markdown("---")


# ============================================================
# SEÇÃO 6: ESTATÍSTICAS DESCRITIVAS
# ============================================================

st.header("📋 Estatísticas Descritivas")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Resumo Financeiro")
    resumo_financeiro = pd.DataFrame({
        "Métrica": ["Total de Vendas", "Média por Pedido", "Mediana por Pedido",
                    "Maior Venda", "Menor Venda", "Desvio Padrão"],
        "Valor (R$)": [
            f"R$ {df['sales'].sum():,.2f}",
            f"R$ {df['sales'].mean():,.2f}",
            f"R$ {df['sales'].median():,.2f}",
            f"R$ {df['sales'].max():,.2f}",
            f"R$ {df['sales'].min():,.2f}",
            f"R$ {df['sales'].std():,.2f}"
        ]
    })
    st.dataframe(resumo_financeiro, use_container_width=True, hide_index=True)

with col2:
    st.subheader("Vendas por Categoria")
    df_cat_exibir = df_cat.copy()
    df_cat_exibir["total_vendas"] = df_cat_exibir["total_vendas"].apply(
        lambda x: f"R$ {x:,.2f}"
    )
    df_cat_exibir = df_cat_exibir.rename(columns={
        "category": "Categoria",
        "total_vendas": "Total",
        "total_itens": "Itens",
        "num_pedidos": "Pedidos"
    })
    st.dataframe(df_cat_exibir, use_container_width=True, hide_index=True)

st.markdown("---")


# ============================================================
# SEÇÃO 7: DADOS BRUTOS (EXPANSÍVEL)
# ============================================================

with st.expander("🗂️ Ver Dados Brutos"):
    st.caption(f"Exibindo {len(df)} linhas × {len(df.columns)} colunas")

    # Formata o DataFrame para exibição
    df_exibir = df.copy()
    df_exibir["date"] = df_exibir["date"].dt.strftime("%d/%m/%Y")
    df_exibir["sales"] = df_exibir["sales"].apply(lambda x: f"R$ {x:,.2f}")

    colunas_exibir = ["date", "product", "category", "sales", "quantity", "region"]
    colunas_presentes = [c for c in colunas_exibir if c in df_exibir.columns]

    st.dataframe(
        df_exibir[colunas_presentes].rename(columns={
            "date": "Data",
            "product": "Produto",
            "category": "Categoria",
            "sales": "Vendas",
            "quantity": "Quantidade",
            "region": "Região"
        }),
        use_container_width=True,
        hide_index=True
    )

    # Botão para download
    csv = df[colunas_presentes].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Baixar dados filtrados (CSV)",
        data=csv,
        file_name="dados_filtrados.csv",
        mime="text/csv"
    )

# Rodapé
st.markdown("---")
st.caption(
    "📊 Dashboard de Vendas | Criado com Streamlit + Plotly + Pandas | "
    "Dados: sample_data.csv"
)

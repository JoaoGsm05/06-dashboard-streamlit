# 📊 Dashboard de Vendas com Streamlit

Dashboard interativo para análise de dados de vendas, com visualizações dinâmicas usando Plotly e interface web gerada com Streamlit.

## 📋 Funcionalidades

- 📈 **Métricas principais**: total de vendas, pedidos, ticket médio, itens vendidos
- 📅 **Evolução temporal**: gráfico de linha com vendas mensais
- 📊 **Por categoria**: gráfico de barras horizontais comparativo
- 🗺️ **Por região**: gráfico de pizza/donut com distribuição geográfica
- 🏆 **Top produtos**: ranking dos produtos mais rentáveis
- 🔍 **Dispersão**: relação entre preço e quantidade vendida
- 🔥 **Mapa de calor**: vendas por categoria × região
- 📋 **Estatísticas descritivas**: média, mediana, desvio padrão
- 🗂️ **Dados brutos**: tabela filtrável com download CSV
- 🔧 **Filtros sidebar**: por categoria, região e período de datas
- 📁 **Upload de CSV**: carregue seus próprios dados

## 🛠️ Tecnologias

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| Python | 3.8+ | Linguagem principal |
| Streamlit | 1.31.0 | Framework de dashboard web |
| Pandas | 2.2.0 | Manipulação de dados |
| Plotly | 5.18.0 | Gráficos interativos |

## 📦 Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/06-dashboard-streamlit.git
cd 06-dashboard-streamlit
```

### 2. Crie um ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

## 🚀 Como Usar

### Iniciar o dashboard
```bash
streamlit run app.py
```

Acesse no navegador: **http://localhost:8501**

### Usar seus próprios dados
Use o upload na sidebar ou forneça um CSV com o formato:
```
date,product,category,sales,quantity,region
2024-01-05,Produto A,Categoria X,1500.00,3,Sudeste
```

## 📁 Estrutura do Projeto

```
06-dashboard-streamlit/
├── app.py                   # Aplicação Streamlit principal
├── data_loader.py           # Carregamento e processamento de dados
├── charts.py                # Criação de gráficos Plotly
├── data/
│   └── sample_data.csv      # Dataset de exemplo (vendas de TI)
├── requirements.txt         # Dependências Python
├── .gitignore               # Arquivos ignorados pelo Git
└── README.md                # Este arquivo
```

## 📊 Dataset de Exemplo

O arquivo `data/sample_data.csv` contém dados fictícios de vendas de produtos de tecnologia com 90 linhas e as colunas:

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| date | Data | Data da venda |
| product | Texto | Nome do produto |
| category | Texto | Categoria (Eletrônicos, Periféricos, etc.) |
| sales | Decimal | Valor total da venda (R$) |
| quantity | Inteiro | Quantidade de itens vendidos |
| region | Texto | Região do Brasil |

**Categorias disponíveis**: Eletrônicos, Periféricos, Monitores, Armazenamento, Impressoras, Cabos, Redes, Componentes

**Regiões**: Sudeste, Sul, Norte, Nordeste, Centro-Oeste

**Período**: Janeiro a Junho de 2024

## 📸 Screenshots

```
📊 Dashboard de Vendas

Período: 01/01/2024 até 30/06/2024 | 90 registros

📈 Métricas Principais
┌──────────────┬──────────────┬──────────────┬──────────────┬──────────────┐
│ 💰 Total     │ 📋 Pedidos   │ 🎯 Ticket M. │ 📦 Itens     │ 🏷️ Produtos  │
│ R$ 142.845   │ 90           │ R$ 1.587     │ 450          │ 52           │
└──────────────┴──────────────┴──────────────┴──────────────┴──────────────┘

📅 Evolução Temporal
[Gráfico de linha: vendas por mês] [Gráfico de barras: quantidade por mês]

📊 Por Categoria e Região
[Barras horizontais: categorias] [Pizza: regiões]
```

## 🔧 Customização

Para adicionar novos gráficos:
1. Crie a função em `charts.py` retornando um `go.Figure`
2. Importe e chame em `app.py`

Para adicionar novos filtros:
1. Adicione o widget na sidebar em `app.py`
2. Atualize a função `filtrar_dados` em `data_loader.py`

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT.

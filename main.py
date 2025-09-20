import pandas as pd
import streamlit as st
import plotly.express as px

# configuração
st.set_page_config(
    page_title="Dashboard da Zara",
    layout="wide"
)

st.title("Dashboard de Ánalise de roupas")
st.markdown("**Explore** os dados de produtos da Zara")
@st.cache_data
def load_data():
    df = pd.read_csv("zara.csv", delimiter=';')
    return df

df = load_data()
print(df.columns)

section = st.sidebar.multiselect(
    "Selecione a Seção:",
    options=df['section'].unique(),
    default=df['section'].unique()
)

df_filtered = df[df['section'].isin(section)]

st.subheader("Priciapais métricas:")
col1, col2, col3 = st.columns(3)
col1.metric("Total dos produtos",len(df_filtered))
col2.metric("Total de Produtos:", len(df_filtered))

price_distribution = px.histogram(
    df_filtered,
    x = "price",
    nbins = 50,
    title = "Distribuição de preços",
    template = "plotly_white"
)

promotion = st.sidebar.multiselect(
    "Selecione se quer itens promocionais: ",
    options=df['Promotion'].unique(),
    default=df['Promotion'].unique()

)

df_filtered = df[
    df["section"].isin(section) & 
    df["Promotion"].isin(promotion)
    ]

st.plotly_chart(price_distribution)
st.dataframe(df_filtered)

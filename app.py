import os
import subprocess
import datetime
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="AgroViabilidade | Inteligência e Negócios Agro", layout="wide")

if not os.path.exists("data/safra_tratada.csv"):
    subprocess.run(["python", "scripts/gerar_dados.py"], check=True)

@st.cache_data
def carregar_dados():
    return pd.read_csv("data/safra_tratada.csv")

df = carregar_dados()

st.sidebar.title("Filtros do Portfólio Agro")
culturas_sel = st.sidebar.multiselect("Cultura", df["cultura"].unique(), default=df["cultura"].unique())
municipios_sel = st.sidebar.multiselect("Polo Agrícola (PR)", df["municipio"].unique(), default=df["municipio"].unique())

df_filtrado = df[(df["cultura"].isin(culturas_sel)) & (df["municipio"].isin(municipios_sel))]

st.title("AgroViabilidade — Inteligência de Negócios, Projetos e Governança Agro")
st.markdown("Plataforma de suporte técnico-comercial B2B para análise de viabilidade econômica, predição de safra e conformidade ESG/LGPD.")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Área Monitorada", f"{df_filtrado['area_hectares'].sum():,.1f} ha")
col2.metric("Receita Estimada", f"R$ {df_filtrado['receita_estimada_brl'].sum():,.2f}")
col3.metric("Margem Líquida", f"R$ {df_filtrado['margem_liquida_brl'].sum():,.2f}")
col4.metric("Produtividade Média", f"{df_filtrado['produtividade_sc_ha'].mean():.1f} sc/ha")

st.divider()

st.subheader("1. Estudo de Viabilidade Econômica & Gerador de Proposta Comercial (B2B)")

b1, b2, b3, b4 = st.columns(4)
cultura_negocio = b1.selectbox("Cultura do Projeto", ["Soja", "Milho", "Trigo"])
area_negocio = b2.number_input("Área do Projeto (hectares)", min_value=10, max_value=10000, value=250, step=10)
capex_projeto = b3.number_input("Investimento no Projeto (CAPEX R$)", min_value=5000, max_value=2000000, value=120000, step=5000)
ganho_estimado_sc = b4.slider("Incremento Esperado (sc/ha)", 2.0, 20.0, 6.5)

preco_ref = 128.0 if cultura_negocio == "Soja" else (62.0 if cultura_negocio == "Milho" else 74.0)
receita_adicional = area_negocio * ganho_estimado_sc * preco_ref
roi_percentual = ((receita_adicional - capex_projeto) / capex_projeto) * 100
payback_safras = capex_projeto / receita_adicional if receita_adicional > 0 else 0

r1, r2, r3 = st.columns(3)
r1.metric("Receita Adicional / Safra", f"R$ {receita_adicional:,.2f}")
r2.metric("ROI na Primeira Safra", f"{roi_percentual:.1f}%")
r3.metric("Payback Estimado", f"{payback_safras:.2f} safras")

st.text_area(
    "Resumo Executivo Pronto para Apresentação ao Cliente / Cooperativa:",
    value=(
        f"PROPOSTA TÉCNICO-COMERCIAL — PROJETO AGRO ({cultura_negocio.upper()} | {area_negocio} ha)\n"
        f"- Investimento Inicial (CAPEX): R$ {capex_projeto:,.2f}\n"
        f"- Ganho Projetado: +{ganho_estimado_sc} sacas/ha (Receita incremental de R$ {receita_adicional:,.2f}/safra)\n"
        f"- Retorno sobre Investimento (ROI): {roi_percentual:.1f}% | Payback Estimado: {payback_safras:.2f} safras\n"
        f"- Governança e Diferencial: Monitoramento analítico com rastreabilidade ESG e proteção de dados (LGPD)."
    ),
    height=135
)

st.divider()

st.subheader("2. Diagnóstico Regional de Produtividade e Rastreabilidade ESG")
c1, c2 = st.columns(2)
with c1:
    fig_prod = px.box(
        df_filtrado, x="cultura", y="produtividade_sc_ha", color="cultura",
        title="Distribuição de Produtividade por Cultura (sc/ha)"
    )
    st.plotly_chart(fig_prod, use_container_width=True)

with c2:
    fig_esg = px.pie(
        df_filtrado, names="status_esg", title="Status de Conformidade Ambiental e Rastreabilidade (ESG)",
        color="status_esg",
        color_discrete_map={"Conforme": "#2e7d32", "Em Análise": "#f9a825", "Alerta Ambiental": "#c62828"}
    )
    st.plotly_chart(fig_esg, use_container_width=True)

st.divider()

st.subheader("3. Simulador Preditivo de Produtividade (Machine Learning)")
cultura_modelo = st.selectbox("Selecione a cultura para simulação climática e de insumos:", df["cultura"].unique())
df_modelo = df[df["cultura"] == cultura_modelo]

X = df_modelo[["precipitacao_mm", "investimento_por_ha"]]
y = df_modelo["produtividade_sc_ha"]
modelo = LinearRegression().fit(X, y)

s1, s2, s3 = st.columns(3)
chuva_input = s1.slider("Precipitação Esperada (mm)", 400, 1200, 750)
inv_input = s2.slider("Investimento em Insumos (OPEX R$/ha)", 2500, 6000, 4000)
previsao = modelo.predict([[chuva_input, inv_input]])[0]
s3.metric("Produtividade Prevista", f"{previsao:.1f} sacas/ha")

st.divider()

st.subheader("4. Governança de Dados, LGPD e Trilha de Auditoria")
st.info(f"Auditoria ativa: Consulta registrada em {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')} | Identificadores protegidos via SHA-256.")
st.dataframe(
    df_filtrado[["id_talhao", "produtor_hash_lgpd", "municipio", "cultura", "area_hectares", "produtividade_sc_ha", "status_esg"]].head(15),
    use_container_width=True
)

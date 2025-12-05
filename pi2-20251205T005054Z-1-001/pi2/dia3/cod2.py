import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# 🔌 Carregar CSV
# ============================================================
df = pd.read_csv("C:/Users/notef/Documents/pi2/dia3/db.csv")

# ============================================================
# 🔧 Ajuste dos nomes das colunas para padronizar
# ============================================================
df.rename(columns={
    "SecaoLocal": "Grupo",                # Antes: SeparacaoLocal
    "local": "Local",
    "umidade_do_ar": "Umidade",
    "temperatura_ambiente": "Temperatura Ambiente",
    "temp_agua": "Temperatura da agua",
    "ph": "Ph",
    "ntu": "NTU",
    "lat": "Latitude",
    "long": "Longitude",
    "contraste_termico": "Contraste termico",
    "indicador_umidade": "Indicador Umidade",
    "sensacao_termica": "Sensação Termica"
}, inplace=True)

# ============================================================
# 🎨 Configuração do Streamlit
# ============================================================
st.set_page_config(
    page_title="Estação de tratamento de água",
    page_icon="🚰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("💧 Dashboard - Estação de Tratamento de Água")

px.defaults.template = "plotly_white"

# ============================================================
# 🎛️ SIDEBAR (Filtros)
# ============================================================
st.sidebar.header("Filtros")

locais = st.sidebar.multiselect(
    "Filtrar por Local",
    options=df["Local"].unique(),
    default=df["Local"].unique()
)

grupos = st.sidebar.multiselect(
    "Filtrar por Grupo",
    options=df["Grupo"].unique(),
    default=df["Grupo"].unique()
)

# Aplicando filtros
df = df[df["Local"].isin(locais)]
df = df[df["Grupo"].isin(grupos)]

# ============================================================
# 📌 KPIs (Métricas rápidas)
# ============================================================
col1, col2, col3 = st.columns(3)

col1.metric(
    "Maior pH registrado",
    f"{df['Ph'].max():.2f}"
)

col2.metric(
    "Temp. média da água (°C)",
    f"{df['Temperatura da agua'].mean():.1f} °C"
)

col3.metric(
    "Máx. Sensação Térmica",
    f"{df['Sensação Termica'].max():.1f}"
)

st.markdown("---")

# ============================================================
# 📑 TABS DO DASHBOARD
# ============================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Comparações",
    "🗺️ Mapa - pH",
    "🗺️ Mapa - Sensação Térmica",
    "📊 Gráficos de Barras"
])

# ============================================================
# 📈 TAB 1 - Gráfico de Linha + Dispersão
# ============================================================
with tab1:
    st.subheader("📈 Sensação Térmica x Temperatura Ambiente")

    fig1 = px.line(
        df,
        x="Local",
        y="Sensação Termica",
        labels={"Local": "Local", "Sensação Termica": "Sensação Térmica"}
    )

    fig1.add_bar(
        x=df["Local"],
        y=df["Temperatura Ambiente"],
        name="Temperatura Ambiente"
    )

    st.plotly_chart(fig1, use_container_width=True)


    st.subheader("📊 Dispersão — pH vs Temperatura da Água por Grupo")

    fig3 = px.scatter(
        df,
        x="Ph",
        y="Temperatura da agua",
        color="Grupo",
        symbol="Grupo",
        hover_name="Local",
        title="Relação entre pH e Temperatura da Água",
        labels={
            "Ph": "pH da Água",
            "Temperatura da agua": "Temperatura da Água (°C)",
            "Grupo": "Grupo"
        }
    )

    st.plotly_chart(fig3, use_container_width=True)

# ============================================================
# 🗺️ TAB 2 - MAPA COM pH
# ============================================================
with tab2:
    st.subheader("🗺️ Mapa — pH da Água nos Pontos Monitorados")

    fig_map1 = px.scatter_mapbox(
        df,
        lat="Latitude",
        lon="Longitude",
        color="Ph",
        color_continuous_scale=px.colors.sequential.Agsunset[::-1],
        size="Ph",
        hover_name="Local",
        hover_data={
            "Ph": True,
            "Umidade": True,
            "Temperatura da agua": True,
            "NTU": True
        },
        zoom=15,
        height=650,
        size_max=22
    )

    fig_map1.update_layout(
        mapbox_style="carto-positron",
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(fig_map1, use_container_width=True)

# ============================================================
# 🗺️ TAB 3 - MAPA COM SENSAÇÃO TÉRMICA
# ============================================================
with tab3:
    st.subheader("🔥 Mapa — Sensação Térmica nos Pontos Monitorados")

    fig_map2 = px.scatter_mapbox(
        df,
        lat="Latitude",
        lon="Longitude",
        color="Sensação Termica",
        color_continuous_scale=px.colors.sequential.Agsunset[::-1],
        size="Sensação Termica",
        hover_name="Local",
        hover_data={
            "Umidade": True,
            "Temperatura Ambiente": True,
            "Temperatura da agua": True,
            "Contraste termico": True,
            "Sensação Termica": True
        },
        zoom=15,
        height=650,
        size_max=25
    )

    fig_map2.update_layout(
        mapbox_style="carto-positron",
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(fig_map2, use_container_width=True)

# ============================================================
# 📊 TAB 4 - GRÁFICOS DE BARRAS
# ============================================================
with tab4:
    st.subheader("📊 pH por Local")

    fig4 = px.bar(
        df,
        x="Local",
        y="Ph",
        color="Grupo",
        text_auto=True
    )
    st.plotly_chart(fig4, use_container_width=True)

    st.subheader("📊 Umidade por Local")

    fig5 = px.bar(
        df,
        x="Local",
        y="Umidade",
        color="Grupo",
        text_auto=True
    )
    st.plotly_chart(fig5, use_container_width=True)

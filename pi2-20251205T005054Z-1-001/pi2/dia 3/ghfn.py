import streamlit as st
import pandas as pd
import plotly.express as px
import pymysql

conexao = pymysql.connect(
   host="localhost",
   user="root",
   password="",
   database="tratamento_de_agua",
)

query = "SELECT * FROM analise"
df = pd.read_sql(query, con=conexao)
conexao.close()

st.set_page_config(
    page_title="Estação de tratamento de água",
    page_icon="🚰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Dashboard com dados de uma estação de tratamento de água")

col1 = st.columns((4,2.7), gap='small')
col2 = st.columns((4,3), gap='small')
col3 = st.columns((1,1), gap='large')

LinhaBarra = px.line(
    x=df["Local"],
    y=df["Sensação Termica"],
    labels={"x": "Local", "y": "Sensação Termica"}
)
LinhaBarra.add_bar(
    x=df["Local"],
    y=df["Temperatura Ambiente"],
    name="Temperatura Ambiente"
)
LinhaBarra.update_layout(title="Sensação Térmica x Temperatura Ambiente por Local")
with col1[1]:
    st.plotly_chart(LinhaBarra, use_container_width=True)

MapaPh = px.scatter_mapbox(
    df,
    lat="Latitude",
    lon="Longitude",
    color_continuous_scale=px.colors.sequential.Agsunset[::-1],
    size="Ph",
    color="Ph",
    hover_name="Local",
    hover_data={
        "Ph": True,
        "Umidade": True,
        "Temperatura da agua": True,
        "NTU": True,
    },
    zoom=15,
    height=500,
    size_max=20
)
MapaPh.update_layout(
    mapbox_style="carto-positron",
    margin=dict(l=0, r=0, t=0, b=0),
    title="Mapa de pH da Água"
)
with col2[0]:
    st.plotly_chart(MapaPh, use_container_width=True)

dispersao = px.scatter(
    df,
    x="Ph",
    y="Temperatura da agua",
    color="SeparacaoLocal",
    symbol="SeparacaoLocal",
    hover_name="Local",
    labels={
        "Ph": "pH da Água",
        "Temperatura da agua": "Temperatura da Água (°C)",
        "SeparacaoLocal": "Grupo"
    }
)
dispersao.update_layout(title="Dispersão: pH x Temperatura da Água por Grupo")
with col2[1]:
    st.plotly_chart(dispersao, use_container_width=True)

barraPh = px.bar(
    df,
    x="Local",
    y="Ph",
    color="SeparacaoLocal",
    text_auto=True
)
barraPh.update_layout(title="pH da Água por Local")
with col3[0]:
    st.plotly_chart(barraPh, use_container_width=True)

barraUmidade = px.bar(
    df,
    x='Local',
    y='Umidade',
    color='SeparacaoLocal',
    text_auto=True
)
barraUmidade.update_layout(title="Umidade por Local")
with col3[1]:
    st.plotly_chart(barraUmidade, use_container_width=True)

MapaCalor = px.scatter_mapbox(
    df,
    lat="Latitude",
    lon="Longitude",
    color_continuous_scale=px.colors.sequential.Agsunset[::-1],
    size="Sensação Termica",
    color="Sensação Termica",
    hover_name="Local",
    hover_data={
        "Umidade": True,
        "Temperatura Ambiente": True,
        "Temperatura da agua": True,
        "Contraste termico": True,
        "Sensação Termica": True
    },
    zoom=15,
    height=500,
    size_max=20
)
MapaCalor.update_layout(
    mapbox_style="carto-positron",
    margin=dict(l=0, r=0, t=0, b=0),
    title="Mapa de Sensação Térmica"
)
with col1[0]:
    st.plotly_chart(MapaCalor, use_container_width=True)

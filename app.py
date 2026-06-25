import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Dashboard de Obras", layout="wide")

st.title("🏗️ Dashboard de Controle de Obras")

np.random.seed(42)

n = 50

df = pd.DataFrame({
    "Obra": [f"Obra {i}" for i in range(1, n+1)],
    "Cidade": np.random.choice(
        ["Lajeado", "Estrela", "Teutônia", "Encantado"],
        n
    ),
    "Custo Previsto": np.random.randint(
        200000,
        2000000,
        n
    ),
    "Progresso": np.random.randint(
        0,
        100,
        n
    )
})

df["Custo Real"] = (
    df["Custo Previsto"]
    * np.random.uniform(0.9, 1.2, n)
).round(2)

df["Status"] = np.where(
    df["Progresso"] >= 100,
    "Concluída",
    np.where(
        df["Progresso"] >= 70,
        "Finalização",
        "Em andamento"
    )
)

st.sidebar.header("Filtros")

cidade = st.sidebar.multiselect(
    "Cidade",
    df["Cidade"].unique(),
    default=df["Cidade"].unique()
)

status = st.sidebar.multiselect(
    "Status",
    df["Status"].unique(),
    default=df["Status"].unique()
)

df_filtrado = df[
    (df["Cidade"].isin(cidade))
    & (df["Status"].isin(status))
]

st.subheader("Quantidade de Obras por Cidade")
st.plotly_chart(
    px.bar(df_filtrado["Cidade"].value_counts())
)

st.subheader("Custo Previsto x Real")
st.plotly_chart(
    px.scatter(
        df_filtrado,
        x="Custo Previsto",
        y="Custo Real",
        color="Cidade"
    )
)

st.subheader("Status das Obras")
st.plotly_chart(
    px.pie(
        df_filtrado,
        names="Status"
    )
)

st.subheader("Distribuição do Progresso")
st.plotly_chart(
    px.histogram(
        df_filtrado,
        x="Progresso"
    )
)

st.dataframe(df_filtrado)

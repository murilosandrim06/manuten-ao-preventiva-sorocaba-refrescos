import streamlit as st
import pandas as pd

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Sorocaba Refrescos",
    layout="wide"
)

# ==========================================
# TÍTULO
# ==========================================

st.title("Sistema de Manutenção Preventiva")
st.subheader("Sorocaba Refrescos")

# ==========================================
# BANCO DE DADOS SIMPLES
# ==========================================

if "equipamentos" not in st.session_state:

    st.session_state.equipamentos = [
        {
            "Equipamento": "Máquina de envase",
            "Setor": "Produção",
            "Status": "Revisão em dia"
        },

        {
            "Equipamento": "Esteira transportadora",
            "Setor": "Logística",
            "Status": "Revisão pendente"
        },

        {
            "Equipamento": "Câmara frigorífica",
            "Setor": "Refrigeração",
            "Status": "Revisão em dia"
        }
    ]

# ==========================================
# MENU LATERAL
# ==========================================

menu = st.sidebar.selectbox(

    "Menu",

    [
        "Dashboard",
        "Cadastrar Equipamento",
        "Relatório"
    ]
)

# ==========================================
# DASHBOARD
# ==========================================

if menu == "Dashboard":

    st.header("Equipamentos Industriais")

    df = pd.DataFrame(
        st.session_state.equipamentos
    )

    st.dataframe(df)

# ==========================================
# CADASTRO
# ==========================================

elif menu == "Cadastrar Equipamento":

    st.header("Cadastro de Equipamento")

    nome = st.text_input("Nome do equipamento")

    setor = st.text_input("Setor")

    status = st.selectbox(

        "Status",

        [
            "Revisão em dia",
            "Revisão pendente"
        ]
    )

    if st.button("Cadastrar"):

        st.session_state.equipamentos.append({

            "Equipamento": nome,
            "Setor": setor,
            "Status": status
        })

        st.success("Equipamento cadastrado!")

# ==========================================
# RELATÓRIO
# ==========================================

elif menu == "Relatório":

    st.header("Relatório de Manutenção")

    total = len(
        st.session_state.equipamentos
    )

    pendentes = 0

    for item in st.session_state.equipamentos:

        if item["Status"] == "Revisão pendente":

            pendentes += 1

    revisados = total - pendentes

    percentual = (revisados / total) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total",
        total
    )

    col2.metric(
        "Revisados",
        revisados
    )

    col3.metric(
        "Pendentes",
        pendentes
    )

    st.progress(percentual / 100)

    st.write(
        f"Percentual revisado: {percentual:.1f}%"
    )
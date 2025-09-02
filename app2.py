# import streamlit as st 

# st.set_page_config (
#     page_title="Painel de habitos",
#     page_icon="\n",
#     layout="wide" 
# )

# st.title("Painel de Habitos")
# st.subheader("Registre e visualize seus habitos diarios")

# st.sidebar.header("Seus habitos")
# sono = st.sidebar.slider("Horas de sono", 0, 12, 8)
# agua = st.sidebar.slider("Copos de Agua", 0, 10, 5)
# alimentacao = st.sidebar.slider("Nivel de Alimentação", 0,2,4)
# exercicio = st.sidebar.selectbox("Exercicios", ["Nenhum", "Leve", "Moderado", "Intenso"])

# st.metric("Sono", f"{sono} horas")
# st.metric("Água", f"{agua}copos")
# st.metric("exercicios", exercicio)

# col1, col2, col3, col4 = st.columns(4)

# with col1:
#     st.header("Detalhes de sono")
#     st.write("Voce dormiu bem"if sono >= 6 else "Tente dormir mais")

# with col2:
#     st.header("Hidratação")
#     st.write("Otimo, vc esta se hidratando!" if agua >= 6 else "Beba mais agua")

# with col3:
#     st.header("Exercicios")
#     st.write("Parabens!" if exercicio != "Nemhum" else "Tente se movimentar hoje")

# with col4:
#     st.header("Alimentação")
#     st.write("Otimo vc esta fazendo o minino" if alimentacao >= 2 else "Ok ja esta fazendo algo de util")

# with st.expander("Dicas rapidas"):
#     st.write(" - Durma pelo menos 7 horas")
#     st.write(" - Beba pelo menos 6 copos de água")
#     st.write(" - Sempre se exercite diariamente")
#     st.write(" - Para manter uma boa alimentação devese fazer entorno de 3 refeiçoes por dia mais alguns lançes leves")
#     st.write(" - A sua alimentação deve conter muintas verduras e legumes")

# st.markdown("---")
# st.markdown(" Projeto de Streamlit com a bliblioteca STREAMLT")

import streamlit as st 

st.set_page_config (
    page_title="Rotina de Estudo 2025",
    page_icon="\n",
    layout="wide" 
)

st.title("Painel de Metas de Estudo")
st.subheader("Registre e visualize sua Rotina")

st.sidebar.header("Sua Rotina")
materias = st.sidebar.slider("Numero de Materias", 0, 12, 18)
dia = st.sidebar.slider("Dias de Estudo", 0, 7, 4)
pausa = st.sidebar.slider("Numero de pausas", 0,2,4)
exercicio = st.sidebar.selectbox("Exercicios", ["Nenhum", "Leve", "Moderado", "Intenso"])

st.metric("materias", f"{materias} do seu curso")
st.metric("Dias", f"{dia} de estudo")
st.metric("Pausas por hora",f"{pausa} pos hora")
st.metric("exercicios", exercicio)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.header("Materias")
    st.write("Voce tem poucas materias"if materias >= 10 else "vc tam muintas materias")

with col2:
    st.header("vpoce estuda bastante?")
    st.write("Vc estuda o suficiente" if dia >= 5 else "Voce estuda intorno de", f"{dia}")

with col3:
    st.header("Exercicios")
    st.write("Parabens!" if exercicio != "Nemhum" else "Tente se movimentar hoje")

with col4:
    st.header("Pausas")
    st.write("Otimo vc faz pausas o bastante" if pausa >= 2 else "Ok esta fazendo um numero boa")

with st.expander("Dicas rapidas de estudo"):
    st.write(" - Antes de uma prova durma pelo menos 7 horas")
    st.write(" - Separe as materias entre aquelas que vc tem facilidade e aquelas que vc te mais facilidade")
    st.write(" - Devese focar naquelas em que voce tem mais dificuldade - Para Provas Comuns e de menos de 100 Questoes")
    st.write(" - Caso seja para com concurso ou prova seria devese focar no que ja se sabe")
    st.write(" - Sempre busque criar mapas mentais")
    st.write(" - Busque fazer resumos diversos resumos sobre o conteyudos")

st.markdown("---")
st.markdown(" Projeto de Streamlit com a bliblioteca STREAMLT")
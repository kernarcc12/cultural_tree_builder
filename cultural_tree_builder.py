"""
cultural_tree_builder.py
App Streamlit para gerar Árvore de Problemas e Árvore de Objetivos
Uso:
    pip install streamlit graphviz
    streamlit run cultural_tree_builder.py
"""

import streamlit as st
from graphviz import Digraph
import json
from datetime import datetime

st.set_page_config(page_title="Cultural Tree Builder", layout="wide",
                   initial_sidebar_state="expanded")

# ---------- Estilo visual futurista ----------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg,#081229 0%, #0b2a3a 40%, #071c2b 100%);
        color: #E6F1FF;
        font-family: "Segoe UI", Roboto, Arial;
    }
    .futuristic-card {
        background: rgba(255,255,255,0.03);
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.6), 0 0 40px rgba(60,160,255,0.06) inset;
        border: 1px solid rgba(60,160,255,0.08);
    }
    .title-gradient {
        background: linear-gradient(90deg,#6ef0ff, #8a7cff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 34px;
    }
    .muted { color: #9fb7d6; font-size: 14px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Funções de geração ----------

def build_graph_problem(tree: dict):
    """Cria a Árvore de Problemas com zoom fixo em 0.5"""
    scale = 0.5
    dot = Digraph(comment="Árvore de Problemas", format="svg")
    dot.attr(rankdir="TB", bgcolor="#071827", pad="0.5", splines="ortho",
             nodesep=str(0.6 * scale), ranksep=str(0.9 * scale), size="8,10!")
    dot.attr('node', shape='box', style='rounded,filled', fontname="Helvetica",
             fillcolor="#021826", fontcolor="#E6F1FF", color="#2CA8FF",
             fontsize=str(int(14 * scale)))
    dot.node("central", tree["central"])
    for i, c in enumerate(tree["causes"]):
        nid = f"cause_{i}"
        dot.node(nid, c)
        dot.edge(nid, "central", arrowhead="vee")
    for j, c in enumerate(tree["consequences"]):
        nid = f"cons_{j}"
        dot.node(nid, c)
        dot.edge("central", nid, arrowhead="vee")
    return dot

def build_graph_objective(tree: dict):
    """Cria a Árvore de Objetivos com zoom fixo em 0.5"""
    scale = 0.5
    dot = Digraph(comment="Árvore de Objetivos", format="svg")
    dot.attr(rankdir="TB", bgcolor="#071827", pad="0.5", splines="ortho",
             nodesep=str(0.6 * scale), ranksep=str(0.9 * scale), size="8,10!")
    dot.attr('node', shape='box', style='rounded,filled', fontname="Helvetica",
             fillcolor="#021826", fontcolor="#E6F1FF", color="#b58cff",
             fontsize=str(int(14 * scale)))
    dot.node("central_obj", tree["central"])
    for i, m in enumerate(tree["means"]):
        nid = f"mean_{i}"
        dot.node(nid, m)
        dot.edge(nid, "central_obj", arrowhead="vee", style="dashed")
    for j, r in enumerate(tree["results"]):
        nid = f"res_{j}"
        dot.node(nid, r)
        dot.edge("central_obj", nid, arrowhead="vee")
    return dot

def generate_problem_tree(project_name: str):
    """Gera problema central, causas e consequências básicas"""
    central = f"Baixa participação comunitária em {project_name}"
    causes = [
        "Falta de divulgação cultural",
        "Escassez de recursos e materiais",
        "Desinteresse do público jovem",
        "Baixo engajamento das escolas",
        "Pouco apoio institucional"
    ]
    consequences = [
        "Redução da identidade cultural local",
        "Perda de tradições e saberes",
        "Diminuição do público em eventos culturais"
    ]
    return {"central": central, "causes": causes, "consequences": consequences}

def invert_to_objectives(problem_tree: dict):
    """Transforma problemas em objetivos"""
    central_obj = problem_tree["central"].replace("Baixa", "Aumento da")
    means = [
        "Ampliar ações de divulgação",
        "Garantir apoio e recursos financeiros",
        "Promover oficinas culturais nas escolas",
        "Estimular o interesse dos jovens",
        "Fortalecer parcerias culturais locais"
    ]
    results = [
        "Fortalecimento da identidade cultural local",
        "Preservação das tradições e saberes",
        "Crescimento do público e da visibilidade cultural"
    ]
    return {"central": central_obj, "means": means, "results": results}

# ---------- Interface ----------
col1, _ = st.columns([1, 1])
with col1:
    st.markdown('<div class="title-gradient">Cultural Tree Builder</div>', unsafe_allow_html=True)
    st.markdown('<div class="muted">Gere automaticamente a Árvore de Problemas e a Árvore de Objetivos com estilo futurista.</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Parâmetros do projeto")
    project_name = st.text_input("Nome do projeto cultural", value="Oficina de Máscara e Relho")
    auto_save = st.checkbox("Incluir data no nome dos arquivos exportados", value=True)
    st.markdown("---")
    st.markdown("Clique em **Gerar modelagem** para criar as árvores automaticamente.")

if st.button("Gerar modelagem", type="primary"):
    # Gera árvores
    problem_tree = generate_problem_tree(project_name)
    objective_tree = invert_to_objectives(problem_tree)

    dot_problem = build_graph_problem(problem_tree)
    dot_objective = build_graph_objective(objective_tree)

    # Mostra gráficos
    st.markdown("<div class='futuristic-card'>", unsafe_allow_html=True)
    st.subheader("🌳 Árvore de Problemas")
    st.graphviz_chart(dot_problem.source, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)

    st.markdown("<div class='futuristic-card'>", unsafe_allow_html=True)
    st.subheader("🌟 Árvore de Objetivos")
    st.graphviz_chart(dot_objective.source, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # Resumo textual
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("<div class='futuristic-card'>", unsafe_allow_html=True)
    st.subheader("📄 Resumo da modelagem")
    st.write("**Problema central:**", problem_tree["central"])
    st.write("**Causas:**")
    for c in problem_tree["causes"]:
        st.write("- " + c)
    st.write("**Consequências:**")
    for c in problem_tree["consequences"]:
        st.write("- " + c)
    st.write("---")
    st.write("**Objetivo central:**", objective_tree["central"])
    st.write("**Meios:**")
    for m in objective_tree["means"]:
        st.write("- " + m)
    st.write("**Resultados esperados:**")
    for r in objective_tree["results"]:
        st.write("- " + r)
    st.markdown("</div>", unsafe_allow_html=True)

    st.success("Modelagem gerada com sucesso!")
else:
    st.markdown("<div class='futuristic-card'>Digite o nome do projeto e clique em **Gerar modelagem**.</div>", unsafe_allow_html=True)

import streamlit as st
import sqlite3
import pandas as pd
import ollama

# 1. Função que lê todo o banco e entrega um DataFrame do Pandas pronto para a IA usar
def obter_dados_completos():
    conexao = sqlite3.connect('empresa.db')
    df_vendas = pd.read_sql_query("SELECT * FROM vendas", conexao)
    df_clientes = pd.read_sql_query("SELECT * FROM clientes", conexao)
    conexao.close()
    return pd.merge(df_vendas, df_clientes, on="id_cliente")

# 2. A IA agora gera CÓDIGO PYTHON para o Streamlit, não mais SQL
def ia_geradora_de_graficos(pergunta_usuario):
    prompt_sistema = """
    Você é um cientista de dados especialista em Streamlit e Pandas.
    O usuário tem um DataFrame do Pandas chamado `df` com as colunas: ['id_venda', 'id_cliente', 'produto', 'valor', 'data_venda', 'nome', 'cidade', 'idade'].

    Sua tarefa é gerar o código Python necessário para criar o gráfico que o usuário pediu usando o Streamlit.
    Use comandos como `st.bar_chart()`, `st.line_chart()` ou `st.area_chart()`.
    Sempre agrupe ou trate os dados antes se necessário (ex: df.groupby('produto')['valor'].sum()).

    Regra estrita: Responda APENAS com o código Python puro. Não coloque ```python, não dê explicações. Apenas o código que possa ser executado diretamente.
    """

    resposta = ollama.chat(model='minimax-m3:cloud', messages=[
        {'role': 'system', 'content': prompt_sistema},
        {'role': 'user', 'content': f"Gere o código para: {pergunta_usuario}"}
    ])
    
    # Limpeza básica de Markdown se a IA teimar em colocar
    codigo = resposta['message']['content'].strip()
    codigo = codigo.replace("```python", "").replace("```", "").strip()
    return codigo

# --- INTERFACE ---
st.set_page_config(page_title="BI Sob Demanda", page_icon="🔮")
st.title("🔮 BI Generativo Sob Demanda")
st.write("Digite o gráfico que você quer que a IA construa em tempo real.")

# Carrega os dados na variável `df` (a IA sabe que essa variável existe)
df = obter_dados_completos()

# Input do usuário
pedido = st.text_input("Ex: Gere um gráfico de barras das vendas por cidade", "")

if pedido:
    with st.spinner("IA construindo seu gráfico..."):
        # A IA pensa e cria o código em texto
        codigo_python_gerado = ia_geradora_de_graficos(pedido)
        
        # Mostra o código que a IA inventou (legal para você ver o que ela fez)
        st.subheader("Código gerado pela IA:")
        st.code(codigo_python_gerado, language="python")
        
        st.subheader("Resultado Visual (BI):")
        try:
            # A MÁGICA: O Python executa o texto da IA como código vivo!
            exec(codigo_python_gerado)
        except Exception as e:
            st.error(f"A IA gerou um código com erro: {e}. Tente refinar sua pergunta.")
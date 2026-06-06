import sqlite3
import ollama

# 1. Função para pedir à IA que gere o SQL (o código que você já testou)
def pedir_sql_para_ia(pergunta_usuario):
    esquema_do_banco = """
    Você é um especialista em SQL. Sua única tarefa é transformar perguntas em linguagem natural em queries SQL válidas para o SQLite.

    Aqui está a estrutura do banco de dados:
    - Tabela `clientes`:
      * id_cliente (INTEGER)
      * nome (TEXT)
      * cidade (TEXT)
      * idade (INTEGER)

    - Tabela `vendas`:
      * id_venda (INTEGER)
      * id_cliente (INTEGER)
      * produto (TEXT)
      * valor (REAL)
      * data_venda (TEXT)

    Regra estrita: Responda APENAS com a query SQL gerada. Não adicione markdown, explicações ou saudações. Apenas o texto puro da query SQL.
    """

    resposta = ollama.chat(model='minimax-m3:cloud', messages=[
        {'role': 'system', 'content': esquema_do_banco},
        {'role': 'user', 'content': f"Transforme em SQL: {pergunta_usuario}"}
    ])
    
    return resposta['message']['content'].strip()

# 2. Função para executar a query gerada no nosso banco de dados real
def executar_sql_no_banco(sql_query):
    try:
        conexao = sqlite3.connect('empresa.db')
        cursor = conexao.cursor()
        
        cursor.execute(sql_query)
        resultados = cursor.fetchall()
        
        conexao.close()
        return resultados
    except Exception as e:
        return f"Erro ao executar o SQL: {e}"

# --- FLUXO PRINCIPAL DO SISTEMA ---
if __name__ == "__main__":
    print("--- ASSISTENTE DE BI INTELIGENTE ---")
    pergunta = input("O que você deseja saber hoje? ")
    
    # Passo A: A IA gera o SQL
    sql_gerado = pedir_sql_para_ia(pergunta)
    print(f"\n[IA] SQL Gerado: {sql_gerado}")
    
    # Passo B: O Python executa no banco de dados
    dados_do_banco = executar_sql_no_banco(sql_gerado)
    print(f"[Banco de Dados] Dados encontrados: {dados_do_banco}")
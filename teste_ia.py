import ollama

# 1. Pegamos a pergunta do usuário no terminal
pergunta_do_usuario = input("O que você quer saber sobre o banco de dados? (Ex: Quem mora em São Paulo?): ")

# 2. Criamos o "Contexto" que explica para a IA como o nosso banco de dados é estruturado
esquema_do_banco = """
Você é um especialista em SQL. Sua única tarefa é transformar perguntas em linguagem natural em queries SQL válidas para o SQLite.

Aqui está a estrutura do banco de dados:
- Tabela `clientes`:
  * id_cliente (INTEGER, CHAVE PRIMÁRIA)
  * nome (TEXT)
  * cidade (TEXT)
  * idade (INTEGER)

- Tabela `vendas`:
  * id_venda (INTEGER, CHAVE PRIMÁRIA)
  * id_cliente (INTEGER, CHAVE ESTRANGEIRA referenciando clientes.id_cliente)
  * produto (TEXT)
  * valor (REAL)
  * data_venda (TEXT)

Regra estrita: Responda APENAS E EXCLUSIVAMENTE com a query SQL gerada. Não adicione saudações, explicações ou blocos de código com markdown (como ```sql). Apenas o texto da query.
"""

# 3. Enviamos o Contexto + a Pergunta do Usuário para o Ollama
print("\nPensando... Traduzindo sua pergunta para SQL...\n")

resposta = ollama.chat(model='minimax-m3:cloud', messages=[
    {
        'role': 'system', # O 'system' define o comportamento/regras da IA
        'content': esquema_do_banco 
    },
    {
        'role': 'user', # O 'user' é o comando do usuário atual
        'content': f"Transforme em SQL: {pergunta_do_usuario}"
    }
])

# 4. Extraímos o texto que a IA gerou
sql_gerado = resposta['message']['content'].strip()

# 5. Mostramos o resultado na tela
print("--- SQL GERADO PELA IA ---")
print(sql_gerado)
print("--------------------------")
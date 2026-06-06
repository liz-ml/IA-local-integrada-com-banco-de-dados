import sqlite3

# 1. Conecta ao banco de dados (se não existir, ele cria o arquivo)
conexao = sqlite3.connect('empresa.db')
cursor = conexao.cursor()

# 2. Criação da tabela de Clientes
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cidade TEXT,
    idade INTEGER
)
''')

# 3. Criação da tabela de Vendas
cursor.execute('''
CREATE TABLE IF NOT EXISTS vendas (
    id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente INTEGER,
    produto TEXT,
    valor REAL,
    data_venda TEXT,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
)
''')

# 4. Inserindo dados falsos para a gente brincar
clientes_dados = [
    ('Ana Silva', 'São Paulo', 29),
    ('Bruno Costa', 'Rio de Janeiro', 35),
    ('Carlos Souza', 'Belo Horizonte', 42),
    ('Daniela Lima', 'São Paulo', 31)
]

vendas_dados = [
    (1, 'Notebook', 4500.00, '2026-05-10'),
    (2, 'Smartphone', 2500.00, '2026-05-12'),
    (3, 'Monitor 4K', 1800.00, '2026-05-15'),
    (1, 'Mouse Sem Fio', 150.00, '2026-05-20'),
    (4, 'Notebook', 4500.00, '2026-05-22')
]

cursor.executemany('INSERT INTO clientes (nome, cidade, idade) VALUES (?, ?, ?)', clientes_dados)
cursor.executemany('INSERT INTO vendas (id_cliente, produto, valor, data_venda) VALUES (?, ?, ?, ?)', vendas_dados)

# Salva as alterações e fecha a conexão
conexao.commit()
conexao.close()

print("Banco de dados 'empresa.db' criado com sucesso e populado!")
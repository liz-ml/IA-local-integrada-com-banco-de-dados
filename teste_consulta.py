import sqlite3

conexao = sqlite3.connect('empresa.db')
cursor = conexao.cursor()


cursor.execute("SELECT clientes.cidade, SUM(vendas.valor) AS total_vendas FROM clientes LEFT JOIN vendas ON clientes.id_cliente = vendas.id_cliente GROUP BY clientes.cidade")

resultados = cursor.fetchall()

for cidade, total_vendas in resultados:
    print(f"Cidade: {cidade}, Total de Vendas: {total_vendas}")

conexao.close()



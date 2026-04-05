import sqlite3

def conectar():
    conn = sqlite3.connect("financeiro.db")
    return conn

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        produto TEXT,
        preco_venda REAL,
        taxa_plataforma REAL,
        custo_produto REAL
    )
    """)

    conn.commit()
    conn.close()

def salvar_venda(produto, preco_venda, taxa_plataforma, custo_produto):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO vendas(produto, preco_venda, taxa_plataforma, custo_produto)
    VALUES (?, ?, ?, ?)
    """, (produto, preco_venda, taxa_plataforma, custo_produto))
    conn.commit()
    conn.close()

def listar_vendas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vendas")
    vendas = cursor.fetchall()

    conn.close()
    return vendas
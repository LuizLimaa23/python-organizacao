
import sqlite3
conexao = sqlite3.connect('estudos.db')
cursor = conexao.cursor()
def criartabela(tabela):
    cursor.execute(f'CREATE TABLE IF NOT EXISTS {tabela}(id INTEGER PRIMARY KEY AUTOINCREMENT,nome TEXT NOT NULL,meta REAL DEFAULT 0,completadas REAL DEFAULT 0)')
    conexao.commit()
def inserir(tabela,nome,meta):
    cursor.execute(f"INSERT INTO {tabela} (nome,meta) VALUES('{nome}', {meta})")
    conexao.commit()
def listar(tabela):
    cursor.execute(f'SELECT * FROM {tabela}')
    resultados= cursor.fetchall()
    print(resultados)
def buscarmaterias(result):
    cursor.execute(f"SELECT * FROM materias WHERE nome = '{result}'")
    return cursor.fetchone()

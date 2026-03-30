

from database import criartabela
from database import inserir
from database import listar
tabela = input("Digite o nome da tabela")
nome = input("Digite a matéria a ser adicionada: ")
meta= input("Digite uma meta de horas para esta matéria: ")
criartabela(tabela)
inserir(tabela,nome,meta)
print("Tabela criada com sucesso!!")
listar(tabela)



# cursor.execute("INSERT INTO materias (nome,meta_horas) VALUES('Phyton', 40)")
# conexao.commit()
# cursor.execute('SELECT * FROM materias')
# resultados = cursor.fetchall()
# print(resultados)
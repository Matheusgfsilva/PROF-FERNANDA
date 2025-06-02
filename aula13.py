import mysql.connector  # type:ignore

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="aula12"
)

cursor = conn.cursor()


def cadastraraluno():
    nome = input('Digite o nome do aluno: ')
    nota1 = float(input('Digite a primeira nota: '))
    nota2 = float(input('Digite a segunda nota: '))
#   alunos.append([nome, n1, n2])

    insert_query = '''insert into alunos(nome, nota1, nota2) values(%s,%s,%s)''' #insercao precisa de '''
    insert_values = (nome, nota1, nota2)  # <- corrigido aqui!
    cursor.execute(insert_query, insert_values)
    conn.commit()

def listar():
    select_query = "select*from alunos" #esses nao precisam de ''' podem ser ""
    cursor.execute(select_query)
    alunos = cursor.fetchall()
    for nome, nota1, nota2 in alunos:
        print(nome,nota1,nota2)
    conn.commit()

def deletar():
    delete_query = "delete from alunos"
    cursor.execute(delete_query)
    print("Deletados com sucesso!")

def nomedel():
    nomedelet = input('Digite o nome da pessoa que você quer deletar ')
    delete_query = "delete from aluno where nome=%s"
    cursor.execute(delete_query,(nomedelet,))
    conn.commit()
    if cursor.rowcount:
        print('Deletado com sucesso')
    else:
        print('Nome não encontrado')

def attaluno():
    nome = input('Digite o nome do aluno que deseja atualizar ')
    check_query = "select * from aluno where nome=%s"
    cursor.execute(check_query,(nome,))
    aluno = cursor.fetchone()
    if aluno:
        nome_att = input('Digite o nome atualizado ')
        update_query = "update aluno set nome = %s where nome = %s"
        update_values = (nome_att, nome)
        cursor.execute(update_query,update_values)
        conn.commit()
        print('Nome atualizado')
    else:
        print('Nome não encontrado')

def pesqaluno():
    nome = input("Digite o nome do aluno para a pesquisa ")
    select_query = "select * from aluno where nome=%s"
    cursor.execute(select_query,(nome,))
    aluno = cursor.fetchall()
    if aluno:
        # print(f"nome: {aluno[0]}, nota1: {aluno[1]}, nota2: {aluno[2]}")
        for nome, nota1, nota2 in aluno:
            print(f"nome: {nome}, nota1: {nota1}, nota2: {nota2}")
    else:
        print('Aluno não encontrado')

alunos = []
while True:
    esc = int(input('Digite 1 para cadastrar; 2 para listar; 3 para deletar; 4 para pesquisar; 5 para deletar por campo; 6 para atualizar aluno, 9 para sair\n'))
    if esc == 1:
        cadastraraluno()
    elif esc == 2:
        listar()
    elif esc == 3:
        deletar()
    elif esc == 4:
        pesqaluno()
    elif esc == 5:
        nomedel()
        print('Excluindo...')
    elif esc == 6:
        attaluno()
    else:
        break

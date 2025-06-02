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

'''
def pesquisar_aluno():
    pesquisa = input("Digite o Nome do Aluno para pesquisa: ")
    for aluno in alunos:
        if aluno[0] == pesquisa:  # aluno[0] é o Nome
            print(f"nome: {aluno[0]}, nota1: {aluno[1]}, nota2: {aluno[2]}")
            return

    print("Aluno não encontrado!")
def excluirnome():
    alunoexc = input('Digite o aluno excluido: ')
    for aluno in alunos:
        if aluno[0] == alunoexc:
            alunos.remove(aluno)
            print('Aluno removido ')
            return
    print ('Aluno não encontrado ')
'''
alunos = []
while True:
    esc = int(input('Digite 1 para cadastrar; 2 para listar; 3 para deletar; 4 para pesquisar; 5 para deletar por campo \n'))
    if esc == 1:
        cadastraraluno()
    elif esc == 2:
        listar()
    elif esc == 3:
        deletar()
    #elif esc == 4:
        #pesquisar_aluno()
    #elif esc == 5:
        #excluirnome()
        #print('Excluindo...')
    else:
        break

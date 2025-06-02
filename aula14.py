import mysql.connector #type:ignore
conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "",
    database = "Loja"
)
#conectar com o MySQL SEMPRE

cursor = conn.cursor()
def cad_prod():
    print("")
    name = str(input("Digite o nome do produto: "))
    price = float(input("Digite o preço do produto: "))
    qnt = int(input("Digite a quantidade de produtos desejada: "))
    insert_query = "insert into produto(nome, preco, quantidade) values(%s, %s, %s)" #inserir na tabela (query)
    cursor.execute(insert_query, (name, price, qnt)) #executar na tabela os dados
    conn.commit() #encerra tudo
    print("PRODUT CADASTRADO")
    print("")


def list_prod():
    print("")
    select_query = "select*from produto"
    cursor.execute(select_query)
    produtos = cursor.fetchall() #fetchall = "pegar tudo"
    for id, nome, preco, quantidade in produtos:
        print(id, nome, preco, quantidade)
    conn.commit() #nao precisa pois nao faz nenhuma alteracao no banco
    print("")

def delete_all():
    print("")
    delete_query = "delete from produto"
    cursor.execute(delete_query)
    print("DELETADO COM SUCESSO")
    conn.commit()
    print("")


def delete_prod():
    print("")
    prod_IDdel = int(input("Qual o ID do produto voce deseja deletar da lista? "))
    name_query = "select*from produto where ID = %s"
    cursor.execute(name_query, (prod_IDdel,))
    product = cursor.fetchone()
    if product:
        delone_query = "delete from produto where ID = %s"
        cursor.execute(delone_query, (prod_IDdel,)) #essa vírgura é OBRIGATÓRIA porque é só um elemento, ent nao eh identificado com tupla
        print("PRODUTO DELETADO COM SUCESSO")
        
    else:
        print("PRODUTO NAO ENCONTRADO")
    conn.commit()
    print("")


def attprod():
    print("")
    prod_ID = int(input("Qual o ID produto voce deseja atualizar? "))
    check_query = "select*from produto where ID = %s"
    cursor.execute(check_query,(prod_ID,))
    product = cursor.fetchone()
    if product:
        prod_attname = str(input("Qual é o nome do novo produto? "))
        prod_attprice = float(input("Qual é o valor do novo produto? "))
        prod_attqnt = int(input("Quantas unidades você deseja? "))
        update_query = "update produto set nome = %s, preco = %s, quantidade = %s where ID = %s"
        cursor.execute(update_query, (prod_attname, prod_attprice, prod_attqnt, prod_ID))
        conn.commit()#necessario pois fez alteracao no codigo e precisa confirmá-la
        print("PRODUTO ATUALIZADO")
    else:
        print("PRODUTO NAO ENCONTRADO")
    print("")
    

def findprod():
    print("")
    ID = int(input("Digite o ID do produto que você deseja saber informacoes: "))
    find_query = "select*from produto where ID = %s"
    cursor.execute(find_query, (ID,))
    product = cursor.fetchone()
    if product:
        print(f"ID={product[0]}, Nome={product[1]}, Preço={product[2]}, Quantidade={product[3]}")
    else:
        print("PRODUTO NAO ENCONTRADO")
    conn.commit()#nao precisa
    print("")

def lines(msg):
    print("")
    print("-=" * ((len(msg)) + 2))
    print(f" {msg}")
    print("-=" * ((len(msg)) + 2))
    print("")

lines("BEM VINDO(A) AO SUPERMERCADO DO MATHEUS")
while True:
    choice = int(input("Digite 1 para cadastrar um produto\nDigite 2 para listar os produtos\nDigite 3 para deletar todos os produtos\nDigite 4 para deletar apenas um produto\nDigite 5 para atualizar um produto\nDigite 6 para saber informações sobre um produto\nDigite outro numero para sair\nDigite: "))
    if choice == 1:
        cad_prod()
    elif choice == 2:
        list_prod()
    elif choice == 3:
        delete_all()
    elif choice == 4:
        delete_prod()
    elif choice == 5:
        attprod()
    elif choice == 6:
        findprod()
    else:
        print("Muito obrigado pela escolha, até mais!")
        break
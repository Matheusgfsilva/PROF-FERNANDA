

import mysql.connector  # type:ignore

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="aula11"
)

cursor = conn.cursor()

def cadastrar():
    nome = input("Digite Seu Nome: ")

    insert_query = '''insert into pessoa(nome) values(%s)'''
    insert_values = (nome,)  # <- corrigido aqui!
    cursor.execute(insert_query, insert_values)
    conn.commit()

cadastrar()
conn.close()  # <- corrigido aqui!
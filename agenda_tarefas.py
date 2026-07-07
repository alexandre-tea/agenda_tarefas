import sqlite3

from datetime import date

def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("O texto não pode ficar em branco")

def conectar():
    return sqlite3.connect("agenda.db")

def criar_tabela(conexao):

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            codigo INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            status TEXT NOT NULL,
            data_criacao TEXT NOT NULL
        )
    """)

    conexao.commit()

def texto_menu():
    return (
        "\n=== AGENDA DE TAREFAS ===\n\n"
        "1 - Nova tarefa\n"
        "2 - Listar tarefas\n"
        "3 - Buscar tarefa\n"
        "4 - Concluir tarefa\n"
        "5 - Excluir tarefa\n"
        "0 - Sair\n"
    )

def cadastrar_tarefa(conexao):

    cursor = conexao.cursor()

    titulo = ler_texto("titulo: ")
    descricao = ler_texto("descrição: ")
    status = "Pendente"
    data = date.today().strftime("%d-%m-%Y")

    cursor.execute("""
    INSERT INTO tarefas (titulo, descricao, status, data_criacao)
    VALUES (?, ?, ?, ?)
    """, (titulo, descricao, status, data)
    )
    
    conexao.commit()

    print("Cadastrado com sucesso!")


def listar_tarefas(conexao):

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM tarefas")

    tarefas = cursor.fetchall()

    for tarefa in tarefas:
        print(tarefa)

def buscar_tarefa(conexao):

    cursor = conexao.cursor()

    codigo = int(input("Digite o codigo da tarefa: "))

    cursor.execute("""
    SELECT * FROM tarefas
    WHERE codigo = ?
    """,(codigo,))

    tarefa = cursor.fetchone()

    if tarefa:
        print(tarefa)
    else:
        print("Tarefa não encontrada")

def concluir_tarefa(conexao):

    cursor = conexao.cursor()

    codigo = int(input("Digite o codigo da tarefa: "))

    cursor.execute("""
    UPDATE tarefas
    SET status = ?
    WHERE codigo = ?
    """,("Concluída", codigo))

    conexao.commit()

    print("Tarefa concluída com sucesso!")

def excluir_tarefa(conexao):

    cursor = conexao.cursor()

    codigo = int(input("Digite o codigo da tarefa: "))

    cursor.execute("""
    DELETE FROM tarefas
    WHERE codigo = ?
    """,(codigo,))

    conexao.commit()

    print("Tarefa excluída com sucesso!")

def main():

    conexao = conectar()

    criar_tabela(conexao)

    while True:

        print(texto_menu())

        opcao = input("Escolha uma opção: ")

        match opcao:

            case "1":
                cadastrar_tarefa(conexao)

            case "2":
                listar_tarefas(conexao)

            case "3":
                buscar_tarefa(conexao)

            case "4":
                concluir_tarefa(conexao)

            case "5":
                excluir_tarefa(conexao)

            case "0":
                print("Encerrando...")
                break

            case _:
                print("Opção inválida.")

    conexao.close()

main()

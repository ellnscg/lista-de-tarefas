import json
import os
from datetime import datetime, timedelta

# Variaveis globais

tarefas = []
arquivo = "tarefas.json"
proximo_id = 1

# Funcão auxiliar

def carregar():
    """Carrega lista de tarefas do arquivo JSON."""
    print("Executando carregar()")
    global tarefas, proximo_id

    if not os.path.exists(arquivo):
        with open(arquivo, "w") as f:
            json.dump([], f)
    
    with open(arquivo, "r") as f:
        tarefas = json.load(f)

    if tarefas:
        proximo_id = max(t["id"] for t in tarefas) + 1


def salvar():
    """Salva lista de tarefas no JSON."""
    print("Executando salvar()")
    with open(arquivo, "w") as f:
        json.dump(tarefas, f, ident=4)


# Funcões principais

def criar_tarefa():
    """Cria uma nova tarefa com ID e status iniciais."""
    print("Executnado")
    global proximo_id

    titulo = input("Titulo: ")
    desc = input("Descrição: ")

    prioridade = input("Prioridade (urgente/alta/media/baixa): ").lower()

    nova = {
        "id": proximo_id,
        "titulo": titulo,
        "descricao": desc,
        "prioridade": prioridade,
        "status": "pendente",
        "data_criacao": datetime.now().isoformat(),
        "data_conclusao": None
    }

    tarefas.append(nova)
    proximo_id += 1
    print("Tarefa criada!\n")

def selecionar_urgente():
    """Seleciona a tarefa mais urgente pendente e coloca como fazendo."""
    print("Executando selecionar_urgente()")

    ordem = ["urgente", "alta", "baixa"]
    for prioridade in ordem:
        for t in tarefas:
            if t["prioridade"] == prioridade and t["status"] == "Pendente":
                t["status"] = "Fazendo"
                print("Tarefa selecionada:", t["titulo"])
                return
    print("Nenhuma tarefa disponivel.\n")


def atualizar_prioridade():
    """Atualizar prioridade da tarefa."""
    print("Executando atualizar_prioridade()")
    try:
        tid = int(input("ID da tarefa concluida: "))
    except:
        print("ID invalido.")
        return
    
    for t in tarefas:
        if t["id"] == tid:
            t["status"] = "Concluida"
            t["data_conclusao"] = datetime.now().isoformat()
            print("Concluida!\n")
            return
    print("Tarefa não encontrada.\n")

def concluir_tarefa():
    """Marca uma tarefa como concluída."""
    print("Executando concluir_tarefa()")
    try:
        tid = int(input("ID da tarefa concluída: "))
    except:
        print("ID inválido.")
        return

    for t in tarefas:
        if t["id"] == tid:
            t["status"] = "Concluída"
            t["data_conclusao"] = datetime.now().isoformat()
            print("Concluída!\n")
            return
    print("Tarefa não encontrada.\n")

def excluir_tarefa():
    """Exclusão logica."""
    print("Executando excluir_tarefa()")
    try:
        tid = int(input("ID: "))
    except:
        print("ID invalido.")
        return
    
    for t in tarefas:
        if t["id"] == tid:
            t["status"] = "Excluida"
            print("Excluida!\n")
            return
        

def relatorio():
    """Mostra todas as tarefas."""
    print("Executando relatorio()")
    for t in tarefas:
        print(f"\nID: {t['titulo']} - {t['status']}")
        if t["data_conclusao"]:
            inicio = datetime.fromisoformat(t["data_criacao"])
            fim = datetime.fromisoformat(t["data_conclusao"])
            print("Duração:", fim - inicio)
    print("\n")


    # menu principal

def menu():
    print("Executando menu()")

    while True:
            print("""
==== MENU ====
1 - Criar tarefa
2 - Selecionar tarefa urgente
3 - Atualizar prioridade
4 - Concluir tarefa
5 - Excluir tarefa
6 - Relatorio
7 - Sair
""")
            try:
                opcao = int(input("Opcão: "))
            except:
                print("Opção invalida.\n")
                continue

            if opcao == 1: criar_tarefa()
            elif opcao == 2: selecionar_urgente()
            elif opcao == 3: atualizar_prioridade()
            elif opcao == 4: concluir_tarefa()
            elif opcao == 5: excluir_tarefa()
            elif opcao == 6: relatorio()
            elif opcao == 7:
                salvar()
                print("Saindo...")
                exit()
            else:
                print("Opcão inexistente.\n")


# Inicialização

carregar()
menu()
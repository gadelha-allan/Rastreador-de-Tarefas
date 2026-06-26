import sys
import os
import json
from datetime import datetime

# arquivo JSON onde as tarefas serão salvas
FILE_NAME = "tasks.json"

def load_tasks():
    """Carrega as tarefas do arquivo JSON. Se não existir, cria um arquivo vazio."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump([], f)
        return []
    
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    """Salva a lista de tarefas no arquivo JSON."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)

def get_next_id(tasks):
    """Gera o próximo ID único baseado no maior ID existente."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def add_task(description):
    """Adiciona uma nova tarefa."""
    if not description.strip():
        print("Erro: A descrição da tarefa não pode estar vazia.")
        return

    tasks = load_tasks()
    new_id = get_next_id(tasks)
    now = datetime.now().isoformat()

    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Tarefa adicionada com sucesso (ID: {new_id})")

def update_task(task_id, new_description):
    """Atualiza a descrição de uma tarefa existente."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Tarefa {task_id} atualizada com sucesso.")
            return
    print(f"Erro: Tarefa com ID {task_id} não encontrada.")

def delete_task(task_id):
    """Exclui uma tarefa pelo ID."""
    tasks = load_tasks()
    initial_length = len(tasks)
    tasks = [task for task in tasks if task["id"] != task_id]

    if len(tasks) < initial_length:
        save_tasks(tasks)
        print(f"Tarefa {task_id} excluída com sucesso.")
    else:
        print(f"Erro: Tarefa com ID {task_id} não encontrada.")

def update_status(task_id, new_status):
    """Atualiza o status de uma tarefa (in-progress ou done)."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = new_status
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Tarefa {task_id} marcada como '{new_status}'.")
            return
    print(f"Erro: Tarefa com ID {task_id} não encontrada.")

def list_tasks(status_filter=None):
    """Lista as tarefas, opcionalmente filtradas por status."""
    tasks = load_tasks()
    
    if status_filter:
        if status_filter not in ["todo", "in-progress", "done"]:
            print("Erro: Status inválido. Use 'todo', 'in-progress' ou 'done'.")
            return
        tasks = [task for task in tasks if task["status"] == status_filter]

    if not tasks:
        print("Nenhuma tarefa encontrada.")
        return

    print(f"\n{'ID':<5} | {'Descrição':<40} | {'Status':<15} | {'Última Atualização'}")
    print("-" * 85)
    for task in tasks:
        # Formata a data para ficar mais legível
        updated_at = datetime.fromisoformat(task["updatedAt"]).strftime("%d/%m/%Y %H:%M")
        print(f"{task['id']:<5} | {task['description']:<40} | {task['status']:<15} | {updated_at}")
    print()

def main():
   
    args = sys.argv[1:]

    if not args:
        print("Uso: python task_cli.py [comando] [argumentos]")
        print("Comandos disponíveis: add, update, delete, mark-in-progress, mark-done, list")
        return

    command = args[0]

    try:
        if command == "add":
            if len(args) < 2:
                print("Erro: Informe a descrição da tarefa. Ex: python task_cli.py add 'Minha tarefa'")
                return
            add_task(args[1])

        elif command == "update":
            if len(args) < 3:
                print("Erro: Uso correto: python task_cli.py update [id] '[nova descrição]'")
                return
            update_task(int(args[1]), args[2])

        elif command == "delete":
            if len(args) < 2:
                print("Erro: Uso correto: python task_cli.py delete [id]")
                return
            delete_task(int(args[1]))

        elif command == "mark-in-progress":
            if len(args) < 2:
                print("Erro: Uso correto: python task_cli.py mark-in-progress [id]")
                return
            update_status(int(args[1]), "in-progress")

        elif command == "mark-done":
            if len(args) < 2:
                print("Erro: Uso correto: python task_cli.py mark-done [id]")
                return
            update_status(int(args[1]), "done")

        elif command == "list":
            status_filter = args[1] if len(args) > 1 else None
            list_tasks(status_filter)

        else:
            print(f"Comando desconhecido: '{command}'.")
            
    except ValueError:
        print("Erro: O ID da tarefa deve ser um número inteiro válido.")

if __name__ == "__main__":
    main()
    print("O script foi iniciado!")
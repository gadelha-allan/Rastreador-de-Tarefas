# 📋 Task Tracker CLI



Uma aplicação CLI simples para gerenciar tarefas diretamente do terminal, com persistência em arquivo JSON.

---

## 🚀 Comandos Disponíveis

| Comando | Descrição | Exemplo |
|---------|-----------|---------|
| `add` | Adiciona nova tarefa | `python task_cli.py add "Comprar pão"` |
| `update` | Atualiza descrição | `python task_cli.py update 1 "Comprar pão e leite"` |
| `delete` | Remove uma tarefa | `python task_cli.py delete 1` |
| `mark-in-progress` | Marca como "em andamento" | `python task_cli.py mark-in-progress 1` |
| `mark-done` | Marca como "concluída" | `python task_cli.py mark-done 1` |
| `list` | Lista todas as tarefas | `python task_cli.py list` |
| `list todo` | Lista pendentes | `python task_cli.py list todo` |
| `list in-progress` | Lista em andamento | `python task_cli.py list in-progress` |
| `list done` | Lista concluídas | `python task_cli.py list done` |

---

## ⚙️ Instalação

```bash
git clone https://github.com/seu-usuario/task-tracker-cli.git
cd task-tracker-cli
python task_cli.py --help

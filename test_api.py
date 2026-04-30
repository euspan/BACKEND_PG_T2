import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_crud():
    print("--- Iniciando Testes de API ---")
    timeout = 5 # segundos

    # 1. Testar Root
    print("\n1. Testando Rota Raiz...")
    try:
        res = requests.get(f"{BASE_URL}/", timeout=timeout)
        print(f"Status: {res.status_code}, Resposta: {res.json()}")
    except requests.exceptions.Timeout:
        print("ERRO: O servidor demorou muito para responder (Timeout).")
        return

    # 2. Criar Tarefa
    print("\n2. Criando Tarefa...")
    payload = {"titulo": "Estudar FastAPI", "descricao": "Completar o CRUD com Postgres"}
    try:
        res = requests.post(f"{BASE_URL}/tarefas/", json=payload, timeout=timeout)
        if res.status_code == 201:
            tarefa = res.json()
            tarefa_id = tarefa['id']
            print(f"Sucesso! ID criado: {tarefa_id}")
        else:
            print(f"Falha ao criar: {res.status_code} - {res.text}")
            return
    except requests.exceptions.Timeout:
        print("ERRO: Timeout ao tentar criar tarefa. O banco de dados pode estar lento ou inacessível.")
        return

    # 3. Listar Tarefas
    print("\n3. Listando Tarefas...")
    res = requests.get(f"{BASE_URL}/tarefas/")
    print(f"Status: {res.status_code}, Total de tarefas: {len(res.json())}")

    # 4. Obter Tarefa por ID
    print(f"\n4. Obtendo Tarefa {tarefa_id}...")
    res = requests.get(f"{BASE_URL}/tarefas/{tarefa_id}")
    print(f"Status: {res.status_code}, Titulo: {res.json()['titulo']}")

    # 5. Atualizar Tarefa
    print(f"\n5. Atualizando Tarefa {tarefa_id}...")
    update_payload = {"concluida": True, "descricao": "CRUD Finalizado com sucesso!"}
    res = requests.put(f"{BASE_URL}/tarefas/{tarefa_id}", json=update_payload)
    print(f"Status: {res.status_code}, Concluída: {res.json()['concluida']}")

    # 6. Deletar Tarefa
    print(f"\n6. Deletando Tarefa {tarefa_id}...")
    res = requests.delete(f"{BASE_URL}/tarefas/{tarefa_id}")
    print(f"Status: {res.status_code} (204 esperado)")

    # 7. Verificar se deletou
    print(f"\n7. Verificando exclusão da Tarefa {tarefa_id}...")
    res = requests.get(f"{BASE_URL}/tarefas/{tarefa_id}")
    print(f"Status: {res.status_code} (404 esperado)")

    print("\n--- Testes Finalizados com Sucesso! ---")

if __name__ == "__main__":
    try:
        test_crud()
    except requests.exceptions.ConnectionError:
        print("\nERRO: O servidor não está rodando. Execute 'python -m uvicorn main:app --reload' primeiro.")

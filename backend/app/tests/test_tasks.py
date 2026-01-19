from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

BASE_URL = "/api/v1/tasks"


def test_create_task():
    response = client.post(f"{BASE_URL}/", json={
        "titulo": "Teste",
        "descricao": "Descrição teste"
    })
    assert response.status_code == 200
    assert response.json()["titulo"] == "Teste"


def test_list_tasks():
    response = client.get(f"{BASE_URL}/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_task():
    response = client.post(f"{BASE_URL}/", json={
        "titulo": "Task Update",
        "descricao": "Antes"
    })
    task_id = response.json()["id"]

    response = client.put(f"{BASE_URL}/{task_id}", json={
        "titulo": "Atualizado",
        "descricao": "Depois",
        "status": "concluida"
    })

    assert response.status_code == 200
    assert response.json()["status"] == "concluida"


def test_delete_task():
    response = client.post(f"{BASE_URL}/", json={
        "titulo": "Task Delete",
        "descricao": "Apagar"
    })
    task_id = response.json()["id"]

    response = client.delete(f"{BASE_URL}/{task_id}")
    assert response.status_code == 200


def test_delete_task_not_found():
    response = client.delete(f"{BASE_URL}/99999")
    assert response.status_code == 404

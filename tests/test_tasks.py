import random

def test_create_task(client):
    response = client.post("/tasks", json={"title": "Task"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Task"
    assert isinstance(data["id"], int)

def test_get_tasks(client):
    client.post("/tasks", json={"id": random.randint(10, 99), "title": "Task"})
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1
    assert "title" in data[0]
    assert "id" in data[0]

def test_get_task_by_id(client):
    create_response = client.post("/tasks", json={"id": random.randint(10, 99), "title": "GET Task"})
    created_task = create_response.json()
    task_id = created_task["id"]

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "GET Task"
    assert data["id"] == task_id

def test_update_task(client):
    create_response = client.post("/tasks", json={"id": random.randint(10, 99), "title": "PUT Task"})
    created_task = create_response.json()
    task_id = created_task["id"]

    update_response = client.put(f"/tasks/{task_id}", json={"title": "PUT Task Updated"})
    assert update_response.status_code == 200
    data = update_response.json()
    assert data["id"] == task_id
    assert data["title"] == "PUT Task Updated"

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.json()["title"] == "PUT Task Updated"

def test_delete_task(client):
    create_response = client.post("/tasks", json={"id": random.randint(10, 99), "title": "DELETE Task"})
    created_task = create_response.json()
    task_id = created_task["id"]

    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404

def test_create_task_with_invalid_data(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
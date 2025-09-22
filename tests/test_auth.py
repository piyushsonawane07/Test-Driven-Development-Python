
def test_user_signup(client):
    response = client.post("/signup", json={"username": "testuser", "password": "testpassword"})
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["username"] == "testuser"
    assert "password" not in data

def test_user_login(client):
    client.post("/signup", json={"username": "testuser", "password": "testpassword"})

    response = client.post("/login", data={"username": "testuser", "password": "testpassword"})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
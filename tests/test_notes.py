import pytest
from app import app
from database.database import Base, engine


@pytest.fixture
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with app.test_client() as client:
        yield client


def register_and_login(client):
    client.post("/auth/register", json={
        "email": "karol@test.com",
        "password": "1234"
    })

    login = client.post("/auth/login", json={
        "email": "karol@test.com",
        "password": "1234"
    })

    token = login.get_json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_note_authenticated(client):
    headers = register_and_login(client)

    res = client.post("/notes", json={"content": "Primeira nota"}, headers=headers)
    assert res.status_code == 201
    assert res.get_json()["content"] == "Primeira nota"


def test_list_notes(client):
    headers = register_and_login(client)

    client.post("/notes", json={"content": "Nota A"}, headers=headers)
    client.post("/notes", json={"content": "Nota B"}, headers=headers)

    res = client.get("/notes", headers=headers)
    data = res.get_json()

    assert len(data) == 2
    assert data[0]["content"] == "Nota A"


def test_block_without_token(client):
    res = client.get("/notes")
    assert res.status_code == 401

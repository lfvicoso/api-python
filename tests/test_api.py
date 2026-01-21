import os

import pytest
from fastapi.testclient import TestClient

os.environ.setdefault("DATABASE_URL", "sqlite://")

from app.db import Base, SessionLocal, engine  # noqa: E402
from app.main import app, get_db  # noqa: E402


def override_get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture()
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(bind=engine)


def test_create_and_get_cliente(client: TestClient):
    payload = {
        "nome": "Maria Silva",
        "telefone": "11999990000",
        "cpf": "12345678900",
        "placa_carro": "ABC1D23",
    }
    response = client.post("/cliente", json=payload)
    assert response.status_code == 201
    created = response.json()
    assert created["cpf"] == payload["cpf"]
    assert created["id"] > 0

    response = client.get(f"/cliente/{created['id']}")
    assert response.status_code == 200
    fetched = response.json()
    assert fetched["nome"] == payload["nome"]


def test_update_cliente(client: TestClient):
    payload = {
        "nome": "Joao",
        "telefone": "11911112222",
        "cpf": "11122233344",
        "placa_carro": "XYZ9Z99",
    }
    created = client.post("/cliente", json=payload).json()
    response = client.put(
        f"/cliente/{created['id']}",
        json={"nome": "Joao Pedro", "placa_carro": "XYZ9Z88"},
    )
    assert response.status_code == 200
    updated = response.json()
    assert updated["nome"] == "Joao Pedro"
    assert updated["placa_carro"] == "XYZ9Z88"


def test_delete_cliente(client: TestClient):
    payload = {
        "nome": "Ana",
        "telefone": "11888887777",
        "cpf": "98765432100",
        "placa_carro": "DEF2G45",
    }
    created = client.post("/cliente", json=payload).json()
    response = client.delete(f"/cliente/{created['id']}")
    assert response.status_code == 204

    response = client.get(f"/cliente/{created['id']}")
    assert response.status_code == 404


def test_list_by_final_placa(client: TestClient):
    client.post(
        "/cliente",
        json={
            "nome": "Cliente 1",
            "telefone": "1111111111",
            "cpf": "00000000001",
            "placa_carro": "AAA1B23",
        },
    )
    client.post(
        "/cliente",
        json={
            "nome": "Cliente 2",
            "telefone": "2222222222",
            "cpf": "00000000002",
            "placa_carro": "BBB1B24",
        },
    )
    client.post(
        "/cliente",
        json={
            "nome": "Cliente 3",
            "telefone": "3333333333",
            "cpf": "00000000003",
            "placa_carro": "CCC9B99",
        },
    )

    response = client.get("/consulta/final-placa/24")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["cpf"] == "00000000002"


def test_cpf_conflict_on_create_and_update(client: TestClient):
    client.post(
        "/cliente",
        json={
            "nome": "Cliente 1",
            "telefone": "1111111111",
            "cpf": "99999999999",
            "placa_carro": "AAA1B23",
        },
    )
    response = client.post(
        "/cliente",
        json={
            "nome": "Cliente 2",
            "telefone": "2222222222",
            "cpf": "99999999999",
            "placa_carro": "BBB1B24",
        },
    )
    assert response.status_code == 409

    created = client.post(
        "/cliente",
        json={
            "nome": "Cliente 3",
            "telefone": "3333333333",
            "cpf": "88888888888",
            "placa_carro": "CCC9B99",
        },
    ).json()
    response = client.put(
        f"/cliente/{created['id']}",
        json={"cpf": "99999999999"},
    )
    assert response.status_code == 409

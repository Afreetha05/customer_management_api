from fastapi.testclient import TestClient
import pytest
from database import TestSessionLocal, get_db as original_get_db
from main import app


def override_get_db():
   db = TestSessionLocal() 
   try:
      yield db
   finally:
      db.close()

app.dependency_overrides[original_get_db] = override_get_db

@pytest.fixture
def client():
    return TestClient(app)

def test_get_customers(client):
    response = client.get("/customers/")
    assert response.status_code == 200

def test_create_customer(client):
    response = client.post("/customers/",json={"name": "John Doe", "email": "john.doe@example.com"})
    assert response.status_code in [200, 201]


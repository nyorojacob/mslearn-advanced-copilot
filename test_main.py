from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]

def test_cities_spain():
    """
    Test the /countries/Spain route to ensure it returns the correct list of cities.
    Edge case: Spain only has Seville in the dataset.
    """
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]

def test_cities_invalid_country():
    """
    Test the /countries/{country} route with a country not in the dataset.
    Expected: Should return an empty list.
    """
    response = client.get("/countries/Narnia")
    assert response.status_code == 200
    assert response.json() == []
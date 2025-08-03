import pytest
from app import create_app
from app.models import url_store

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    url_store.clear()
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200

def test_valid_url_shortening(client):
    response = client.post('/api/shorten', json={"url": "https://example.com"})
    assert response.status_code == 201
    data = response.get_json()
    assert "short_code" in data

def test_invalid_url(client):
    response = client.post('/api/shorten', json={"url": "ftp://invalid"})
    assert response.status_code == 400

def test_redirect_to_original(client):
    long_url = "https://example.com/test"
    res = client.post('/api/shorten', json={"url": long_url})
    short_code = res.get_json()["short_code"]

    redirect_res = client.get(f'/{short_code}', follow_redirects=False)
    assert redirect_res.status_code == 302
    assert redirect_res.location == long_url

def test_analytics(client):
    long_url = "https://example.com/track"
    res = client.post('/api/shorten', json={"url": long_url})
    short_code = res.get_json()["short_code"]
    client.get(f'/{short_code}')
    client.get(f'/{short_code}')

    stats = client.get(f'/api/stats/{short_code}').get_json()
    assert stats["clicks"] == 2
    assert stats["url"] == long_url
    assert "created_at" in stats

from fastapi.testclient import TestClient
from main import app

def test_health():
    assert TestClient(app).get('/health').json()=={'status':'ok'}

def test_auth(monkeypatch):
    monkeypatch.setenv('APP_TOKEN','test-token')
    response=TestClient(app).post('/profile',files={'file':('sample.csv',b'a\n1\n')})
    assert response.status_code==401

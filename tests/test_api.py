from fastapi.testclient import TestClient
from src.app.main import app

client = TestClient(app)

def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'

def test_predict_all():
    r = client.get('/predict/all')
    assert r.status_code == 200
    assert 'prediction' in r.json()

def test_predict_country():
    r = client.get('/predict', params={'country': 'IND'})
    assert r.status_code == 200
    j = r.json()
    assert j['country'] == 'IND'
    assert isinstance(j['prediction'], float)

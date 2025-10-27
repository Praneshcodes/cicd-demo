import pytest
from app import app

def test_home():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b"Hello from CI/CD Pipeline" in response.data

def test_health():
    client = app.test_client()
    response = client.get('/health')
    assert response.status_code == 200
```

**`requirements.txt`**
```
flask==3.0.0
pytest==7.4.3
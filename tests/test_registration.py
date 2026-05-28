import pytest
from app import app, get_db
from database.db import init_db

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.app_context():
        init_db()
    with app.test_client() as client:
        yield client

def test_registration_success(client):
    # Happy path: Valid registration
    response = client.post('/register', data={
        'name': 'Test User',
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert response.status_code == 302
    assert response.location == '/login'

    with app.app_context():
        db = get_db()
        user = db.execute("SELECT * FROM users WHERE email = ?", ('test@example.com',)).fetchone()
        assert user is not None
        assert user['name'] == 'Test User'
        assert user['password_hash'] != 'password123' # Should be hashed

def test_registration_missing_fields(client):
    # Validation: Missing fields
    response = client.post('/register', data={
        'name': 'Test User',
        'email': '',
        'password': 'password123'
    })
    assert response.status_code == 200
    assert b"All fields are required" in response.data

def test_registration_duplicate_email(client):
    # Validation: Duplicate email
    client.post('/register', data={
        'name': 'First User',
        'email': 'dup@example.com',
        'password': 'password123'
    })

    response = client.post('/register', data={
        'name': 'Second User',
        'email': 'dup@example.com',
        'password': 'password456'
    })
    assert response.status_code == 200
    assert b"Email already registered" in response.data

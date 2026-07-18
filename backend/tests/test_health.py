from fastapi.testclient import TestClient
from app.database.session import init_db
from app.main import app

init_db()
client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'


def test_public_services_endpoint() -> None:
    response = client.get('/api/v1/services')
    assert response.status_code == 200
    assert any(item['slug'] == 'cloud-engineering' for item in response.json())


def test_contact_submission_persists() -> None:
    response = client.post(
        '/api/v1/contact',
        json={
            'name': 'Postman Tester',
            'company': 'VALP QA',
            'email': 'tester@example.com',
            'phone': '9999999999',
            'subject': 'API validation',
            'message': 'Please validate that the contact endpoint persists requests.',
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body['email'] == 'tester@example.com'
    assert body['status'] == 'new'


def test_auth_register_login_refresh_flow() -> None:
    email = 'qa-user@example.com'
    register_response = client.post(
        '/api/v1/auth/register',
        json={
            'full_name': 'QA User',
            'email': email,
            'password': 'StrongPass123',
            'role': 'admin',
        },
    )
    assert register_response.status_code in (201, 409)

    login_response = client.post(
        '/api/v1/auth/login',
        json={'email': email, 'password': 'StrongPass123', 'remember_me': True},
    )
    assert login_response.status_code == 200
    tokens = login_response.json()
    assert tokens['access_token']
    assert tokens['refresh_token']

    refresh_response = client.post('/api/v1/auth/refresh', json={'refresh_token': tokens['refresh_token']})
    assert refresh_response.status_code == 200
    assert refresh_response.json()['access_token']

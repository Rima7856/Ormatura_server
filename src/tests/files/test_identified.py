from src.tests.files.test_files import client


def test_root():
    api_response = client.get("/")
    assert api_response.status_code == 200
    assert api_response.json() == {"Status": "Server is running"}


def test_health():
    api_response = client.get("/health")
    assert api_response.status_code == 200
    assert api_response.json() == {"status": "ok"}

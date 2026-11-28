from fastapi.testclient import TestClient

def test_developer_logging(client: TestClient):
    developer_login_response = client.post(
        "/dev/login",
        json={
            "name": "Anupam Payra",
            "phone_no": "9635815062",
            "position": "Ml engineer",
            "email": "anupam5@gmail.com"
        }
    )

    assert developer_login_response.status_code == 201
    data = developer_login_response.json()
    developer_id = data["developer_id"]
    print(developer_id)
    assert data['phone'] == "9635815062"
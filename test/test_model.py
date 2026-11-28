from fastapi.testclient import TestClient

def test_model_registration(client: TestClient):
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


    model_registration_response = client.post(
        f"/ml_models/new/{developer_id}",
        json={
            "model_name": "house price prediction",
            "Version": "v1.0.1",
            "used_algorithm": "XGBoost",
            "evaluation_metrics": {
                "r2": 0.92,
                "rsme": 0.80
            },
            "active_flag": True
        }
    )

    assert model_registration_response.status_code == 200
    models_data = model_registration_response.json()
    assert models_data["developer_id"] == developer_id


# test with wrong model_number
def test_get_all_model_prediction(client: TestClient):
    prediction_logs_response = client.get(
        f"/ml_models/{55}/predictions"
    )
    assert prediction_logs_response.status_code == 404


# Unauthorized person try to update model data  |   403 for non-owner PATCH /ml_models/update/{developer_id}
def test_unauthorized_model_access(client: TestClient):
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

    model_registration_response = client.post(
        f"/ml_models/new/{developer_id}",
        json={
            "model_name": "house price prediction",
            "Version": "v1.0.1",
            "used_algorithm": "XGBoost",
            "evaluation_metrics": {
                "r2": 0.92,
                "rsme": 0.80
            },
            "active_flag": True
        }
    )

    assert model_registration_response.status_code == 200
    models_data = model_registration_response.json()
    model_id = models_data["model_id"]


    developer_login_response_2 = client.post(
        "/dev/login",
        json={
            "name": "Anupam Payra",
            "phone_no": "9635815062",
            "position": "Ml engineer",
            "email": "anupampayra5@gmail.com"
        }
    )

    assert developer_login_response_2.status_code == 201
    data2 = developer_login_response_2.json()
    developer_id2 = data2["developer_id"]

    
    unauthorized_model_access_response = client.patch(
        f"/ml_models/update/{developer_id2}",
        json={
            "model_id": model_id,
            "model_name": "house price prediction",
            "Version": "v1.0.1",
            "used_algorithm": "XGBoost",
            "evaluation_metrics": {
                "r2": 0.92,
                "rsme": 0.80
            },
            "active_flag": True
        }
    )



    assert unauthorized_model_access_response.status_code == 403


def test_get_all_model_prediction_success(client: TestClient):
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


    model_registration_response = client.post(
        f"/ml_models/new/{developer_id}",
        json={
            "model_name": "house price prediction",
            "Version": "v1.0.1",
            "used_algorithm": "XGBoost",
            "evaluation_metrics": {
                "r2": 0.92,
                "rsme": 0.80
            },
            "active_flag": True
        }
    )

    assert model_registration_response.status_code == 200
    models_data = model_registration_response.json()
    model_id = models_data["model_id"]

    model_response = client.get(
        f"/ml_models/{model_id}/predictions"
    )

    assert model_response.status_code == 200
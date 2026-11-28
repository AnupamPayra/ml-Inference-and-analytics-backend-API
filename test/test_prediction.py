from fastapi.testclient import TestClient
def test_make_prediction(client: TestClient):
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
    model_id = models_data["model_id"]

    user_prediction_response = client.post(
        f"/user/prediction/{model_id}",
        json={
            "features": {
                "area": 1200,
                "bedrooms": 3
            }
        }
    )

    assert user_prediction_response.status_code == 201
    data = user_prediction_response.json()
    assert data['model_id'] == model_id


# Test user model prediction with wrong model_id  | 404 for POST /user/prediction/{model_id} with a missing model_id
def test_wrong_model_id_prediction(client: TestClient):
    user_prediction_response = client.post(
        f"/user/prediction/{12}",
        json={
            "features": {
                "area": 1200,
                "bedrooms": 3
            }
        }
    )
    assert user_prediction_response.status_code == 404


# Wrong type in features to make predictions  |  422 for invalid input payload (e.g., wrong type in features)
def test_wrong_feature_prediction(client: TestClient):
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
    model_id = models_data["model_id"]

    user_prediction_response = client.post(
        f"/user/prediction/{model_id}",
        json={
            "features": {
                "area": "abcd",
                "bedrooms": 3
            }
        }
    )
    assert user_prediction_response.status_code == 422

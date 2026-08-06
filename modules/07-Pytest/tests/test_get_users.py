# # import requests


# # def test_get_users():
# #     response = requests.get("https://dummyjson.com/users")

# #     assert response.status_code == 200

# import requests


# BASE_URL = "https://dummyjson.com"


# def test_get_users(api_session):
#     # response = requests.get(f"{BASE_URL}/users") // Use the fixture instead of creating a new session
#     response = api_session.get(f"{BASE_URL}/users") 

#     # Status Code
#     assert response.status_code == 200

#     # Response Header
#     assert response.headers["Content-Type"] == "application/json; charset=utf-8"

#     # Response Body
#     body = response.json()

#     assert "users" in body
#     assert len(body["users"]) > 0

#     # Validate First User
#     first_user = body["users"][0]

#     assert "id" in first_user
#     assert "firstName" in first_user
#     assert "lastName" in first_user
#     assert "email" in first_user


BASE_URL = "https://dummyjson.com"


def test_get_users(api_session):

    response = api_session.get(f"{BASE_URL}/users")

    assert response.status_code == 200

    body = response.json()

    assert "users" in body
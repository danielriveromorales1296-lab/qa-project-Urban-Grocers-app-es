import configuration
import requests
import data


def post_new_user(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body)

response = post_new_user(data.user_body)
print(response.status_code)
print(response.json())
auth_token = response.json()["authToken"]
headers = {"Authorization": "Bearer auth_token"}

def post_new_kit(body,headers):
    return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                             json=body,
                             headers=headers)
response = post_new_kit(data.kit_body, headers)
print(response.status_code)
print(response.json())


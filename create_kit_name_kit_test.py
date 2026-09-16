import sender_stand_request
import data


def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body

def get_new_user_token():
    user_body = data.user_body.copy()
    user_response = sender_stand_request.post_new_user(user_body)
    auth_token = user_response.json()["authToken"]
    return auth_token

def positive_assert(kit_response):
    assert kit_response.status_code == 201

def negative_assert_code_400(kit_response):
    assert kit_response.status_code == 400

def test_create_kit_1_letter_in_name_get_success_response():
    kit_body = get_kit_body("a")
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    positive_assert(kit_response)

def test_create_kit_511_letter_in_name_get_success_response():
    kit_body = get_kit_body("a" * 511)
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    positive_assert(kit_response)

def test_create_kit_0_letter_in_name_get_error_response():
    kit_body = get_kit_body("")
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    negative_assert_code_400(kit_response)
#Bug:se esperaba código 400, pero la API responde 201 y crea el registro.
# Acepta el name vacío

def test_create_kit_512_letter_in_name_get_error_response():
    kit_body = get_kit_body("a" * 512)
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    negative_assert_code_400(kit_response)
#Bug: se esperaba código 400, pero la API responde 201 y crea el registro.
# No valida el máximo de caracteres

def test_create_kit_has_special_symbol_in_name_get_success_response():
    kit_body = get_kit_body( "№%@" )
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    positive_assert(kit_response)

def test_create_kit_letter_with_spaces_in_name_get_success_response():
    kit_body = get_kit_body(" a aa ")
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    positive_assert(kit_response)
    assert kit_response.json()["name"] == kit_body["name"]

def test_create_kit_has_number_in_name_get_success_response():
    kit_body = get_kit_body("123")
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    positive_assert(kit_response)
    assert kit_response.json()["name"] == kit_body["name"]

def test_create_kit_no_name_get_error_response():
    kit_body = {}
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    negative_assert_code_400(kit_response)
# Bug:se esperaba código 400, pero la API responde 500. Falta el parámetro name.

def test_create_kit_number_type_in_name_get_error_response():
    kit_body = {"name": 123}
    new_user_token = get_new_user_token()
    headers = {"Authorization":f"Bearer {new_user_token}"}
    kit_response = sender_stand_request.post_new_kit(kit_body, headers)
    negative_assert_code_400(kit_response)
# Bug:se esperaba código 400, pero la API responde 201 y crea el registro.
# Acepta números además de texto.
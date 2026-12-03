import os

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")


class TestCourierLogin:

    @pytest.mark.parametrize(
        "login_type, password_type, expected_status",
        [
            # TODO: добавьте минимум 3 набора данных.
            # Должны быть позитивные и негативные сценарии.
            #
            # Например:
            ("valid", "valid", 200),
            ("missing", "valid", 400),
            ("valid", "missing", 400),
            ("invalid", "valid", 404),
            ("valid", "invalid", 404),
        ],
    )
    def test_courier_login(
        self,
        courier,
        login_type,
        password_type,
        expected_status,
    ):
        # TODO: подготовьте login и password для каждого сценария.
        #
        # Для позитивного сценария используйте данные
        # созданного фикстурой курьера.
        #
        # Для негативных сценариев сформируйте необходимые
        # некорректные или отсутствующие данные.

        # login = None
        # password = None
        
        payload = {}

        # payload = {
            # "login": login,
            # "password": password,
        # }

        if login_type == "valid":
            payload["login"] = courier["login"]
        elif login_type == "invalid":
            payload["login"] = "nonexistent_" + courier["login"]

        if password_type == "valid":
            payload["password"] = courier["password"]
        elif password_type == "invalid":
            payload["password"] = "wrong_password"

        # TODO: отправьте POST /api/v1/courier/login.
        # response = None
        response = requests.post(
            f"{BASE_URL}/api/v1/courier/login",
            json=payload
        )

        # TODO: проверьте ожидаемый статус ответа.
        assert response.status_code == expected_status

        if expected_status == 200:
            body = response.json()
            assert "id" in body
            assert body["id"] == courier["id"]

        if expected_status == 400:
            body = response.json()
            assert "message" in body
            assert body["message"] == "Недостаточно данных для входа"

        if expected_status == 404:
            body = response.json()
            assert "message" in body
            assert body["message"] == "Учетная запись не найдена"
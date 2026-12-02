from random import randint
from playwright.sync_api import Page, expect
import pytest
import allure


@allure.epic("Тестирование UI")
@allure.feature("Логин")
@pytest.mark.ui
class TestLogin:

    @allure.title("Успешная регистрация и логин")
    def test_login(self, page: Page, register_page, login_page):
        with allure.step("Регистрация пользователя"):
            email = f"testem{randint(1,999999)}@email.test"
            password = "Qwerjklf732"

            register_page.open()
            register_page.register("Test Testovich", email, password)

        with allure.step("Авторизация"):
            login_page.login(email, password)

        with allure.step("Проверка наличия успешности входа в аккаунт"):
            expect(page.get_by_text("Вы вошли в аккаунт")).to_be_visible()




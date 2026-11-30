from random import randint
from playwright.sync_api import Page, expect
import pytest
import allure

@allure.epic("Тестирование UI")
@allure.feature("Регистрация")
@pytest.mark.ui
class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя")
    def test_registration(self, page: Page, register_page):
        email = f"aqatest{randint(1, 999999)}@email.yo"
        register_page.register("Name Namovich", email, "Ak1345sdsa1")
        expect(page.get_by_text("Подтвердите свою почту")).to_be_visible()








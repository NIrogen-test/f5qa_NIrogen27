from random import randint
from playwright.sync_api import Page, expect
import pytest
import allure



class TestLogin:

    def test_login(self, page: Page, register_page, login_page):
        email = f"testem{randint(1,999999)}@email.test"
        password = "Qwerjklf732"
        register_page.open()
        register_page.register("Test Testovich", email, password)
        login_page.login(email, password)

        notification = page.get_by_text("Вы вошли в аккаунт")
        expect(notification).to_be_visible()




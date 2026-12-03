from random import randint
from playwright.sync_api import Page, expect
import pytest
import allure
from utils.data_generator import DataGenerator

@allure.epic("Тестирование UI")
@allure.feature("Отзыв")
@pytest.mark.ui
class TestMovieReview:

    @allure.title("Написание отзыва и его удаление")
    def test_movie_review_and_delete(self, page: Page, authorized_user_ui, review_page):

        review = DataGenerator.generate_review()

        with allure.step("Переходим на страницу фильма"):
            page.get_by_role("button", name="Подробнее").first.click()

        with allure.step("Оставляем отзыв"):
            review_page.right_review(review, str(randint(1,5)))

        with allure.step("Проверяем что отзыв успешно создан"):
            expect(page.get_by_text("Отзыв успешно создан")).to_be_visible()
            expect(page.get_by_text(review)).to_be_visible()

        with allure.step("Удаляем отзыв и проверяем что выпало окно с уведомлением об успешном удалении"):
            review_page.delete_review()
            expect(page.get_by_text("Отзыв успешно удален")).to_be_visible()
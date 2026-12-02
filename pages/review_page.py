from playwright.sync_api import Page
from pages.base_page import BasePage



class CinescopeReviewPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.url = f"{self.home_url}movies"

        # уточни реальные data-qa-id инспектором, как делали в модуле 6 - здесь для примера
        self.review_input = '[data-qa-id="movie_review_input"]'
        self.rating_select = 'select'
        self.submit_button = '[data-qa-id="movie_review_submit_button"]'
        self.review_action_button = '[data-qa-id="movie_review_actions_button"]'

    def open(self):
        self.page.goto(self.url)

    def right_review(self, text: str, rating: str):

        self.enter_text(self.review_input, text)

        self.page.locator(self.rating_select).select_option(rating, force=True)

        self.click(self.submit_button)

    def delete_review(self):
        self.click(self.review_action_button)
        self.page.get_by_role("menuitem", name="Удалить").click()

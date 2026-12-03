from playwright.sync_api import Page
from pages.base_page import BasePage



class CinescopeReviewPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.url = f"{self.home_url}movies"

        self.review_input = '[data-qa-id="movie_review_input"]'
        self.rating_select = 'select'
        self.submit_button = '[data-qa-id="movie_review_submit_button"]'
        self.review_action_button = '[data-qa-id="movie_review_actions_button"]'
        self.rating_button = 'button[role="combobox"]'

    def open(self):
        self.open_url(self.url)

    def right_review(self, text: str, rating: str):

        self.enter_text(self.review_input, text)

        # self.page.locator(self.rating_select).select_option(rating, force=True)
        self.select_option(rating, self.rating_button)

        self.click(self.submit_button)

    def delete_review(self):
        self.click(self.review_action_button)
        self.page.get_by_role("menuitem", name="Удалить").click()

from playwright.sync_api import expect


class OrderDetailsPage:

    def __init__(self, page):
        self.page = page

    def verifyOrderMessage(self):
        self.page.click("button[data-test='finish']")
        assert "Thank you for your order!" in self.page.text_content("div.complete-text")

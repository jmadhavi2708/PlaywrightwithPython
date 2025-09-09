from .dashboard import DashboardPage


class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self,userEmail,userPassword):
        self.page.fill("input[data-test='username']", userEmail)
        self.page.fill("input[data-test='password']", userPassword)
        self.page.click("input[data-test='login-button']")
        dashboardPage = DashboardPage(self.page)
        return dashboardPage

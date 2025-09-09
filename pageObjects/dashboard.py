from .ordersHistory import OrdersHistoryPage


class DashboardPage:

    def __init__(self, page):
        self.page = page

    def selectOrdersNavLink(self):
        self.page.click("button[data-test='add-to-cart-sauce-labs-backpack']")
        orderHistoryPage = OrdersHistoryPage(self.page)
        return orderHistoryPage

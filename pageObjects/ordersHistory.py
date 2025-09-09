from .orderDetails import OrderDetailsPage


class OrdersHistoryPage:

    def __init__(self, page):
        self.page = page

    def selectOrder(self, orderId):
        # 4. Go to cart
        self.page.click("a.shopping_cart_link")

        # 5. Proceed to checkout
        self.page.click("button[data-test='checkout']")
        self.page.fill("input[data-test='firstName']", "John")
        self.page.fill("input[data-test='lastName']", "Doe")
        self.page.fill("input[data-test='postalCode']", "12345")
        self.page.click("input[data-test='continue']")
        ordersDetailsPage = OrderDetailsPage(self.page)
        return ordersDetailsPage

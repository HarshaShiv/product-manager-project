class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        return self.products

    def get_products(self):
        return self.products

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
        return self.products
    def calculateDiscount(self, price, discount_percent):
        """
        Args:
            price (float): Original price of the product
            discount_percent (float): Discount to apply, e.g. 10 for 10%
        Returns:
            float: The discounted price
        """
        return price - (price * discount_percent / 100)

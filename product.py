class Product:
    def __init__(self, product_id, product_name, premium):
        self.product_id = product_id
        self.product_name = product_name
        self.premium = premium
        self.status = "Available"

    def update_product(self, new_name=None, new_premium=None):
        if new_name:
            self.product_name = new_name
        if new_premium:
            self.premium = new_premium
        print("Product updated successfully.")

    def suspend_product(self):
        self.status = "Suspended"
        print(f"Product {self.product_name} has been suspended.")
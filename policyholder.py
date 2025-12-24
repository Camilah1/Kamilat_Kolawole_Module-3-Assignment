class Policyholder:
    def __init__(self, policyholder_id, name):
        self.policyholder_id = policyholder_id
        self.name = name
        self.status = "Active"
        self.product = None
        self.payment_status = "Unpaid"

    def register(self):
        self.status = "Active"
        print(f"Policyholder {self.name} registered successfully.")

    def suspend(self):
        self.status = "Suspended"
        print(f"Policyholder {self.name} has been suspended.")

    def reactivate(self):
        self.status = "Active"
        print(f"Policyholder {self.name} has been reactivated.")

    def assign_product(self, product):
        self.product = product

    def update_payment_status(self, status):
        self.payment_status = status

    def display_details(self):
        print(f"ID: {self.policyholder_id}")
        print(f"Name: {self.name}")
        print(f"Status: {self.status}")
        print(f"Product: {self.product.product_name if self.product else 'None'}")
        print(f"Payment Status: {self.payment_status}")
class Payment:
    def __init__(self, payment_id, policyholder, amount):
        self.payment_id = payment_id
        self.policyholder = policyholder
        self.amount = amount
        self.status = "Pending"

    def process_payment(self):
        self.status = "Paid"
        self.policyholder.update_payment_status("Paid")
        print(f"Payment of {self.amount} processed for {self.policyholder.name}.")

    def send_reminder(self):
        print(f"Payment reminder sent to {self.policyholder.name}.")

    def apply_penalty(self):
        print(f"Penalty applied to {self.policyholder.name} for late payment.")

from policyholder import Policyholder
from product import Product
from payment import Payment

# Create a product
health_insurance = Product(101, "Health Insurance", 50000)

# Create policyholders
policyholder1 = Policyholder(1, "Amina Bello")
policyholder2 = Policyholder(2, "John Okafor")

# Register policyholders
policyholder1.register()
policyholder2.register()

# Assign product
policyholder1.assign_product(health_insurance)
policyholder2.assign_product(health_insurance)

# Process payments
payment1 = Payment(201, policyholder1, 50000)
payment2 = Payment(202, policyholder2, 50000)

payment1.process_payment()
payment2.process_payment()

# Display account details
policyholder1.display_details()
policyholder2.display_details()
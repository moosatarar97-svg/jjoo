# Price of the product in dollars
product_price = 2.50

def calculate_customer_change(amount_paid):
    
    return amount_paid - product_price


# Amount paid by the customer
customer_payment = 4.00

# Calculate the change
change_due = calculate_customer_change(customer_payment)

# Display the result with advanced grammar
print("The amount of change that is to be returned to the customer is ${change_due:.2f}.")
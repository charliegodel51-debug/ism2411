# Module 7 - Functions
# ISM2411: Python for Business

def calculate_tax(price, tax_rate):
    tax = price * tax_rate
    return tax


def apply_discount(price, discount_rate):
    discount = price * discount_rate
    discounted_price = price - discount
    return discounted_price


def final_price(price, discount_rate, tax_rate):
    discounted_price = apply_discount(price, discount_rate)
    tax = calculate_tax(discounted_price, tax_rate)
    total = discounted_price + tax
    return total


# Example program
price = 100
discount_rate = 0.10
tax_rate = 0.07

print("Original Price: $", price)
print("Discounted Price: $", apply_discount(price, discount_rate))
print("Tax: $", calculate_tax(price, tax_rate))
print("Final Price: $", final_price(price, discount_rate, tax_rate))

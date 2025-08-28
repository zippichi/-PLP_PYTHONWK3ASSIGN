# Create a function named calculate_discount(price, discount_percent)
# that calculates the final price after applying a discount. 
# The function should take the original price (price) and 
#  the discount percentage (discount_percent) as parameters. 
# If the discount is 20% or higher, apply the discount; otherwise, return the original price
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        # print the discount computation and the discounted amount
        print(f"Applying a discount of {discount_percent}% on the original price of {price} to get a discount amount of {discount_amount}.")
        # print the discount computation and thediscounted amount
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Prompt the user to enter the original price of an item and the discount percentage.
price = float(input("Enter the original price of the item: "))  
discount_percent = float(input("Enter the discount percentage:"))  

# Print the final price after applying the discount, or if no discount was applied, print the original price.
final_price = calculate_discount(price, discount_percent)
print(f"The final price is: {final_price}")

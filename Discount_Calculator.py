def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = price * (discount_percent / 100)
        final_price = price - discount
        return final_price
    return price

# Get user input with error handling
try:
    original_price = float(input("Enter the original price: "))
    discount_percentage = float(input("Enter the discount percentage: "))
    
    # Ensure inputs are non-negative
    if original_price < 0 or discount_percentage < 0:
        print("Price and discount percentage must be non-negative.")
    else:
        # Calculate and print the final price
        final_price = calculate_discount(original_price, discount_percentage)
        print(f"The final price is: ${final_price:.2f}")
except ValueError:
    print("Error: Please enter valid numeric values for price and discount percentage.")
except EOFError:
    print("Error: Input was terminated unexpectedly. Please provide valid input.")
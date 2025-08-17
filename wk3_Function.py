def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = (discount_percent/100)* price
        final_price = price - discount
        return final_price
    
    else:
        return price

final_price = calculate_discount(float(input("Enter the original amount: ")), float(input("Enter the discount_percentage: ")))

print(f"The final price is: {final_price}")
    
    
  



 
